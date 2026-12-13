import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class LegacyTest(unittest.TestCase):
    def test_mixed_layout(self):
        script = Path(__file__).resolve().parents[1] / "scripts/detect-legacy.py"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in (".prompts/DRAFT", ".prompts/DRAFTS", "docs/logs"):
                (root / name).mkdir(parents=True)
            draft = root / ".prompts/DRAFT/item.md"
            draft.write_bytes(b"draft")
            (root / "README.md").write_bytes(b".prompts/DRAFTS/new\n.prompts/DRAFT/old")
            (root / "handoff.md").write_bytes(b"bd show project-123")
            output = subprocess.check_output([sys.executable, str(script), "--target", tmp], text=True)
            self.assertCountEqual(output.splitlines(), ["docs/logs", ".prompts/DRAFT", "README.md:2"])
            self.assertEqual(draft.read_bytes(), b"draft")
