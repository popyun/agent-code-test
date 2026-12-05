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

    def test_agent_entrypoints(self):
        for group in ("java-batch", "cobol-generation", "cobol-offline-tests", "result-differences"):
            project = EXAMPLES / group
            workflow = (project / "AGENT-WORKFLOW.md").read_text(encoding="utf-8")
            agents = {p.name.removesuffix(".agent.md") for p in
                      (project / ".github" / "agents").glob("*.agent.md")}
            self.assertTrue(agents)
            launchers = list((project / ".github" / "prompts").glob("*.prompt.md"))
            self.assertTrue(launchers)
            for path in launchers:
                config = path.read_text(encoding="utf-8").split("---", 2)[1].splitlines()
                agent = next(line.split(": ", 1)[1] for line in config if line.startswith("agent: "))
                self.assertIn(agent, agents)
                self.assertIn(path.name, workflow)
            for path in (project / "prompts").glob("*.md"):
                self.assertIn("prompts/" + path.name, workflow)
                prompt = path.read_text(encoding="utf-8")
                for label in ("输入", "工具与操作", "交付", "通过条件", "失败或资料不足"):
                    self.assertIn(f"**{label}**", prompt, path.name)

    def test_row_review_scope_and_failures(self):
        group = "result-differences"
        root = EXAMPLES / group
        result = run(group, "compare.py", root / "old.csv", root / "new.csv", root / "rules.json")
        self.assertEqual(result.returncode, 0)
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            facts = work / "facts.json"
            facts.write_text(result.stdout, encoding="utf-8")
            review = json.loads((root / "review-example.json").read_text(encoding="utf-8"))
            candidate = work / (review["context_digest"] + ".json")

            def check(*selector):
                return run(group, "check_reviews.py", facts, work, *selector)

            site = ("--row", "sample-1", "site")
            candidate.write_text(json.dumps(review), encoding="utf-8")
            self.assertEqual(check(*site).returncode, 0)
            full = check()
            self.assertEqual(full.returncode, 1)
            self.assertIn("quantity: missing review", full.stdout)
            self.assertEqual(check("--row", "unknown", "site").returncode, 2)

            rows = json.loads(result.stdout)
            rows[1]["class"] = "format-only"
            facts.write_text(json.dumps(rows), encoding="utf-8")
            self.assertEqual(check(*site).returncode, 2)
            facts.write_text(result.stdout, encoding="utf-8")

            for invalid in ({"context_digest": "stale"}, {"observations": {}},
                            {"hypotheses": []}, {"next_owner": "old-system"}):
                with self.subTest(invalid=invalid):
                    candidate.write_text(json.dumps({**review, **invalid}), encoding="utf-8")
                    self.assertEqual(check(*site).returncode, 1)

            rows = json.loads(result.stdout)
            rows[1]["new"] = "changed after comparison"
            facts.write_text(json.dumps(rows), encoding="utf-8")
            self.assertEqual(check(*site).returncode, 2)

    def test_recorded_review_scopes(self):
        group = "result-differences"
        root = EXAMPLES / group
        batch = run(group, "compare.py", root / "old.csv", root / "new.csv", root / "rules.json")
        self.assertEqual(batch.returncode, 0)
        with tempfile.TemporaryDirectory() as tmp:
            facts = Path(tmp) / "facts.json"
            facts.write_text(batch.stdout, encoding="utf-8")
            full = root / "validation" / "full"
            retry = root / "validation" / "site-retry"
            self.assertEqual(run(group, "check_reviews.py", facts, full).returncode, 0)
            selected = run(group, "check_reviews.py", facts, retry, "--row", "sample-1", "site")
            self.assertEqual(selected.returncode, 0)
            incomplete = run(group, "check_reviews.py", facts, retry)
            self.assertEqual(incomplete.returncode, 1)
            self.assertIn("quantity: missing review", incomplete.stdout)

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
            invalid = Path(tmp) / "invalid-rule.json"
            invalid.write_text(json.dumps({**rules, "site": None}), encoding="utf-8")
            self.assertEqual(compare(invalid).returncode, 2)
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
