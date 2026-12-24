"""Shared helpers for ChessVR's procedural art: meshes, textures and GLB files.

Standard library only, so any Python 3.12+ can rebuild every asset with no installs.

Conventions (the same as the Unity greybox, docs: Game/Assets/ChessVR/Runtime/Greybox/AztecPieces.cs):
- Units are metres, +Y is up, a piece faces +Z (towards the opponent when playing White).
- A piece's pivot is the centre of its base. Named nodes are the parts that clip steps animate.
"""

from __future__ import annotations

import json
import math
import random
import struct
import zlib
from dataclasses import dataclass, field

# ---------------------------------------------------------------------------------------------------------------
# Vectors (plain tuples)


def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def mul(a, s):
    return (a[0] * s, a[1] * s, a[2] * s)


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def length(a):
    return math.sqrt(dot(a, a))


def norm(a):
    n = length(a)
    return (a[0] / n, a[1] / n, a[2] / n) if n > 0 else (0.0, 0.0, 0.0)


def lerp(a, b, t):
    return a + (b - a) * t


def vlerp(a, b, t):
    return (lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t))


def clamp(x, lo=0.0, hi=1.0):
    return lo if x < lo else hi if x > hi else x


def smoothstep(e0, e1, x):
    t = clamp((x - e0) / (e1 - e0))
    return t * t * (3 - 2 * t)


