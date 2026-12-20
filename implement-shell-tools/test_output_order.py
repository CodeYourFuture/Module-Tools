import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent


class ShellToolTests(unittest.TestCase):
    def run_tool(self, tool, directory, args, input_bytes):
        return subprocess.run(
            [sys.executable, str(ROOT / tool / f"{tool}.py"), *args],
            cwd=directory,
            input=input_bytes,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
        )

    def test_cat_keeps_errors_and_stdin_in_operand_order(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "first").write_bytes(b"first\n")
            (root / "left").write_bytes(b"hello")
            (root / "right").write_bytes(b"world\n")
            result = self.run_tool(
                "cat", directory,
                ["-b", "first", "missing-before", "-", "missing-after", "left", "right"],
                b"\ninput\n",
            )
        self.assertEqual(result.returncode, 1)
        lines = result.stdout.splitlines()
        self.assertEqual(len(lines), 6)
        self.assertEqual(lines[0], b"     1\tfirst")
        self.assertTrue(lines[1].startswith(b"cat: missing-before:"))
        self.assertEqual(lines[2:4], [b"", b"     2\tinput"])
        self.assertTrue(lines[4].startswith(b"cat: missing-after:"))
        self.assertEqual(lines[5], b"     3\thelloworld")

    def test_wc_keeps_counts_and_errors_in_operand_order(self):
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / "first").write_bytes(b"first\n")
            result = self.run_tool(
                "wc", directory, ["first", "missing-before", "-", "missing-after"],
                b"hello\nworld\n",
            )
        self.assertEqual(result.returncode, 1)
        lines = result.stdout.splitlines()
        self.assertEqual(len(lines), 5)
        self.assertEqual(lines[0].split(), [b"1", b"1", b"6", b"first"])
        self.assertTrue(lines[1].startswith(b"wc: missing-before:"))
        self.assertEqual(lines[2].split(), [b"2", b"2", b"12", b"-"])
        self.assertTrue(lines[3].startswith(b"wc: missing-after:"))
        self.assertEqual(lines[4].split(), [b"3", b"3", b"18", b"total"])


if __name__ == "__main__":
    unittest.main()
