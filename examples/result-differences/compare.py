"""Build an evidence record for each differing field in two small CSV exports."""
import argparse
import csv
import hashlib
import json
import re
from decimal import Decimal
from pathlib import Path


def load_rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        header = reader.fieldnames or []
        if "id" not in header or len(header) != len(set(header)):
            raise ValueError(f"{path.name}: require unique field names and an id column")
        rows = {}
        for row in reader:
            if None in row or any(v is None for v in row.values()):
                raise ValueError(f"{path.name}:{reader.line_num}: incomplete or extra fields")
            ident = row["id"]
            if not ident.strip() or ident in rows:
                raise ValueError(f"{path.name}:{reader.line_num}: blank or duplicate id")
            rows[ident] = row
    return rows, set(header)


def classify(old, new, kind):
    if old is None or new is None:
        return "row-presence"
    if kind == "number":
        if not all(re.fullmatch(r"[+-]?\d+(?:\.\d+)?", v) for v in (old, new)):
            return "review-number-format"
        if Decimal(old) == Decimal(new):
            return "format-only"
    return "value-difference"


def context_digest(context):
    encoded = json.dumps(context, ensure_ascii=False, sort_keys=True).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def valid_field_rule(rule):
    return (isinstance(rule, dict) and rule.get("kind") in ("number", "identifier")
            and isinstance(rule.get("source"), str) and bool(rule["source"].strip()))


def evidence(ident, field, old, new, rule):
    context = {"id": ident, "field": field, "old": old, "new": new, "rule": rule}
    return {**context, "context_digest": context_digest(context),
            "class": classify(old, new, rule["kind"]),
            "investigation": {"hypothesis": None, "counterevidence": None, "next_check": None}}


def compare(old_path, new_path, policy):
    old, old_names = load_rows(old_path)
    new, new_names = load_rows(new_path)
    if not isinstance(policy, dict) or old_names != new_names or old_names - {"id"} != set(policy):
        raise ValueError("CSV schemas and field rules must agree before comparing")
    if not all(valid_field_rule(rule) for rule in policy.values()):
        raise ValueError("Every field requires a supported kind and a design reference")
    for ident in sorted(old.keys() | new.keys()):
        if ident not in old or ident not in new:
            yield evidence(ident, "@row", old.get(ident), new.get(ident),
                           {"kind": "presence", "source": "id membership"})
            continue
        for field, rule in policy.items():
            a, b = old[ident][field], new[ident][field]
            if a != b:
                yield evidence(ident, field, a, b, rule)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for argument in ("old", "new", "rules"):
        parser.add_argument(argument, type=Path)
    args = parser.parse_args()
    try:
        rules = json.loads(args.rules.read_text(encoding="utf-8"))
        print(json.dumps(list(compare(args.old, args.new, rules)), indent=2, ensure_ascii=False))
    except (OSError, ValueError, KeyError) as error:
        parser.exit(2, str(error) + "\n")
