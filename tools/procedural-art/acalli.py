#!/usr/bin/env python3
"""aztecs.rook: the acalli, a dugout war canoe with a wall of feathered shields.

Shot sheet: docs/piece-clips/pilot/aztecs.md (`aztecs.rook`). Replaces the primitive canoe that
Game/Assets/ChessVR/Runtime/Greybox/AztecPieces.cs builds, and keeps its part names and pivots, so the castling clip
in AztecKingRecords (paddles up +40° X, shields up −15° X) works on it unchanged.

Writes one GLB per side to tools/procedural-art/out/:
    python3 tools/procedural-art/acalli.py            # build both sides and check them
    python3 tools/procedural-art/acalli.py --size 512 # smaller atlas, for a quick look

The three kneeling paddlers are stand-ins until the Aztec Pawn (commoner in ichcahuipilli) is commissioned.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import itertools

import procart as pa
from procart import Rect, hex_rgb, mix, shade, smoothstep

PIECE = "aztecs.rook.acalli"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")

# ---------------------------------------------------------------------------------------------------------------
# Spec: the greybox's part pivots (AztecPieces.BuildCanoe) and the piece budget (docs/asset-picks/pieces §3)

PIVOTS = {
    "Base": (0.0, 0.0, 0.0),
    "Hull": (0.0, 0.014, 0.0),
    "Crew": (0.0, 0.022, 0.0),
    "Shields": (0.0, 0.024, 0.012),
    "Paddles": (0.0, 0.024, -0.012),
    "Banner": (-0.0305, 0.0195, 0.0),
}
SQUARE = 0.08  # GreyboxBoard.SquareSize
BASE_RADIUS = 0.026  # AztecPieces.BaseRadius
MAX_TRIANGLES = 25_000  # Rook budget

# ---------------------------------------------------------------------------------------------------------------
# Palette (civ kit: turquoise, quetzal green, cochineal red, with gold) and the two sides

TURQUOISE = hex_rgb("#1A9E8F")
BRIGHT_TURQUOISE = hex_rgb("#2EC4B6")
QUETZAL = hex_rgb("#2E7D32")
COCHINEAL = hex_rgb("#B0182F")
GOLD = hex_rgb("#C9A227")
CREAM = hex_rgb("#EFE6CF")
INK = hex_rgb("#1E1A16")  # codex-style outlines

# The kit: "White and black sides differ in feather colours". The bases also differ so the side reads at 2 m.
SIDES = {
    "white": {
        "feather": (QUETZAL, BRIGHT_TURQUOISE),
        "band": TURQUOISE,
        "trim": TURQUOISE,
        "stone": (hex_rgb("#E4DDCC"), hex_rgb("#CFC6B2")),
        "banner": (TURQUOISE, CREAM),
    },
    "black": {
        "feather": (COCHINEAL, hex_rgb("#2A1416")),
        "band": COCHINEAL,
        "trim": COCHINEAL,
        "stone": (hex_rgb("#34302D"), hex_rgb("#22201E")),
        "banner": (COCHINEAL, CREAM),
    },
}

# ---------------------------------------------------------------------------------------------------------------
# Atlas layout, designed at 1024 px and scaled for other sizes

LAYOUT = {
    "wood_out": (0, 0, 1024, 288),
    "wood_in": (0, 288, 1024, 160),
    "shield0": (0, 448, 256, 256),
    "shield1": (256, 448, 256, 256),
    "shield2": (512, 448, 256, 256),
    "reed": (768, 448, 256, 128),
    "paddle": (768, 576, 256, 128),
    "cotton": (0, 704, 256, 160),
    "feather": (256, 704, 128, 160),
    "banner": (384, 704, 192, 160),
    "stone": (576, 704, 192, 160),
    "trim": (768, 704, 256, 160),
    "skin": (0, 864, 128, 160),
    "hair": (128, 864, 128, 160),
    "band": (256, 864, 128, 160),
    "gold": (384, 864, 128, 160),
    "darkwood": (512, 864, 128, 160),
    "spare": (640, 864, 384, 160),
}


def layout(size):
    k = size / 1024
    return {name: Rect(int(x * k), int(y * k), int(w * k), int(h * k)) for name, (x, y, w, h) in LAYOUT.items()}


# ---------------------------------------------------------------------------------------------------------------
# Geometry. Everything is built in piece space (pivot at the base centre), then moved into its part's space.

L2 = 0.035  # half the hull's length
WALL = 0.0016
FLOOR = 0.0018
T_CAVITY = 0.79  # the hollow runs to here; the ends are left solid, as in a dugout
RAKE = 0.004  # the squared ends overhang: the top is this much longer than the bottom
CREW_X = (-0.0185, 0.0005, 0.0195)
SHIELD_X = (-0.0195, 0.0, 0.0195)
SHIELD_R = 0.0068
SHIELD_Y = 0.0205
SHIELD_Z = 0.0112


def hull_frame(t):
    """Half-beam at the gunwale, bottom height and gunwale height at station t (−1 stern … +1 bow)."""
    a = abs(t)
    half_beam = 0.0098 * (1 - 0.26 * a**3)
    bottom = 0.0062 + 0.0034 * max(0.0, (a - 0.5) / 0.5) ** 2
    gunwale = 0.0178 + 0.0036 * a**3
    return half_beam, bottom, gunwale


def section(t, inner):
    """One side-to-side cross-section, left gunwale → keel → right gunwale, as (y, z) pairs."""
    half_beam, bottom, gunwale = hull_frame(t)
    if inner:
        half_beam -= WALL
        bottom += FLOOR
    pts = []
    k = 7
    for side, thetas in ((-1, range(0, k)), (1, range(k - 2, -1, -1))):
        for i in thetas:
            th = (math.pi / 2) * i / (k - 1)
            c, s = math.cos(th), math.sin(th)
            y = gunwale - (gunwale - bottom) * (s**0.5)
            flare = 0.88 + 0.12 * (y - bottom) / (gunwale - bottom)
            z = side * half_beam * (c**0.5) * flare
            if inner and abs(t) > T_CAVITY:
                y = gunwale  # solid end: the "inner" surface is the flat deck
            pts.append((y, z))
    return pts


def station_x(t, y):
    _half_beam, bottom, gunwale = hull_frame(t)
    w = smoothstep(0.80, 1.0, abs(t))
    return math.copysign(abs(t) * L2 - RAKE * w * (gunwale - y) / (gunwale - bottom), t)


def build_hull(R, size):
    ts = [-1.0, -0.97, -0.92, -0.86, -0.80]
    ts += [-0.78 + 1.56 * i / 14 for i in range(15)]
    ts += [0.80, 0.86, 0.92, 0.97, 1.0]
    m = pa.Mesh()
    grid = []
    for t in ts:
        outer = section(t, inner=False)
        inner = list(reversed(section(t, inner=True)))  # right gunwale → keel → left gunwale
        loop = outer + inner
        grid.append([m.vertex((station_x(t, y), y, z)) for y, z in loop])
    n_out = len(section(0.0, False))
    cols = len(grid[0])

    def uv(col, row, edge):
        x = m.pos[grid[row][col]][0]
        u = (x + L2) / (2 * L2)
        if edge < n_out - 1:  # outer skin
            return R["wood_out"].uv(u, 0.06 + 0.88 * col / (n_out - 1), size)
        if edge == n_out - 1 or edge == cols - 1:  # the two rims: worn top edge
            return R["wood_out"].uv(u, 0.02 if col in (0, n_out - 1) else 0.045, size)
        return R["wood_in"].uv(u, (col - n_out) / (n_out - 1), size)  # inside

    for r in range(len(ts) - 1):
        for e in range(cols):
            c2 = (e + 1) % cols
            a, b, c, d = grid[r][e], grid[r][c2], grid[r + 1][c2], grid[r + 1][e]
            m.quad(a, b, c, d, uv(e, r, e), uv(c2, r, e), uv(c2, r + 1, e), uv(e, r + 1, e))

    # End caps: the squared bow and stern faces (end grain).
    for r in (0, len(ts) - 1):
        ring = grid[r]
        pts = [m.pos[i] for i in ring]
        centre = m.vertex(tuple(sum(p[k] for p in pts) / len(pts) for k in range(3)))

        def cap_uv(p):
            return R["wood_in"].uv(0.02 + 0.06 * (p[2] / 0.012 + 1) / 2, 0.2 + 0.6 * (0.02 - p[1]) / 0.015, size)

        for e in range(cols):
            a, b = ring[e], ring[(e + 1) % cols]
            m.tri(centre, a, b, cap_uv(m.pos[centre]), cap_uv(m.pos[a]), cap_uv(m.pos[b]))
    return m.outward()


def build_crew(R, size):
    cotton, skin, hair, band = R["cotton"], R["skin"], R["hair"], R["band"]
    m = pa.Mesh()
    torso_profile = [
        (0.0, 0.0095),
        (0.0043, 0.0095),
        (0.0040, 0.0128),
        (0.0047, 0.0190),
        (0.0043, 0.0232),
        (0.0018, 0.0258),
        (0.0, 0.0264),
    ]
    for xc in CREW_X:
        torso = pa.lathe(torso_profile, 14, lambda p, u, v, e: cotton.uv(u, 1 - v, size))
        torso = torso.transformed(lambda p, xc=xc: (xc + p[0] * 0.78, p[1], p[2])).outward((xc, 0.017, 0.0))
        head_c = (xc + 0.0004, 0.0293, 0.0)
        head = pa.sphere(head_c, 0.0034, 7, 12, pa.solid_uv(skin, size)).outward(head_c)
        # Hair: a cap over the crown, lower at the back.
        cap_prof = [(0.0036 * math.sin(math.radians(a)), 0.0036 * math.cos(math.radians(a))) for a in range(0, 106, 15)]
        cap_prof[0] = (0.0, 0.0036)
        hair_cap = pa.lathe(cap_prof, 12, pa.solid_uv(hair, size))
        hair_cap = hair_cap.transformed(lambda p, c=head_c: pa.add(c, pa.add(pa.rot_z(p, 14), (-0.0003, 0.0002, 0.0))))
        hair_cap = hair_cap.outward(head_c)
        # Headband: a cord round the brow.
        tor_prof = [
            (0.0036 + 0.00055 * math.cos(a * math.pi / 3), 0.00055 * math.sin(a * math.pi / 3)) for a in range(6)
        ]
        headband = pa.lathe(tor_prof, 14, pa.solid_uv(band, size), closed_profile=True)
        headband = headband.transformed(lambda p, c=head_c: pa.add(c, pa.add(pa.rot_z(p, 14), (0.0, 0.0006, 0.0))))
        headband = headband.outward(pa.add(head_c, (0.0, 0.0006, 0.0)))
        m.extend(torso).extend(head).extend(hair_cap).extend(headband)
        # Arms reach to this crewman's paddle.
        grip, low = paddle_points(xc)
        hand2 = pa.vlerp(grip, low, 0.30)
        for shoulder, hand in (((xc, 0.0230, -0.0041), grip), ((xc, 0.0230, 0.0041), hand2)):
            arm = pa.tube(shoulder, hand, [0.0011, 0.0009], 6, pa.solid_uv(skin, size)).outward(
                pa.vlerp(shoulder, hand, 0.5)
            )
            fist = pa.sphere(hand, 0.0010, 4, 8, pa.solid_uv(skin, size)).outward(hand)
            m.extend(arm).extend(fist)
    return m


def paddle_points(xc):
    """The grip (at the paddler's hand) and the blade tip (in the water, outside the hull on the player's side)."""
    return (xc + 0.0040, 0.0255, -0.0058), (xc + 0.0060, 0.0068, -0.0195)


def lens(length, profile, thickness, uv_fn):
    """A leaf shape along +Y: `profile` is (width radius, fraction along) and the section is flattened to `thickness`."""
    prof = [(0.0, 0.0)] + [(r, f * length) for r, f in profile] + [(0.0, length)]
    return pa.lathe(prof, 8, uv_fn), thickness


def build_paddles(R, size):
    paddle, darkwood = R["paddle"], R["darkwood"]
    m = pa.Mesh()
    for xc in CREW_X:
        grip, tip = paddle_points(xc)
        axis = pa.norm(pa.sub(grip, tip))
        blade_len = 0.0090
        prof = [(0.0011, 0.08), (0.0017, 0.33), (0.0016, 0.60), (0.0009, 0.86), (0.0005, 0.97)]
        blade, thick = lens(blade_len, prof, 0.22, lambda p, u, v, e: paddle.uv(0.5 + p[0] / 0.0036, v, size))
        blade = pa.place(blade, tip, axis, hint=(1.0, 0.0, 0.0), scale=(1.0, 1.0, thick))
        shaft_start = pa.add(tip, pa.mul(axis, blade_len * 0.92))
        shaft_end = pa.add(grip, pa.mul(axis, 0.0012))
        shaft = pa.tube(shaft_start, shaft_end, [0.00045, 0.00045], 6, lambda p, u, v, e: paddle.uv(u, 0.5, size))
        knob = pa.sphere(shaft_end, 0.0006, 4, 6, pa.solid_uv(darkwood, size))
        m.extend(blade.outward(pa.add(tip, pa.mul(axis, blade_len / 2)))).extend(
            shaft.outward(pa.vlerp(shaft_start, shaft_end, 0.5))
        )
        m.extend(knob.outward(shaft_end))
    return m


def feather(attach, direction, length, width, R, size, hint=(1.0, 0.0, 0.0)):
    prof = [(width * 0.55, 0.12), (width, 0.45), (width * 0.75, 0.80), (width * 0.25, 0.97)]
    f, thick = lens(length, prof, 0.25, lambda p, u, v, e: R["feather"].uv(0.5 + p[0] / (2 * width), v, size))
    f = pa.place(f, attach, direction, hint=hint, scale=(1.0, 1.0, thick))
    return f.outward(pa.add(attach, pa.mul(pa.norm(direction), length / 2)))


def build_shields(R, size):
    m = pa.Mesh()
    r = SHIELD_R
    prof = [
        (0.0, 0.0009),
        (0.35 * r, 0.00082),
        (0.70 * r, 0.0006),
        (0.92 * r, 0.0003),
        (r, 0.0),
        (r, -0.0005),
        (0.95 * r, -0.0007),
        (0.0, -0.0005),
    ]
    for i, xc in enumerate(SHIELD_X):
        design, gold, reed = R[f"shield{i}"], R["gold"], R["reed"]

        def uv(p, u, v, e, design=design, gold=gold, reed=reed):
            if e <= 3:  # the feathered front, seen from the opponent's side (+Z)
                return design.uv(0.5 - p[0] / (2 * r), 0.5 + p[2] / (2 * r), size)
            if e <= 5:  # rim
                return gold.centre(size)
            return reed.uv(0.5 + p[0] / (2 * r), 0.5 + p[2] / (2 * r), size)  # woven cane back

        disc = pa.lathe(prof, 22, uv)
        centre = (xc, SHIELD_Y, SHIELD_Z)
        disc = disc.transformed(lambda p, c=centre: pa.add(c, pa.rot_x(p, 90))).outward(centre)
        m.extend(disc)
        # Feather pendants hang from the lower rim, fanned out a little and leaning forward.
        for k, ang in enumerate((-44, -22, 0, 22, 44)):
            a = math.radians(ang)
            attach = (xc + 0.9 * r * math.sin(a), SHIELD_Y - 0.9 * r * math.cos(a), SHIELD_Z + 0.0007)
            direction = (math.sin(a) * 0.45, -1.0, 0.16)
            m.extend(feather(attach, direction, 0.0058 + 0.0006 * (k % 2), 0.00085, R, size))
    return m


def build_banner(R, size):
    m = pa.Mesh()
    x0 = PIVOTS["Banner"][0]
    top = 0.066
    pole = pa.tube(
        (x0, 0.0185, 0.0), (x0, top, 0.0), [0.00068, 0.00058], 6, lambda p, u, v, e: R["darkwood"].uv(u, v, size)
    )
    m.extend(pole.outward((x0, 0.04, 0.0)))
    finial = pa.sphere((x0, top + 0.0009, 0.0), 0.0011, 5, 8, pa.solid_uv(R["gold"], size))
    m.extend(finial.outward((x0, top + 0.0009, 0.0)))
    # The panel: a small feather-work banner on the pole, facing both players.
    xa, xb, ya, yb, hz = x0 + 0.0007, x0 + 0.0167, 0.0495, 0.0615, 0.00028
    ban, gold = R["banner"], R["gold"]
    panel = pa.Mesh()
    corners = {}
    for sx, x in (("a", xa), ("b", xb)):
        for sy, y in (("a", ya), ("b", yb)):
            for sz, z in (("f", hz), ("k", -hz)):
                corners[sx + sy + sz] = panel.vertex((x, y, z))

    def face_uv(key, front):
        x = (panel.pos[corners[key]][0] - xa) / (xb - xa)
        y = (panel.pos[corners[key]][1] - ya) / (yb - ya)
        return ban.uv(1 - x if front else x, 1 - y, size)  # each player sees the design the right way round

    for keys, front in ((("aaf", "baf", "bbf", "abf"), True), (("aak", "abk", "bbk", "bak"), False)):
        panel.quad(*(corners[k] for k in keys), *(face_uv(k, front) for k in keys))
    g = gold.centre(size)
    for keys in (
        ("aaf", "aak", "bak", "baf"),
        ("abf", "bbf", "bbk", "abk"),
        ("baf", "bak", "bbk", "bbf"),
        ("aaf", "abf", "abk", "aak"),
    ):
        panel.quad(*(corners[k] for k in keys), g, g, g, g)
    m.extend(panel.outward(((xa + xb) / 2, (ya + yb) / 2, 0.0)))
    # A plume of three feathers on top of the pole, broad side to the players.
    for ang in (-28, 0, 28):
        a = math.radians(ang)
        m.extend(feather((x0, top + 0.0012, 0.0), (math.sin(a), math.cos(a), 0.0), 0.0085, 0.0011, R, size))
    return m


def build_base(R, size):
    m = pa.Mesh()
    top = [(0.0, 0.006), (0.0245, 0.006), (0.0256, 0.0057)]
    side = [(0.0256, 0.0057), (0.026, 0.0052), (0.026, 0.0008), (0.0257, 0.0)]
    bottom = [(0.0257, 0.0), (0.0, 0.0)]
    m.extend(pa.lathe(top, 48, lambda p, u, v, e: R["stone"].uv(0.5 + p[0] / 0.054, 0.5 + p[2] / 0.054, size)))
    m.extend(pa.lathe(side, 48, lambda p, u, v, e: R["trim"].uv((u * 4) % 1.0, v, size)))
    m.extend(pa.lathe(bottom, 48, pa.solid_uv(R["darkwood"], size)))
    return m.outward((0.0, 0.003, 0.0))


def build_parts(size):
    R = layout(size)
    parts = {
        "Base": build_base(R, size),
        "Hull": build_hull(R, size),
        "Crew": build_crew(R, size),
        "Shields": build_shields(R, size),
        "Paddles": build_paddles(R, size),
        "Banner": build_banner(R, size),
    }
    return {name: mesh.transformed(lambda p, o=PIVOTS[name]: pa.sub(p, o)) for name, mesh in parts.items()}


# ---------------------------------------------------------------------------------------------------------------
# Textures


def paint_shared(atlas: pa.Atlas, R, n1: pa.Noise, n2: pa.Noise):
    def wood(base_dark, base_light, adze, wet_band, edge_wear):
        def fn(u, v, px, py):
            warp = n1(px * 0.07, py * 0.22)
            rings = math.sin(py * 0.33 + warp * 10.0)
            fib = n2(px * 0.55, py * 3.2)
            k = 0.5 + 0.22 * rings + 0.5 * (fib - 0.5)
            col = mix(base_dark, base_light, pa.clamp(k))
            # Adze scallops in staggered rows.
            cw, ch = 46, 20
            row = py // ch
            off = (row % 2) * cw * 0.5 + 13 * n1(row * 7.0, 3.0)
            dx = (((px + off) % cw) / cw - 0.5) * 2
            dy = ((py % ch) / ch - 0.5) * 2
            dish = max(0.0, 1 - dx * dx - dy * dy)
            depth = adze * (0.55 + 0.45 * n1(px * 0.04 + 40, py * 0.15))
            col = shade(col, 1 - 0.10 * depth * dish + 0.05 * depth * (1 - dish))
            rough = 0.80 - 0.10 * fib
            if wet_band:
                wet = smoothstep(0.27, 0.17, abs(v - 0.5))
                col = mix(col, mix(shade(col, 0.55), hex_rgb("#3B3A2C"), 0.35), 0.65 * wet)
                rough = pa.lerp(rough, 0.45, wet)
            if edge_wear:
                wear = smoothstep(0.07, 0.0, min(v, 1 - v))
                col = mix(col, shade(base_light, 1.12), 0.55 * wear)
            height = 0.35 * fib + 0.12 * rings - 0.9 * depth * dish * dish
            return col, rough, 0.0, height

        return fn

    atlas.fill(R["wood_out"], wood(hex_rgb("#5A3A22"), hex_rgb("#93683F"), 0.7, True, True))
    atlas.fill(R["wood_in"], wood(hex_rgb("#3F2817"), hex_rgb("#6A4529"), 1.0, False, False))

    def paddle(u, v, px, py):
        fib = n2(px * 0.8, py * 2.4 + 90)
        streak = math.sin(px * 0.05 + 6 * n1(px * 0.05, py * 0.3 + 70))
        col = mix(hex_rgb("#8F6A45"), hex_rgb("#B98F62"), pa.clamp(0.5 + 0.2 * streak + 0.6 * (fib - 0.5)))
        return col, 0.62, 0.0, 0.3 * fib

    atlas.fill(R["paddle"], paddle)

    def cotton(u, v, px, py):
        s1 = (u * 9 + v * 5) % 1.0
        s2 = (u * 9 - v * 5) % 1.0
        d = min(s1, 1 - s1, s2, 1 - s2)
        puff = smoothstep(0.0, 0.22, d)
        col = shade(hex_rgb("#EAE1CA"), 0.80 + 0.17 * puff + 0.06 * (n2(px * 1.5, py * 1.5) - 0.5))
        if d < 0.035:
            col = mix(col, hex_rgb("#A89B80"), 0.55)
        return col, 0.95, 0.0, puff

    atlas.fill(R["cotton"], cotton)

    def reed(u, v, px, py):
        w = 16
        across = ((px // w) + (py // w)) % 2
        f = ((py % w) / w) if across == 0 else ((px % w) / w)
        k = math.sin(math.pi * f)
        col = shade(
            mix(hex_rgb("#8C7245"), hex_rgb("#BFA36C"), 0.5 + 0.5 * (n2(px * 0.7, py * 0.7) - 0.5) * 2), 0.78 + 0.22 * k
        )
        return col, 0.85, 0.0, k

    atlas.fill(R["reed"], reed)

    fret = fret_path()
    designs = [
        (TURQUOISE, CREAM, GOLD, "mosaic"),
        (COCHINEAL, GOLD, CREAM, "feathers"),
        (GOLD, COCHINEAL, TURQUOISE, "feathers"),
    ]
    for i, (field, band, rim, finish) in enumerate(designs):
        atlas.fill(R[f"shield{i}"], shield_painter(field, band, rim, finish, fret, n1))

    def solid(col, rough, metal=0.0, grain=0.04):
        return lambda u, v, px, py: (shade(col, 1 + grain * (n2(px * 1.3, py * 1.3) - 0.5) * 2), rough, metal, 0.0)

    atlas.fill(R["skin"], solid(hex_rgb("#8D5A3B"), 0.55))
    atlas.fill(R["hair"], solid(hex_rgb("#1C1917"), 0.5))
    atlas.fill(R["gold"], solid(GOLD, 0.32, 0.85, 0.02))
    atlas.fill(R["darkwood"], solid(hex_rgb("#4A3220"), 0.72, 0.0, 0.10))
    atlas.fill(R["spare"], solid((0.5, 0.5, 0.5), 0.8, 0.0, 0.0))


def fret_path():
    """An original step-fret (xicalcoliuhqui): stairs climbing from the lower left into a squared spiral."""
    return [
        (-1.3, -0.50),
        (-0.56, -0.50),
        (-0.56, -0.30),
        (-0.36, -0.30),
        (-0.36, -0.10),
        (-0.16, -0.10),
        (-0.16, 0.10),
        (0.02, 0.10),
        (0.02, 0.50),
        (0.52, 0.50),
        (0.52, -0.10),
        (0.22, -0.10),
        (0.22, 0.30),
        (0.36, 0.30),
        (0.36, 0.12),
    ]


def seg_dist(px, py, a, b):
    ax, ay = a
    bx, by = b
    dx, dy = bx - ax, by - ay
    t = pa.clamp(((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)


def shield_painter(field, band, rim, finish, path, noise):
    segs = list(itertools.pairwise(path))
    half = 0.066
    line = 0.022

    def fn(u, v, px, py):
        x, y = (u - 0.5) * 2, (0.5 - v) * 2
        r = math.hypot(x, y)
        height = 0.0
        if finish == "mosaic":
            tx, ty = x * 9 + 9, y * 9 + 9
            cx, cy = math.floor(tx + (math.floor(ty) % 2) * 0.5), math.floor(ty)
            col = shade(field, 0.88 + 0.2 * noise(cx * 13.0, cy * 7.0))
            fx, fy = (tx + (math.floor(ty) % 2) * 0.5) % 1.0, ty % 1.0
            if min(fx, 1 - fx, fy, 1 - fy) < 0.07:
                col, height = shade(field, 0.55), -0.6
            rough = 0.45
        else:  # rows of small overlapping feathers
            fy = y * 11
            row = math.floor(fy)
            fx = x * 11 + (row % 2) * 0.5
            lx, ly = fx % 1.0 - 0.5, fy % 1.0
            tip = lx * lx * 2.2 + (1 - ly) * 0.9
            col = shade(field, 0.80 + 0.22 * smoothstep(0.95, 0.2, tip) + 0.06 * (noise(px * 1.1, py * 1.1) - 0.5))
            height = 0.5 * smoothstep(0.95, 0.2, tip)
            rough = 0.5
        metal = 0.0
        d = min(seg_dist(x, y, a, b) for a, b in segs)
        if d < half:
            col, height = shade(band, 0.95 + 0.08 * (noise(px * 0.9, py * 0.9) - 0.5)), 0.7
        elif d < half + line:
            col, height = INK, 0.2
        if r > 0.84:
            col, height = shade(rim, 0.97 + 0.06 * math.sin(math.atan2(y, x) * 40)), 0.9
            if rim == GOLD:
                metal, rough = 0.6, 0.35
        elif r > 0.84 - line:
            col, height = INK, 0.2
        if r > 0.985:
            col = shade(col, 0.7)
        return col, rough, metal, height

    return fn


def paint_side(atlas: pa.Atlas, R, side: dict, n1: pa.Noise, n2: pa.Noise):
    base_col, tip_col = side["feather"]

    def feather_fn(u, v, px, py):
        c = mix(base_col, tip_col, smoothstep(0.45, 0.92, v))
        off = abs(u - 0.5)
        barbs = 0.5 + 0.5 * math.sin(v * 70 - off * 45)
        c = shade(c, 0.86 + 0.14 * barbs)
        height = 0.3 * barbs
        if off < 0.035:
            c, height = mix(c, CREAM, 0.35), 1.0
        if off > 0.42:
            c = shade(c, 0.75)
        return c, 0.42, 0.0, height

    atlas.fill(R["feather"], feather_fn)

    light, dark = side["stone"]

    def stone(u, v, px, py):
        n = n1(px * 0.9 + 17, py * 0.9 + 31)
        speck = n2(px * 2.5, py * 2.5)
        c = mix(dark, light, pa.clamp(0.25 + n))
        if speck > 0.72:
            c = shade(c, 0.8)
        return c, 0.6, 0.0, 0.4 * n + 0.2 * speck

    atlas.fill(R["stone"], stone)

    trim = side["trim"]

    def trim_fn(u, v, px, py):
        if 0.12 < v < 0.2 or 0.8 < v < 0.88:
            return shade(GOLD, 1.0), 0.32, 0.8, 0.6
        return shade(trim, 0.95 + 0.08 * (n2(px, py) - 0.5)), 0.45, 0.0, 0.0

    atlas.fill(R["trim"], trim_fn)
    atlas.fill(R["band"], lambda u, v, px, py: (side["band"], 0.6, 0.0, 0.0))

    a, b = side["banner"]

    def banner(u, v, px, py):
        if u < 0.08 or u > 0.92 or v < 0.1 or v > 0.9:
            return GOLD, 0.35, 0.6, 0.6
        cu, cv = (u - 0.08) / 0.84 * 4, (v - 0.1) / 0.8 * 3
        fu, fv = cu % 1.0, cv % 1.0
        if min(fu, 1 - fu, fv, 1 - fv) < 0.05 or u < 0.1 or u > 0.9 or v < 0.12 or v > 0.88:
            return INK, 0.6, 0.0, 0.1
        c = a if (int(cu) + int(cv)) % 2 == 0 else b
        return shade(c, 0.94 + 0.1 * (n2(px * 1.2, py * 1.2) - 0.5)), 0.55, 0.0, 0.3

    atlas.fill(R["banner"], banner)


# ---------------------------------------------------------------------------------------------------------------
# Build and check


def build(size: int, out_dir: str):
    os.makedirs(out_dir, exist_ok=True)
    R = layout(size)
    print("Building geometry…")
    parts = build_parts(size)
    print("Painting textures…")
    n1, n2 = pa.Noise(7, octaves=4), pa.Noise(11, octaves=4)
    shared = pa.Atlas(size)
    paint_shared(shared, R, n1, n2)

    results = {}
    for side_name, side in SIDES.items():
        atlas = pa.Atlas(size)
        atlas.rgb[:] = shared.rgb
        atlas.rough[:] = shared.rough
        atlas.metal[:] = shared.metal
        atlas.height = list(shared.height)
        paint_side(atlas, R, side, n1, n2)

        glb = pa.Glb(f"ChessVR tools/procedural-art/acalli.py ({side_name})")
        mat = glb.material(
            f"{PIECE}.{side_name}",
            glb.texture(atlas.base_color_png(), f"{PIECE}.{side_name}.basecolor"),
            glb.texture(atlas.metal_rough_png(), f"{PIECE}.{side_name}.metalrough"),
            glb.texture(atlas.normal_png(strength=3.0), f"{PIECE}.{side_name}.normal"),
            normal_scale=0.8,
        )
        root = pa.Node(PIECE, children=[pa.Node(name, PIVOTS[name], mesh) for name, mesh in parts.items()])
        glb.root(root, mat)
        data = glb.to_bytes()
        path = os.path.join(out_dir, f"{PIECE}.{side_name}.glb")
        with open(path, "wb") as f:
            f.write(data)
        if side_name == "white":
            with open(os.path.join(out_dir, f"{PIECE}.atlas.{side_name}.png"), "wb") as f:
                f.write(atlas.base_color_png())
        results[side_name] = (path, data, glb.stats)
    return results


def check(data: bytes):
    """Assert the GLB matches the spec. Returns the summary used in the report."""
    nodes, (lo, hi) = pa.describe_glb(data)
    problems = []
    for name, pivot in PIVOTS.items():
        n = nodes.get(name)
        if n is None:
            problems.append(f"missing part node {name}")
            continue
        if n["parent"] != PIECE:
            problems.append(f"{name} should be a child of {PIECE}")
        if any(abs(a - b) > 1e-6 for a, b in zip(n["translation"], pivot, strict=True)):
            problems.append(f"{name} pivot {n['translation']} should be {pivot}")
    total = sum(n["triangles"] for n in nodes.values())
    if total > MAX_TRIANGLES:
        problems.append(f"{total} triangles is over the Rook budget of {MAX_TRIANGLES}")
    half = SQUARE / 2
    if lo[0] < -half or hi[0] > half or lo[2] < -half or hi[2] > half:
        problems.append(f"footprint x {lo[0]:.4f}…{hi[0]:.4f}, z {lo[2]:.4f}…{hi[2]:.4f} leaves the 8 cm square")
    if lo[1] < -1e-6:
        problems.append(f"geometry goes below the board (y = {lo[1]:.4f})")
    summary = {
        "parts": {k: v["triangles"] for k, v in nodes.items() if v["triangles"]},
        "triangles": total,
        "bounds_cm": {
            "x": [round(lo[0] * 100, 2), round(hi[0] * 100, 2)],
            "y": [round(lo[1] * 100, 2), round(hi[1] * 100, 2)],
            "z": [round(lo[2] * 100, 2), round(hi[2] * 100, 2)],
        },
    }
    return problems, summary


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--size", type=int, default=1024, help="atlas size in pixels (default 1024)")
    ap.add_argument("--out", default=OUT, help="output folder")
    args = ap.parse_args()
    results = build(args.size, args.out)
    failed = False
    report = {}
    for side, (path, data, _stats) in results.items():
        problems, summary = check(data)
        summary["bytes"] = len(data)
        report[side] = summary
        print(
            f"{os.path.relpath(path)}: {summary['triangles']} triangles, {len(data) / 1e6:.2f} MB, bounds (cm) {summary['bounds_cm']}"
        )
        for p in problems:
            print(f"  FAIL {p}")
            failed = True
    print("Parts:", json.dumps(report["white"]["parts"]))
    with open(os.path.join(args.out, f"{PIECE}.report.json"), "w") as f:
        json.dump(report, f, indent=2)
    if failed:
        sys.exit(1)
    print("All checks passed.")


if __name__ == "__main__":
    main()
