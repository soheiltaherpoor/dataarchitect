"""Reconcile approved synthetic projections before and after a data change by stable ID. Keep production records outside the tool."""
import argparse
import json
import math
from pathlib import Path

EXAMPLE = json.loads(r'''{"before":[{"id":"A","value":30},{"id":"B","value":10}],"after":[{"id":"A","value":30},{"id":"B","value":11}]}''')
EXPECTED = json.loads(r'''{"missing":[],"added":[],"changed":["B"]}''')


def require(ok):
    if not ok:
        raise ValueError("Invalid or inconsistent input")


def label(value):
    require(type(value) is str and value.strip() and value.isprintable())
    return value


def ids(items):
    require(type(items) is list and all(label(x) for x in items))
    require(len(items) == len(set(items)))
    return items


def number(x):
    require(type(x) in (int, float) and math.isfinite(x) and x >= 0)
    return x


def records(d, key, empty=False):
    rows = d[key]
    require(type(rows) is list and len(rows) <= 2000 and (rows or empty))
    ids([x["id"] for x in rows])
    return rows


def evaluate(d):
    def projection(key):
        return {x["id"]:json.dumps(x["value"],sort_keys=True,allow_nan=False) for x in records(d,key,empty=True)}
    a,b = projection("before"),projection("after")
    return {"missing":sorted(a.keys()-b.keys()),"added":sorted(b.keys()-a.keys()),
            "changed":sorted(k for k in a.keys() & b.keys() if a[k]!=b[k])}


def decode(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs))
    return obj


def invalid(_):
    raise ValueError("Use finite numbers")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--example", action="store_true")
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.example:
            output = EXAMPLE
        elif args.self_test:
            require(evaluate(EXAMPLE) == EXPECTED)
            for bad in ({}, None, []):
                try:
                    evaluate(bad)
                except (TypeError, KeyError, ValueError):
                    continue
                raise ValueError("Unexpected acceptance")
            output = {"self_test":"pass"}
        else:
            path = args.input
            require(path.is_file() and not path.is_symlink())
            with path.open("rb") as f:
                raw = f.read(2_000_001)
            require(len(raw) <= 2_000_000)
            data = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=decode, parse_constant=invalid)
            require(type(data) is dict)
            output = evaluate(data)
        print(json.dumps(output, ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, KeyError, TypeError, AttributeError, OSError, OverflowError, RecursionError):
        parser.error("Invalid input. Compare your local JSON with --example and check IDs and units.")


if __name__ == "__main__":
    main()
