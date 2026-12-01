"""The outline of the book: parts, and printed chapter numbers. Run from any directory with Python 3."""
from pathlib import Path
import re
import unittest

import build


class Outline(unittest.TestCase):
    def test_concept_chapter_n_prints_as_n(self):
        numbers = build.printed_numbers()
        concepts = [c for c in build.chapters() if re.match(r"cs/\d\d-", c)]
        self.assertEqual(len(concepts), 10)
        for c in concepts:
            self.assertEqual(numbers[c], int(c.split("/")[1][:2]), c)

    def test_maps_and_introduction_have_no_number(self):
        numbers = build.printed_numbers()
        for c in ("intro.md", "goals.md", "cs/README.md", "languages/README.md", "patterns.md", "index.md"):
            self.assertIsNone(numbers[c], c)

    def test_numbers_have_no_gap_and_follow_the_decision(self):
        numbers = build.printed_numbers()
        printed = [n for n in numbers.values() if n is not None]
        self.assertEqual(printed, list(range(1, len(printed) + 1)))
        self.assertEqual(printed[-1], 29)
        self.assertEqual(numbers["languages/apl.md"], 11)
        self.assertEqual(numbers["languages/tcl.md"], 25)
        self.assertEqual(numbers["problems-overcome.md"], 26)
        self.assertEqual(numbers["blocking-problems.md"], 27)
        self.assertEqual(numbers["exercises.md"], 28)
        self.assertEqual(numbers["answers-key.md"], 29)

    def test_parts_are_in_order(self):
        rows = build.outline()
        parts = []
        for part, _, _, _ in rows:
            if part and (not parts or parts[-1] != part):
                parts.append(part)
        self.assertEqual(parts, ["Part I: Concepts", "Part II: Languages", "Part III: Patterns and problems", "Part IV: Practice"])
        self.assertTrue(all(len(p) == 4 for p in rows))

    def test_each_part_opens_with_its_map_or_chapter(self):
        order = build.chapters()
        openers = [order.index(o) for _, _, o in build.PARTS]
        self.assertEqual(openers, sorted(openers))

    def test_html_contents_match(self):
        html = Path(build.OUT, "weird-way.html")
        if not html.exists():
            self.skipTest("run build.py --check first")
        text = html.read_text(encoding="utf-8")
        for n in range(1, 30):
            self.assertIn(f'<h1 data-number="{n}" ', text)
        self.assertNotIn('<h1 data-number="30"', text)
        for part in build.part_titles().values():
            self.assertIn(f">{part}</h1>", text)


if __name__ == "__main__":
    unittest.main()
