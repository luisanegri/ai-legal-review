"""Unit tests for skill/scripts/repeated_sentences.py (made-up letters, free to run).

Run: python3 -m unittest discover -s skills/support-letters/tests/unit -v
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "skill" / "scripts"))
import repeated_sentences as rs  # noqa: E402


def flagged(a, b):
    return rs.compare(a, b) is not None


class Compare(unittest.TestCase):
    def test_same_opening_with_roles_swapped(self):
        self.assertTrue(flagged(
            "I am Rafael's mother and Emily's mother-in-law, and I am writing to support their marriage.",
            "I am Emily's mother and Rafael's mother-in-law, and I am writing this letter to support their marriage."))

    def test_same_sentimental_sentence(self):
        self.assertTrue(flagged(
            "I witnessed the love and support they have for each other.",
            "I attended their wedding in June 2025 and witnessed the love and support they have for each other."))

    def test_small_changes_still_flagged_by_ratio(self):
        self.assertTrue(flagged(
            "They always help each other with everything at home.",
            "They always help one another with everything at home."))

    def test_different_sentences_about_same_couple(self):
        self.assertFalse(flagged(
            "Ana and Lucas spent Christmas 2025 with us in Orlando.",
            "Ana and Lucas adopted a dog named Bolt in March 2026."))

    def test_curly_apostrophe_matches_straight(self):
        self.assertEqual(rs.words("Emily’s mother"), rs.words("Emily's mother"))


class Sentences(unittest.TestCase):
    def test_placeholders_are_dropped(self):
        self.assertEqual(rs.split_sentences("I last saw them on [ADD_DATE]."), ["I last saw them on  ."])

    def test_address_lines_are_separate(self):
        self.assertEqual(rs.split_sentences("12 Oak St\nMiami, FL\n\nWe met in 2024. He is kind."),
                         ["12 Oak St", "Miami, FL", "We met in 2024.", "He is kind."])

    def test_boilerplate_and_short_lines_skipped(self):
        others = {"other.txt": "I declare under penalty of perjury under the laws of the United States "
                               "of America that the foregoing is true and correct.\nDear USCIS Officer,"}
        letter = ("I declare under penalty of perjury under the laws of the United States of America "
                  "that the foregoing is true and correct.\nDear USCIS Officer,")
        self.assertEqual(rs.find_pairs(letter, others), [])


class FindPairs(unittest.TestCase):
    def test_reports_each_pair_with_letter_name(self):
        letter = "We spent a weekend together. I witnessed the love and support they have for each other."
        others = {"letter-b.txt": "Hello there friend of mine. I witnessed the love and support they share."}
        pairs = rs.find_pairs(letter, others)
        self.assertEqual(len(pairs), 1)
        sentence, name, other, reason = pairs[0]
        self.assertEqual(name, "letter-b.txt")
        self.assertIn("witnessed the love and support they", reason)


if __name__ == "__main__":
    unittest.main()
