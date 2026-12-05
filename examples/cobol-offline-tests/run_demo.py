"""Run the synthetic stdin/stdout COBOL demo using an already-prepared packet."""
import argparse
import subprocess
import sys
from pathlib import Path
from packet import checked_packet, verify


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("executable", type=Path)
    parser.add_argument("packet", type=Path)
    parser.add_argument("results", type=Path)
    args = parser.parse_args()
    cases, files = checked_packet(args.packet)
    executable = args.executable.resolve(strict=True)
    args.results.mkdir(exist_ok=False)
    for case in cases:
        if case["status"] != "READY":
            continue
        ident = case["id"]
        record = files[f"{ident}.in"]
        # ACCEPT reads a terminal line. The newline belongs to the driver, not the six-byte record.
        result = subprocess.run([str(executable)], input=record + b"\n", capture_output=True,
                                cwd=args.results, timeout=10)
        (args.results / f"{ident}.rc").write_text(str(result.returncode), encoding="ascii")
        (args.results / f"{ident}.out").write_bytes(result.stdout)
        (args.results / f"{ident}.stderr").write_bytes(result.stderr)
    return verify(args.packet, args.results)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, subprocess.TimeoutExpired) as error:
        print(error, file=sys.stderr)
        sys.exit(2)
