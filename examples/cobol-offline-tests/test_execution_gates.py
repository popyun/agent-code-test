"""Regression checks for the boundary between a prepared packet and the runner."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from packet import checked_packet, prepare, verify


class ExecutionGates(unittest.TestCase):
    def test_unlisted_held_input_invalidates_the_packet(self):
        with tempfile.TemporaryDirectory() as tmp:
            packet = Path(tmp) / "packet"
            prepare(packet)
            (packet / "C-04.in").write_bytes(b"AA001 ")
            with self.assertRaisesRegex(ValueError, "C-04.in: case file outside"):
                checked_packet(packet)

    def test_changed_packet_is_rejected_before_start(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            packet = work / "packet"
            prepare(packet)
            (packet / "C-01.in").write_bytes(b"AA999X")
            results = work / "results"
            # The interpreter is a stand-in process. No executable should be reached.
            run = subprocess.run(
                [sys.executable, str(Path(__file__).with_name("run_demo.py")),
                 sys.executable, str(packet), str(results)], capture_output=True, text=True
            )
            self.assertEqual(run.returncode, 2)
            self.assertIn("Packet changed", run.stderr)
            self.assertFalse(results.exists())

    def test_held_receipt_cannot_be_reported_as_not_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            packet = work / "packet"
            prepare(packet)
            results = work / "receipts"
            results.mkdir()
            for ident, output in [("C-01", b"AA\n"), ("C-02", b""), ("C-03", b"")]:
                (results / (ident + ".out")).write_bytes(output)
                (results / (ident + ".rc")).write_text("0", encoding="ascii")
            self.assertEqual(verify(packet, results), 0)
            (results / "C-04.rc").write_text("0", encoding="ascii")
            with self.assertRaisesRegex(ValueError, "C-04.rc: receipt outside"):
                verify(packet, results)


if __name__ == "__main__":
    unittest.main()
