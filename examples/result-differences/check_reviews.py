"""Check row-review structure against facts produced by compare.py."""
import argparse
import json
import sys
from pathlib import Path

from compare import classify, context_digest, valid_field_rule

ASPECTS = {
    "output_scope", "row_selection", "transformation", "null_blank",
    "representation", "code_mapping", "exceptions", "split_changes",
}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def has_text(record, *keys):
    return isinstance(record, dict) and all(
        isinstance(record.get(key), str) and record[key].strip() for key in keys
    )


def checked_class(fact):
    old, new, rule = fact["old"], fact["new"], fact["rule"]
    if valid_field_rule(rule) and isinstance(old, str) and isinstance(new, str):
        return classify(old, new, rule["kind"])
    if (fact["field"] == "@row" and isinstance(rule, dict) and rule.get("kind") == "presence"
            and has_text(rule, "source") and (old is None) != (new is None)):
        present = new if old is None else old
        if isinstance(present, dict) and present.get("id") == fact["id"]:
            return "row-presence"
    raise ValueError(f"{fact['id']} / {fact['field']}: invalid comparison values or rule")


def select_facts(path, requested):
    facts = read_json(path)
    if not isinstance(facts, list):
        raise ValueError("expected the array produced by compare.py")
    by_key = {}
    digests = set()
    for fact in facts:
        if not has_text(fact, "id", "field", "context_digest"):
            raise ValueError("fact is missing a text key or digest")
        key = (fact["id"], fact["field"])
        digest = fact["context_digest"]
        if not all(name in fact for name in ("old", "new", "rule")):
            raise ValueError(f"{key}: missing comparison context")
        context = {name: fact[name] for name in ("id", "field", "old", "new", "rule")}
        if digest != context_digest(context) or key in by_key or digest in digests:
            raise ValueError(f"{key}: invalid digest or duplicate fact")
        if fact.get("class") != checked_class(fact):
            raise ValueError(f"{key}: classification disagrees with the comparison rule")
        by_key[key] = fact
        digests.add(digest)
    if requested:
        key = tuple(requested)
        if key not in by_key:
            raise ValueError(f"{key}: row not present in facts")
        return [by_key[key]]
    return facts


VERDICTS = {"match", "mismatch", "unclear-rule", "missing-evidence", "irrelevant"}


def triage(observations):
    """Route the example for investigation; formal waivers need a project policy."""
    def side_result(side):
        values = {item[side] for item in observations.values()}
        for verdict in ("mismatch", "unclear-rule", "missing-evidence"):
            if verdict in values:
                return verdict
        return "match" if "match" in values else "missing-evidence"

    old = side_result("old_verdict")
    new = side_result("new_verdict")
    if "unclear-rule" in (old, new):
        return "rule-owner"
    if "missing-evidence" in (old, new):
        return "evidence-owner"
    if old == new:
        return "both-systems" if old == "mismatch" else "rule-owner"
    return "old-system" if old == "mismatch" else "new-system"


def check_candidate(fact, review):
    if not isinstance(review, dict) or any(
        review.get(key) != fact[key] for key in ("id", "field", "context_digest")
    ):
        return "row or context does not match"
    observations = review.get("observations")
    if not isinstance(observations, dict) or set(observations) != ASPECTS:
        return "expected all eight design aspects"
    for aspect, item in observations.items():
        if not has_text(item, "old", "new", "basis"):
            return f"{aspect}: supply both sides and a basis"
        if not has_text(item, "design", "new_design", "old_verdict", "new_verdict"):
            return f"{aspect}: missing design basis or side verdict"
        if item["old_verdict"] not in VERDICTS or item["new_verdict"] not in VERDICTS:
            return f"{aspect}: unknown side verdict"
    if observations["split_changes"]["old_verdict"] != "irrelevant":
        return "split_changes compares the new design with its baseline"
    if review.get("next_owner") != triage(observations):
        return "follow-up owner does not agree with the two sides' verdicts"
    causes = review.get("hypotheses")
    if not isinstance(causes, list) or not 1 <= len(causes) <= 3:
        return "supply one to three hypotheses"
    for cause in causes:
        if not has_text(cause, "cause", "evidence", "uncertainty", "next_check"):
            return "hypothesis needs evidence, uncertainty and a next check"
    if not has_text(review, "summary"):
        return "missing reader summary"
    if len(review["summary"]) > 150:
        return "reader summary exceeds the 150-character example limit"
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("facts", type=Path)
    parser.add_argument("reviews", type=Path)
    parser.add_argument("--row", nargs=2, metavar=("ID", "FIELD"))
    args = parser.parse_args()
    try:
        facts = select_facts(args.facts, args.row)
        failed = False
        for fact in facts:
            path = args.reviews / (fact["context_digest"] + ".json")
            try:
                problem = check_candidate(fact, read_json(path))
            except FileNotFoundError:
                problem = "missing review"
            except ValueError as error:
                problem = f"unreadable candidate: {error}"
            print(f"{fact['id']} / {fact['field']}: {problem or 'structure OK'}")
            failed |= problem is not None
        print(f"Checked {len(facts)} selected row(s)")
        return int(failed)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
