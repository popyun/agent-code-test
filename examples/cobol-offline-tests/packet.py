"""Prepare synthetic test material or check results supplied by an external runner."""
import argparse
import hashlib
import json
import re
import sys
import tempfile
from pathlib import Path

SPEC = Path(__file__).with_name("cases.json")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def plan(spec_bytes):
    cases = json.loads(spec_bytes)
    files = {}
    ids = set()
    for case in cases:
        ident = case["id"]
        if not re.fullmatch(r"C-\d+", ident) or ident in ids:
            raise ValueError(f"Invalid or duplicate case ID: {ident}")
        ids.add(ident)
        if case["status"] == "HELD":
            continue
        if case["status"] != "READY" or not case["rule"]:
            raise ValueError(f"{ident}: missing status or basis")
        record = case["input"].encode("cp932")
        if not re.fullmatch(rb"[A-Z]{2}[0-9]{3}[YN]", record):
            raise ValueError(f"{ident}: invalid six-byte record")
        files[f"{ident}.in"] = record
        files[f"{ident}.expected"] = case["expected"].encode("ascii")
    return cases, files


def prepare(target):
    spec_bytes = SPEC.read_bytes()
    cases, files = plan(spec_bytes)
    if target.exists():
        raise ValueError("Choose a new packet directory")
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        staged = Path(tmp) / "packet"
        staged.mkdir()
        for name, data in files.items():
            (staged / name).write_bytes(data)
            if (staged / name).read_bytes() != data:
                raise OSError(f"Could not verify {name}")
        manifest = {"spec": digest(spec_bytes),
                    "files": {name: digest(data) for name, data in files.items()}}
        (staged / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        staged.rename(target)
    print(f"Prepared {len(files) // 2} cases; {sum(c['status'] == 'HELD' for c in cases)} held")
    return 0


def case_paths(directory, suffixes):
    return (path for path in sorted(directory.iterdir())
            if path.suffix in suffixes and re.fullmatch(r"C-\d+", path.stem))


def checked_packet(packet):
    spec_bytes = SPEC.read_bytes()
    cases, files = plan(spec_bytes)
    manifest = json.loads((packet / "manifest.json").read_text(encoding="utf-8"))
    if not isinstance(manifest, dict) or manifest.get("spec") != digest(spec_bytes):
        raise ValueError("Packet belongs to a different case specification")
    hashes = {name: digest(data) for name, data in files.items()}
    if manifest.get("files") != hashes or any((packet / n).read_bytes() != b for n, b in files.items()):
        raise ValueError("Packet changed after preparation")
    for path in case_paths(packet, {".in", ".expected"}):
        if path.name not in files:
            raise ValueError(f"{path.name}: case file outside this packet's READY cases")
    return cases, files


def verify(packet, results):
    cases, files = checked_packet(packet)
    ready = {case["id"] for case in cases if case["status"] == "READY"}
    for path in case_paths(results, {".rc", ".out", ".stderr"}):
        if path.stem not in ready:
            raise ValueError(f"{path.name}: receipt outside this packet's READY cases")
    failed = False
    for case in cases:
        ident = case["id"]
        if case["status"] == "HELD":
            print(ident, "NOT_RUN")
            continue
        rc = int((results / f"{ident}.rc").read_text(encoding="ascii").strip())
        output = (results / f"{ident}.out").read_bytes()
        ok = rc == 0 and output == files[f"{ident}.expected"]
        failed |= not ok
        print(ident, "OK" if ok else "DIFFERENCE")
    return int(failed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    modes.add_parser("prepare").add_argument("packet", type=Path)
    modes.add_parser("check", help="verify a saved packet before handoff").add_argument("packet", type=Path)
    result = modes.add_parser("verify")
    result.add_argument("packet", type=Path)
    result.add_argument("results", type=Path)
    args = parser.parse_args()
    try:
        if args.mode == "prepare":
            return prepare(args.packet)
        if args.mode == "check":
            cases, files = checked_packet(args.packet)
            print(f"Checked {len(files)} data files; {sum(c['status'] == 'HELD' for c in cases)} held")
            return 0
        return verify(args.packet, args.results)
    except (OSError, ValueError, KeyError) as error:
        print(error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
