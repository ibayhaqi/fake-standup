import os
import subprocess
import sys
import tempfile
import unittest

# Candidate K, final 2026-12-14: 155 chars, 156 with newline (gate 160).
EXPECTED = (
    "Yesterday I led full-day remediation of checkout's missing "
    "semicolon, freed the revenue it held hostage, and put it on "
    "call; no blockers, release is green."
)


def run_entry(tmpdir, extra_env=None):
    out = os.path.join(tmpdir, "entry.txt")
    env = dict(os.environ)
    if extra_env:
        env.update(extra_env)
    result = subprocess.run(
        [sys.executable, os.path.join(os.path.dirname(__file__), "..", "main.py"), out],
        capture_output=True,
        text=True,
        env=env,
    )
    assert result.returncode == 0, result.stderr
    with open(out, encoding="utf-8") as f:
        return f.read()


class TestEntry(unittest.TestCase):
    def test_gate_and_exact_text(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            content = run_entry(tmpdir)
        # The gate counts every character, trailing newline included.
        self.assertTrue(1 <= len(content) <= 160, f"file length {len(content)} out of gate")
        self.assertTrue(content.strip(), "entry must be non-whitespace")
        self.assertEqual(content, EXPECTED + "\n")

    def test_character_count(self):
        self.assertEqual(len(EXPECTED), 155)
        self.assertLessEqual(len(EXPECTED) + 1, 160)

    def test_single_sentence(self):
        # One sentence: a single terminal period, no hashtags/emojis.
        self.assertEqual(EXPECTED.count("."), 1)
        self.assertTrue(EXPECTED.endswith("."))
        self.assertNotIn("#", EXPECTED)
        self.assertTrue(all(ord(c) < 128 for c in EXPECTED))

    def test_brief_beats(self):
        lowered = EXPECTED.lower()
        # Standup frame, whole day, the semicolon, concrete stake.
        for marker in ("yesterday", "full-day", "semicolon",
                       "checkout", "revenue", "hostage", "on call",
                       "no blockers"):
            self.assertIn(marker, lowered)
        # The restored semicolon itself does the joining.
        self.assertIn(";", EXPECTED)

    def test_output_path_env(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            out = os.path.join(tmpdir, "nested", "entry.txt")
            result = subprocess.run(
                [sys.executable, os.path.join(os.path.dirname(__file__), "..", "main.py")],
                capture_output=True,
                text=True,
                env=dict(os.environ, ENTRY_OUTPUT=out),
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            with open(out, encoding="utf-8") as f:
                self.assertEqual(f.read(), EXPECTED + "\n")

    def test_utf8_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            content = run_entry(tmpdir)
        self.assertEqual(content.encode("utf-8").decode("utf-8"), content)


if __name__ == "__main__":
    unittest.main()
