"""Small fixed-format transport and COPY checker for the synthetic fixture."""
import argparse
import re
import sys
from pathlib import Path

COPY = re.compile(r"^COPY\s+([A-Z0-9_-]+)\s*(.*?)\.\s*$", re.I)


def check(program, library):
    findings = []
    limits = []
    checked = set()

    def visit(path, active):
        if path in active:
            findings.append(f"{path.name}: cyclic COPY")
            return
        if path in checked:
            return
        checked.add(path)
        for number, line in enumerate(path.read_bytes().splitlines(), 1):
            label = f"{path.name}:{number}"
            if len(line) < 7 or len(line) > 72 or b"\t" in line:
                findings.append(f"{label}: fixed-format byte columns")
                continue
            line.decode("cp932")  # Validate the entire physical record, including comments.
            if line[6:7] in (b"*", b"/"):
                continue
            if line[6:7] != b" ":
                limits.append(f"{label}: indicator outside demo scope")
                continue
            statement = line[7:].decode("cp932").strip()
            if not re.match(r"^COPY\b", statement, re.I):
                continue
            match = COPY.fullmatch(statement)
            if not match:
                limits.append(f"{label}: unhandled COPY syntax")
                continue
            name, modifiers = match.groups()
            member = library / (name.upper() + ".cpy")
            if not member.is_file():
                findings.append(f"{label}: missing {member.name}")
                continue
            visit(member.resolve(), active | {path})
            if modifiers:
                limits.append(f"{label}: review COPY modifiers")
    visit(program.resolve(), set())
    for message in findings + limits:
        print(message)
    print(f"Files checked: {len(checked)}; findings: {len(findings)}; scope limits: {len(limits)}")
    return 1 if findings else 2 if limits else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("program", type=Path)
    parser.add_argument("copy_library", type=Path)
    args = parser.parse_args()
    try:
        return check(args.program, args.copy_library)
    except (OSError, UnicodeError) as error:
        print(error, file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
