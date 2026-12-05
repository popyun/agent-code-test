"""Exercise public CLI examples with synthetic inputs in temporary workspaces."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

EXAMPLES = Path(__file__).resolve().parent


def run(group, script, *args):
    return subprocess.run([sys.executable, str(EXAMPLES / group / script), *map(str, args)],
                          capture_output=True, text=True)


class ExampleTests(unittest.TestCase):
    def test_static_results(self):
        group = "cobol-generation"
        source = EXAMPLES / group / "DEMO.cbl"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            member = root / "ITEMREC.cpy"
            self.assertEqual(run(group, "check_source.py", source, root).returncode, 1)
            member.write_bytes((EXAMPLES / group / member.name).read_bytes())
            self.assertEqual(run(group, "check_source.py", source, root).returncode, 0)
            limited = root / "limited.cbl"
            limited.write_bytes(b"           COPY ITEMREC REPLACING A BY B.\n")
            self.assertEqual(run(group, "check_source.py", limited, root).returncode, 2)
            self.assertEqual(run(group, "check_source.py", root / "missing.cbl", root).returncode, 3)

    def test_offline_receipts(self):
        group = "cobol-offline-tests"
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            packet = work / "packet"
            self.assertEqual(run(group, "packet.py", "prepare", packet).returncode, 0)
            self.assertEqual((packet / "C-01.in").read_bytes(), b"AA001Y")
            self.assertFalse((packet / "C-04.in").exists())
            # Synthetic runner receipts exercise verification independently of a COBOL runtime.
            for ident, output in [("C-01", b"AA\n"), ("C-02", b""), ("C-03", b"")]:
                (work / (ident + ".out")).write_bytes(output)
                (work / (ident + ".rc")).write_text("0", encoding="ascii")
            result = run(group, "packet.py", "verify", packet, work)
            self.assertEqual(result.returncode, 0)
            self.assertIn("C-04 NOT_RUN", result.stdout)
            (work / "C-01.out").write_bytes(b"BB\n")
            self.assertEqual(run(group, "packet.py", "verify", packet, work).returncode, 1)
            (work / "C-01.out").unlink()
            self.assertEqual(run(group, "packet.py", "verify", packet, work).returncode, 2)
            (packet / "C-02.expected").write_bytes(b"unexpected")
            self.assertEqual(run(group, "packet.py", "verify", packet, work).returncode, 2)

    def test_comparison_rules(self):
        group = "result-differences"
        root = EXAMPLES / group
        with tempfile.TemporaryDirectory() as tmp:
            new = Path(tmp) / "new.csv"
            new.write_bytes((root / "new.csv").read_bytes())
            def compare(rules):
                return run(group, "compare.py", root / "old.csv", new, rules)
            result = compare(root / "rules.json")
            self.assertEqual(result.returncode, 0)
            rows = json.loads(result.stdout)
            self.assertEqual([x["class"] for x in rows], ["format-only", "value-difference"])
            rules = json.loads((root / "rules.json").read_text(encoding="utf-8"))
            rules["site"]["source"] = "updated rule"
            updated = Path(tmp) / "rules.json"
            updated.write_text(json.dumps(rules), encoding="utf-8")
            self.assertNotEqual(rows[1]["context_digest"], json.loads(compare(updated).stdout)[1]["context_digest"])
            new.write_text("id,quantity,site\n", encoding="utf-8")
            self.assertEqual(json.loads(compare(updated).stdout)[0]["class"], "row-presence")
            new.write_text("id,quantity,site\nA,1,1\nA,2,2\n", encoding="utf-8")
            self.assertEqual(compare(updated).returncode, 2)


if __name__ == "__main__":
    unittest.main()
