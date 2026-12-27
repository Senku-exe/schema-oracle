from __future__ import annotations

import argparse
import json
from pathlib import Path
from .core import diff_schemas, generate_boundary_payload, infer_schema

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="schema-oracle", description="JSON Schema inferrer & breaking-change checker.")
    sub = p.add_subparsers(dest="cmd", required=True)
    inf = sub.add_parser("infer"); inf.add_argument("path")
    df = sub.add_parser("diff"); df.add_argument("old"); df.add_argument("new")
    fz = sub.add_parser("boundary"); fz.add_argument("schema")
    args = p.parse_args(argv)
    if args.cmd == "infer":
        print(json.dumps(infer_schema(json.loads(Path(args.path).read_text(encoding="utf-8"))), indent=2))
        return 0
    if args.cmd == "boundary":
        print(json.dumps(generate_boundary_payload(json.loads(Path(args.schema).read_text(encoding="utf-8"))), indent=2))
        return 0
    res = diff_schemas(json.loads(Path(args.old).read_text(encoding="utf-8")), json.loads(Path(args.new).read_text(encoding="utf-8")))
    print(json.dumps(res, indent=2))
    return 1 if res["breaking"] else 0