def rot_x(p, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return (p[0], p[1] * c - p[2] * s, p[1] * s + p[2] * c)


def rot_y(p, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return (p[0] * c + p[2] * s, p[1], -p[0] * s + p[2] * c)


def rot_z(p, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return (p[0] * c - p[1] * s, p[0] * s + p[1] * c, p[2])


def frame(axis, hint=(1.0, 0.0, 0.0)):
    """An orthonormal frame (side, axis, normal) whose second vector is `axis`, with `side` as close to `hint` as it can be."""
    y = norm(axis)
    x = sub(hint, mul(y, dot(hint, y)))
    if length(x) < 1e-9:
        x = sub((0.0, 0.0, 1.0), mul(y, y[2]))
    x = norm(x)
    z = cross(x, y)
    return x, y, z


# ---------------------------------------------------------------------------------------------------------------
# Atlas regions


@dataclass(frozen=True)
class Rect:
    """A region of a texture atlas, in pixels from the top-left corner."""

    x: int
    y: int
    w: int
    h: int

    def uv(self, u, v, size):
        """Map (u, v) in 0–1 inside this rect to atlas UVs (glTF: origin at the top-left)."""
        return ((self.x + clamp(u) * self.w) / size, (self.y + clamp(v) * self.h) / size)

    def centre(self, size):
        return self.uv(0.5, 0.5, size)


# ---------------------------------------------------------------------------------------------------------------
# Meshes


class Mesh:
    """Triangles over shared positions, with a UV per triangle corner.

    `finish()` gives each corner a normal averaged over the neighbouring faces that meet it at less than the crease
    angle (like Blender's auto smooth), then merges identical corners into indexed vertices.
    """

    def __init__(self):
        self.pos: list[tuple] = []
        self.tris: list[tuple] = []  # (a, b, c, uva, uvb, uvc)

    def vertex(self, p) -> int:
        self.pos.append(tuple(p))
        return len(self.pos) - 1

    def tri(self, a, b, c, ua, ub, uc):
        pa, pb, pc = self.pos[a], self.pos[b], self.pos[c]
        if length(cross(sub(pb, pa), sub(pc, pa))) > 1e-14:
            self.tris.append((a, b, c, ua, ub, uc))

    def quad(self, a, b, c, d, ua, ub, uc, ud):
        self.tri(a, b, c, ua, ub, uc)
        self.tri(a, c, d, ua, uc, ud)

    def extend(self, other: Mesh):
        base = len(self.pos)
        self.pos.extend(other.pos)
        self.tris.extend((a + base, b + base, c + base, ua, ub, uc) for a, b, c, ua, ub, uc in other.tris)
        return self

    def transformed(self, fn) -> Mesh:
        m = Mesh()
        m.pos = [tuple(fn(p)) for p in self.pos]
        m.tris = list(self.tris)
        return m

    def flipped(self) -> Mesh:
        m = Mesh()
        m.pos = list(self.pos)
        m.tris = [(a, c, b, ua, uc, ub) for a, b, c, ua, ub, uc in self.tris]
        return m

    def signed_volume(self, centre=(0.0, 0.0, 0.0)):
        v = 0.0
        for a, b, c, *_ in self.tris:
            pa, pb, pc = sub(self.pos[a], centre), sub(self.pos[b], centre), sub(self.pos[c], centre)
            v += dot(pa, cross(pb, pc))
        return v / 6.0

    def outward(self, centre=(0.0, 0.0, 0.0)) -> Mesh:
        """Flip the winding if the mesh faces inwards (glTF front faces are counter-clockwise).

        For a closed mesh the centre doesn't matter; for an open shell such as a cap, pass the point it curves round.
        """
        return self.flipped() if self.signed_volume(centre) < 0 else self

    @property
    def triangle_count(self):
        return len(self.tris)

    def finish(self, crease_deg=40.0):
        cos_crease = math.cos(math.radians(crease_deg))
        face_n = []
        incident = [[] for _ in self.pos]
        for f, (a, b, c, *_) in enumerate(self.tris):
            n = cross(sub(self.pos[b], self.pos[a]), sub(self.pos[c], self.pos[a]))  # area-weighted
            face_n.append(n)
            for i in (a, b, c):
                incident[i].append(f)
        unit = [norm(n) for n in face_n]

        positions, normals, uvs, indices = [], [], [], []
        seen = {}
        for f, (a, b, c, ua, ub, uc) in enumerate(self.tris):
            for p, uv in ((a, ua), (b, ub), (c, uc)):
                n = (0.0, 0.0, 0.0)
                for g in incident[p]:
                    if dot(unit[f], unit[g]) >= cos_crease:
                        n = add(n, face_n[g])
                n = norm(n)
                key = (p, round(n[0], 4), round(n[1], 4), round(n[2], 4), round(uv[0], 6), round(uv[1], 6))
                idx = seen.get(key)
                if idx is None:
                    idx = len(positions)
                    seen[key] = idx
                    positions.append(self.pos[p])
                    normals.append(n)
                    uvs.append(uv)
                indices.append(idx)
        return positions, normals, uvs, indices


def lathe(profile, segments, uv_fn, *, closed_profile=False, arc=(0.0, 360.0)):
    """Revolve a profile of (radius, y) points around +Y.

    `uv_fn(point, u, v, edge)` gives a corner's UV: `point` is the 3D position, `u` runs round the axis (0–1), `v`
    along the profile (0–1), and `edge` is the index of the profile edge the face belongs to, so one lathe can map its
    bands to different atlas regions. A profile end with radius 0 becomes a single pole vertex. A partial `arc`
    leaves the mesh open.
    """
    m = Mesh()
    full = abs(arc[1] - arc[0]) >= 360.0
    cols = segments if full else segments + 1
    n = len(profile)
    acc = [0.0]
    for i in range(1, n):
        acc.append(acc[-1] + math.dist(profile[i - 1], profile[i]))
    total = acc[-1] + (math.dist(profile[-1], profile[0]) if closed_profile else 0.0)
    total = total or 1.0

    def ang(j):
        return math.radians(arc[0] + (arc[1] - arc[0]) * j / segments)

    rings = []
    for r, y in profile:
        if r <= 1e-12:
            rings.append(None)
        else:
            rings.append([m.vertex((r * math.cos(ang(j)), y, r * math.sin(ang(j)))) for j in range(cols)])
    poles = {i: m.vertex((0.0, profile[i][1], 0.0)) for i in range(n) if rings[i] is None}

    def corner(i, j):
        if rings[i] is None:
            return poles[i]
        return rings[i][j % cols if full else j]

    edges = list(range(n - 1)) + ([n - 1] if closed_profile else [])
    for e in edges:
        i, i2 = e, (e + 1) % n
        v1 = acc[i] / total
        v2 = acc[i2] / total if i2 else 1.0
        for j in range(segments):
            a, b = corner(i, j), corner(i, j + 1)
            c, d = corner(i2, j + 1), corner(i2, j)
            uva = uv_fn(m.pos[a], j / segments, v1, e)
            uvb = uv_fn(m.pos[b], (j + 1) / segments, v1, e)
            uvc = uv_fn(m.pos[c], (j + 1) / segments, v2, e)
            uvd = uv_fn(m.pos[d], j / segments, v2, e)
            if a == b:  # pole at the start of this edge
                m.tri(a, c, d, uva, uvc, uvd)
            elif c == d:  # pole at the end
                m.tri(a, b, c, uva, uvb, uvc)
            else:
                m.quad(a, b, c, d, uva, uvb, uvc, uvd)
    return m


def place(mesh: Mesh, origin, axis, hint=(1.0, 0.0, 0.0), scale=(1.0, 1.0, 1.0)) -> Mesh:
    """Move a mesh built around +Y so its Y axis runs along `axis` from `origin` (local X towards `hint`)."""
    x, y, z = frame(axis, hint)

    def fn(p):
        px, py, pz = p[0] * scale[0], p[1] * scale[1], p[2] * scale[2]
        return add(origin, add(add(mul(x, px), mul(y, py)), mul(z, pz)))

    return mesh.transformed(fn)


def tube(a, b, radii, segments, uv_fn, hint=(1.0, 0.0, 0.0), caps=True):
    """A tapered tube from point a to point b; `radii` are spaced evenly along it."""
    ln = length(sub(b, a))
    k = len(radii) - 1
    prof = [(r, ln * i / k) for i, r in enumerate(radii)]
    if caps:
        prof = [(0.0, 0.0), *prof, (0.0, ln)]
    return place(lathe(prof, segments, uv_fn), a, sub(b, a), hint)


def sphere(centre, radius, rings, segments, uv_fn, scale=(1.0, 1.0, 1.0)):
    prof = [(radius * math.sin(math.pi * i / rings), -radius * math.cos(math.pi * i / rings)) for i in range(rings + 1)]
    prof[0] = (0.0, -radius)
    prof[-1] = (0.0, radius)
    m = lathe(prof, segments, uv_fn)
    return m.transformed(
        lambda p: (centre[0] + p[0] * scale[0], centre[1] + p[1] * scale[1], centre[2] + p[2] * scale[2])
    )


def solid_uv(rect: Rect, size: int):
    """A UV function that pins every corner to the middle of a swatch."""
    c = rect.centre(size)
    return lambda p, u, v, e=0: c


def tangents(positions, normals, uvs, indices):
    """Per-vertex tangents (VEC4) for normal mapping, in glTF's convention.

    The tangent follows increasing u. glTF's UV origin is the top-left, so the bitangent (image "up", which the
    normal maps' green channel uses) follows decreasing v; w carries the handedness.
    """
    n = len(positions)
    tan = [(0.0, 0.0, 0.0)] * n
    bit = [(0.0, 0.0, 0.0)] * n
    for k in range(0, len(indices), 3):
        a, b, c = indices[k : k + 3]
        e1, e2 = sub(positions[b], positions[a]), sub(positions[c], positions[a])
        du1, dv1 = uvs[b][0] - uvs[a][0], -(uvs[b][1] - uvs[a][1])
        du2, dv2 = uvs[c][0] - uvs[a][0], -(uvs[c][1] - uvs[a][1])
        det = du1 * dv2 - du2 * dv1
        if abs(det) < 1e-12:
            continue
        r = 1.0 / det
        t = mul(sub(mul(e1, dv2), mul(e2, dv1)), r)
        bt = mul(sub(mul(e2, du1), mul(e1, du2)), r)
        for i in (a, b, c):
            tan[i] = add(tan[i], t)
            bit[i] = add(bit[i], bt)
    out = []
    for i in range(n):
        nrm = normals[i]
        t = sub(tan[i], mul(nrm, dot(nrm, tan[i])))
        if length(t) < 1e-12:  # no UV gradient (a solid swatch): any tangent perpendicular to the normal works
            t = cross(nrm, (0.0, 1.0, 0.0)) if abs(nrm[1]) < 0.9 else cross(nrm, (1.0, 0.0, 0.0))
        t = norm(t)
        w = 1.0 if dot(cross(nrm, t), bit[i]) >= 0 else -1.0
        out.append((t[0], t[1], t[2], w))
    return out


# ---------------------------------------------------------------------------------------------------------------
# Textures


class Noise:
    """A tileable fractal value-noise table (period × period), sampled with wrap-around."""

    def __init__(self, seed: int, period: int = 256, octaves: int = 5):
        rng = random.Random(seed)
        self.p = period
        table = [0.0] * (period * period)
        amp, total = 1.0, 0.0
        for o in range(octaves):
            cells = 4 * (2**o)
            lattice = [rng.random() for _ in range(cells * cells)]
            step = period / cells
            for y in range(period):
                fy = y / step
                y0 = int(fy)
                ty = fy - y0
                ty = ty * ty * (3 - 2 * ty)
                r0 = (y0 % cells) * cells
                r1 = ((y0 + 1) % cells) * cells
                for x in range(period):
                    fx = x / step
                    x0 = int(fx)
                    tx = fx - x0
                    tx = tx * tx * (3 - 2 * tx)
                    c0 = x0 % cells
                    c1 = (x0 + 1) % cells
                    top = lattice[r0 + c0] + (lattice[r0 + c1] - lattice[r0 + c0]) * tx
                    bot = lattice[r1 + c0] + (lattice[r1 + c1] - lattice[r1 + c0]) * tx
                    table[y * period + x] += amp * (top + (bot - top) * ty)
            total += amp
            amp *= 0.5
        self.t = [v / total for v in table]

    def __call__(self, x: float, y: float) -> float:
        p = self.p
        x0, y0 = math.floor(x), math.floor(y)
        tx, ty = x - x0, y - y0
        x0 %= p
        y0 %= p
        x1, y1 = (x0 + 1) % p, (y0 + 1) % p
        t = self.t
        a = t[y0 * p + x0] + (t[y0 * p + x1] - t[y0 * p + x0]) * tx
        b = t[y1 * p + x0] + (t[y1 * p + x1] - t[y1 * p + x0]) * tx
        return a + (b - a) * ty


class Atlas:
    """Base colour, roughness/metal and height channels for one square texture atlas."""

    def __init__(self, size: int):
        self.size = size
        self.rgb = bytearray(size * size * 3)
        self.rough = bytearray([200]) * (size * size)
        self.metal = bytearray(size * size)
        self.height = [0.0] * (size * size)

    def fill(self, rect: Rect, fn):
        """`fn(u, v, px, py)` returns ((r, g, b) in 0–1, roughness 0–1, metal 0–1, height)."""
        s = self.size
        for py in range(rect.h):
            v = (py + 0.5) / rect.h
            row = (rect.y + py) * s
            for px in range(rect.w):
                u = (px + 0.5) / rect.w
                col, rough, metal, h = fn(u, v, px, py)
                i = row + rect.x + px
                self.rgb[i * 3] = int(clamp(col[0]) * 255 + 0.5)
                self.rgb[i * 3 + 1] = int(clamp(col[1]) * 255 + 0.5)
                self.rgb[i * 3 + 2] = int(clamp(col[2]) * 255 + 0.5)
                self.rough[i] = int(clamp(rough) * 255 + 0.5)
                self.metal[i] = int(clamp(metal) * 255 + 0.5)
                self.height[i] = h

    def base_color_png(self):
        return png(self.size, self.size, self.rgb)

    def metal_rough_png(self):
        """glTF packing: G = roughness, B = metalness (R is unused and left white)."""
        n = self.size * self.size
        out = bytearray(n * 3)
        out[0::3] = bytes([255]) * n
        out[1::3] = self.rough
        out[2::3] = self.metal
        return png(self.size, self.size, out)

    def normal_png(self, strength: float):
        """Tangent-space normals from the height channel (glTF / OpenGL convention: green points up the image)."""
        s, h = self.size, self.height
        out = bytearray(s * s * 3)
        for y in range(s):
            ym, yp = max(y - 1, 0) * s, min(y + 1, s - 1) * s
            row = y * s
            for x in range(s):
                xm, xp = max(x - 1, 0), min(x + 1, s - 1)
                nx = -(h[row + xp] - h[row + xm]) * 0.5 * strength
                ny = (h[yp + x] - h[ym + x]) * 0.5 * strength
                inv = 1.0 / math.sqrt(nx * nx + ny * ny + 1.0)
                i = (row + x) * 3
                out[i] = int((nx * inv * 0.5 + 0.5) * 255 + 0.5)
                out[i + 1] = int((ny * inv * 0.5 + 0.5) * 255 + 0.5)
                out[i + 2] = int((inv * 0.5 + 0.5) * 255 + 0.5)
        return png(s, s, out)


def hex_rgb(h: str):
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) / 255 for i in (0, 2, 4))


def mix(a, b, t):
    return (lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t))


