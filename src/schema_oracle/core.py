from __future__ import annotations

from typing import Any, List

def _jtype(val: Any) -> str:
    if val is None:
        return "null"
    if isinstance(val, bool):
        return "boolean"
    if isinstance(val, int):
        return "integer"
    if isinstance(val, float):
        return "number"
    if isinstance(val, str):
        return "string"
    if isinstance(val, list):
        return "array"
    return "object"

def infer_schema(sample: Any) -> dict:
    t = _jtype(sample)
    if t == "object":
        return {
            "type": "object",
            "properties": {k: infer_schema(v) for k, v in sorted(sample.items())},
            "required": sorted(sample.keys()),
        }
    if t == "array":
        if not sample:
            return {"type": "array"}
        return {"type": "array", "items": infer_schema(sample[0])}
    return {"type": t}

def diff_schemas(old: dict, new: dict, path: str = "$") -> dict:
    breaking: List[str] = []
    non_breaking: List[str] = []

    if old.get("type") != new.get("type"):
        breaking.append(f"{path}: type changed {old.get('type')} -> {new.get('type')}")
        return {"breaking": breaking, "non_breaking": non_breaking}

    if old.get("type") == "object":
        op, np_ = old.get("properties", {}), new.get("properties", {})
        oreq, nreq = set(old.get("required", [])), set(new.get("required", []))
        for k in sorted(op):
            if k not in np_:
                breaking.append(f"{path}.{k}: property removed")
            else:
                sub = diff_schemas(op[k], np_[k], f"{path}.{k}")
                breaking.extend(sub["breaking"])
                non_breaking.extend(sub["non_breaking"])
        for k in sorted(np_):
            if k not in op:
                if k in nreq:
                    breaking.append(f"{path}.{k}: new required property added")
                else:
                    non_breaking.append(f"{path}.{k}: optional property added")
        for k in sorted(nreq - oreq):
            if k in op:
                breaking.append(f"{path}.{k}: existing optional property became required")
        for k in sorted(oreq - nreq):
            if k in np_:
                non_breaking.append(f"{path}.{k}: required property became optional")
    return {"breaking": breaking, "non_breaking": non_breaking}

def generate_boundary_payload(schema: dict) -> Any:
    t = schema.get("type")
    if t == "object":
        return {k: generate_boundary_payload(v) for k, v in schema.get("properties", {}).items()}
    if t == "array":
        return []
    if t == "string":
        return ""
    if t == "integer":
        return 0
    if t == "number":
        return 0.0
    if t == "boolean":
        return False
    return None
