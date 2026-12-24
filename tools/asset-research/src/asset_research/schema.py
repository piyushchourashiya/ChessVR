"""Check every data file against its JSON Schema (needs the ``jsonschema`` dev dependency)."""

from __future__ import annotations

import json
from pathlib import Path

from asset_research.model import data_files
from asset_research.paths import SCHEMA_DIR


class SchemaUnavailable(RuntimeError):
    pass


def check_schemas(root: Path) -> list[str]:
    """One message per schema violation, as ``file: path.to.field: message``."""
    try:
        from jsonschema import Draft202012Validator
        from referencing import Registry, Resource
    except ImportError as e:  # pragma: no cover - depends on the environment
        raise SchemaUnavailable("pip install 'jsonschema>=4.18' (or the [dev] extra) to check the schemas") from e

    schema_dir = root / SCHEMA_DIR
    schemas = {p.name: json.loads(p.read_text(encoding="utf-8")) for p in sorted(schema_dir.glob("*.schema.json"))}
    registry = Registry().with_resources((name, Resource.from_contents(s)) for name, s in schemas.items())
    problems = []
    for name, s in schemas.items():
        for err in Draft202012Validator(Draft202012Validator.META_SCHEMA).iter_errors(s):
            problems.append(f"{SCHEMA_DIR / name}: invalid schema: {err.message}")
    for path in data_files(root):
        rel = path.relative_to(root).as_posix()
        doc = json.loads(path.read_text(encoding="utf-8"))
        ref = doc.get("$schema")
        if not ref:
            problems.append(f"{rel}: no $schema key")
            continue
        target = (path.parent / ref).resolve()
        if target.parent != schema_dir.resolve() or target.name not in schemas:
            problems.append(f"{rel}: $schema {ref!r} doesn't point to a file in {SCHEMA_DIR}")
            continue
        validator = Draft202012Validator(schemas[target.name], registry=registry)
        for err in sorted(validator.iter_errors(doc), key=lambda e: list(e.absolute_path)):
            where = ".".join(str(p) for p in err.absolute_path) or "(top level)"
            problems.append(f"{rel}: {where}: {err.message}")
    return problems