def shade(c, k):
    return (c[0] * k, c[1] * k, c[2] * k)


def png(width: int, height: int, rgb: bytes | bytearray) -> bytes:
    """Encode 8-bit RGB pixels as a PNG, with the Sub filter on every row (it compresses textures well)."""
    stride = width * 3
    raw = bytearray()
    for y in range(height):
        row = rgb[y * stride : (y + 1) * stride]
        filt = bytearray(row)
        for i in range(stride - 1, 2, -1):
            filt[i] = (row[i] - row[i - 3]) & 0xFF
        raw.append(1)
        raw.extend(filt)

    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b"")
    )


# ---------------------------------------------------------------------------------------------------------------
# GLB output


@dataclass
class Node:
    name: str
    translation: tuple = (0.0, 0.0, 0.0)
    mesh: Mesh | None = None
    children: list = field(default_factory=list)


class Glb:
    """Builds a binary glTF 2.0 file: one material per file, one mesh primitive per node."""

    def __init__(self, generator: str):
        self.bin = bytearray()
        self.doc = {
            "asset": {"version": "2.0", "generator": generator},
            "scene": 0,
            "scenes": [{"nodes": []}],
            "nodes": [],
            "meshes": [],
            "materials": [],
            "textures": [],
            "images": [],
            "samplers": [{"magFilter": 9729, "minFilter": 9987, "wrapS": 10497, "wrapT": 10497}],
            "accessors": [],
            "bufferViews": [],
            "buffers": [],
        }
        self.stats = {}

    def _view(self, data: bytes, target=None) -> int:
        while len(self.bin) % 4:
            self.bin.append(0)
        view = {"buffer": 0, "byteOffset": len(self.bin), "byteLength": len(data)}
        if target:
            view["target"] = target
        self.bin.extend(data)
        self.doc["bufferViews"].append(view)
        return len(self.doc["bufferViews"]) - 1

    def _accessor(self, data: bytes, ctype: int, count: int, atype: str, target, **extra) -> int:
        acc = {"bufferView": self._view(data, target), "componentType": ctype, "count": count, "type": atype}
        acc.update(extra)
        self.doc["accessors"].append(acc)
        return len(self.doc["accessors"]) - 1

    def texture(self, png_bytes: bytes, name: str) -> int:
        self.doc["images"].append({"name": name, "mimeType": "image/png", "bufferView": self._view(png_bytes)})
        self.doc["textures"].append({"sampler": 0, "source": len(self.doc["images"]) - 1})
        return len(self.doc["textures"]) - 1

    def material(self, name: str, base: int, metal_rough: int, normal: int, normal_scale=1.0) -> int:
        self.doc["materials"].append(
            {
                "name": name,
                "doubleSided": True,
                "pbrMetallicRoughness": {
                    "baseColorTexture": {"index": base},
                    "metallicRoughnessTexture": {"index": metal_rough},
                    "metallicFactor": 1.0,
                    "roughnessFactor": 1.0,
                },
                "normalTexture": {"index": normal, "scale": normal_scale},
            }
        )
        return len(self.doc["materials"]) - 1

    def _mesh(self, name: str, mesh: Mesh, material: int) -> int:
        positions, normals, uvs, indices = mesh.finish()
        lo = [min(p[i] for p in positions) for i in range(3)]
        hi = [max(p[i] for p in positions) for i in range(3)]
        pos = self._accessor(
            b"".join(struct.pack("<3f", *p) for p in positions), 5126, len(positions), "VEC3", 34962, min=lo, max=hi
        )
        nrm = self._accessor(b"".join(struct.pack("<3f", *n) for n in normals), 5126, len(normals), "VEC3", 34962)
        tex = self._accessor(b"".join(struct.pack("<2f", *t) for t in uvs), 5126, len(uvs), "VEC2", 34962)
        tgt = tangents(positions, normals, uvs, indices)
        tng = self._accessor(b"".join(struct.pack("<4f", *t) for t in tgt), 5126, len(tgt), "VEC4", 34962)
        wide = len(positions) > 65535
        idx_bytes = struct.pack(f"<{len(indices)}{'I' if wide else 'H'}", *indices)
        ind = self._accessor(idx_bytes, 5125 if wide else 5123, len(indices), "SCALAR", 34963)
        self.doc["meshes"].append(
            {
                "name": name,
                "primitives": [
                    {
                        "attributes": {"POSITION": pos, "NORMAL": nrm, "TANGENT": tng, "TEXCOORD_0": tex},
                        "indices": ind,
                        "material": material,
                    }
                ],
            }
        )
        self.stats[name] = {"triangles": len(indices) // 3, "vertices": len(positions)}
        return len(self.doc["meshes"]) - 1

    def node(self, node: Node, material: int) -> int:
        entry = {"name": node.name}
        if any(abs(c) > 0 for c in node.translation):
            entry["translation"] = [float(c) for c in node.translation]
        if node.mesh is not None and node.mesh.tris:
            entry["mesh"] = self._mesh(node.name, node.mesh, material)
        self.doc["nodes"].append(entry)
        index = len(self.doc["nodes"]) - 1
        kids = [self.node(child, material) for child in node.children]
        if kids:
            entry["children"] = kids
        return index

    def root(self, node: Node, material: int):
        self.doc["scenes"][0]["nodes"].append(self.node(node, material))

    def to_bytes(self) -> bytes:
        while len(self.bin) % 4:
            self.bin.append(0)
        self.doc["buffers"] = [{"byteLength": len(self.bin)}]
        doc = {k: v for k, v in self.doc.items() if v != []}
        js = json.dumps(doc, separators=(",", ":")).encode()
        js += b" " * (-len(js) % 4)
        total = 12 + 8 + len(js) + 8 + len(self.bin)
        return (
            struct.pack("<III", 0x46546C67, 2, total)
            + struct.pack("<II", len(js), 0x4E4F534A)
            + js
            + struct.pack("<II", len(self.bin), 0x004E4942)
            + bytes(self.bin)
        )


# ---------------------------------------------------------------------------------------------------------------
# GLB inspection (used by the checks)


def read_glb(data: bytes):
    """Parse a GLB: returns (json document, binary chunk). Raises ValueError on a malformed file."""
    magic, version, total = struct.unpack_from("<III", data, 0)
    if magic != 0x46546C67 or version != 2 or total != len(data):
        raise ValueError("not a glTF 2.0 binary, or its length field is wrong")
    jlen, jtype = struct.unpack_from("<II", data, 12)
    if jtype != 0x4E4F534A:
        raise ValueError("first chunk is not JSON")
    doc = json.loads(data[20 : 20 + jlen])
    off = 20 + jlen
    blen, btype = struct.unpack_from("<II", data, off)
    if btype != 0x004E4942:
        raise ValueError("second chunk is not BIN")
    return doc, data[off + 8 : off + 8 + blen]


def describe_glb(data: bytes):
    """Per-node summary: name, translation, parent, triangles, and the piece-space bounds of all meshes."""
    doc, _ = read_glb(data)
    nodes = doc["nodes"]
    parent = {}
    for i, n in enumerate(nodes):
        for c in n.get("children", []):
            parent[c] = i

    def world_offset(i):
        t = (0.0, 0.0, 0.0)
        while i is not None:
            t = add(t, tuple(nodes[i].get("translation", (0.0, 0.0, 0.0))))
            i = parent.get(i)
        return t

    out, lo, hi = {}, [math.inf] * 3, [-math.inf] * 3
    for i, n in enumerate(nodes):
        tris = 0
        if "mesh" in n:
            for prim in doc["meshes"][n["mesh"]]["primitives"]:
                tris += doc["accessors"][prim["indices"]]["count"] // 3
                acc = doc["accessors"][prim["attributes"]["POSITION"]]
                off = world_offset(i)
                for k in range(3):
                    lo[k] = min(lo[k], acc["min"][k] + off[k])
                    hi[k] = max(hi[k], acc["max"][k] + off[k])
        out[n["name"]] = {
            "translation": tuple(n.get("translation", (0.0, 0.0, 0.0))),
            "parent": nodes[parent[i]]["name"] if i in parent else None,
            "triangles": tris,
        }
    return out, (tuple(lo), tuple(hi))
