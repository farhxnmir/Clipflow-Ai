
import sys
import unittest
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from clipflow.generator import generate_draft


class TestGenerator(unittest.TestCase):

    def test_generates_three_hooks(self):
        draft = generate_draft(
            "Good videos need strong ideas. Keep content simple."
        )
        self.assertEqual(len(draft.hooks), 3)

    def test_instagram_caption(self):
        draft = generate_draft(
            "Create better videos.",
            "instagram"
        )
        self.assertIn("#reels", draft.caption)

    def test_linkedin_caption(self):
        draft = generate_draft(
            "Create better videos.",
            "linkedin"
        )
        self.assertIn("#contentstrategy", draft.caption)

    def test_empty_transcript(self):
        with self.assertRaises(ValueError):
            generate_draft("")

    def test_invalid_platform(self):
        with self.assertRaises(ValueError):
            generate_draft("Hello world.", "unknown")


if __name__ == "__main__":
    unittest.main()
