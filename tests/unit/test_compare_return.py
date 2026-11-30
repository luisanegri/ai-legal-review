"""Unit tests for skill/scripts/compare_return.py (made-up letters, free to run).

Run: python3 -m unittest discover -s skills/support-letters/tests/unit -v
The .docx files come from fixtures/make_letters.py.
"""
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "skill" / "scripts"))
sys.path.insert(0, str(HERE / "fixtures"))
import compare_return as cr  # noqa: E402
import make_letters as ml  # noqa: E402

FIX = HERE / "fixtures"


def run(returned):
    return cr.compare_files(FIX / "sent.docx", FIX / returned)


def statuses(result):
    return [(f["status"], f["value"]) for f in result["fields"]]


class Segments(unittest.TestCase):
    def test_finds_the_two_fields(self):
        fields = [t for kind, t in cr.segments(FIX / "sent.docx") if kind == "field"]
        self.assertEqual(fields, [ml.P2_PH, ml.P3_PH])

    def test_red_runs_in_a_row_are_one_field(self):
        pieces = cr.segments(FIX / "returned_ok_red.docx")
        self.assertIn(("field", ml.MONTH), pieces)


class Compare(unittest.TestCase):
    def test_same_file_has_no_changes(self):
        result = run("sent.docx")
        self.assertEqual(result["changes_outside_fields"], [])
        self.assertEqual([s for s, _ in statuses(result)], ["left as sent"] * 2)

    def test_filled_in_red_with_runs_split(self):
        result = run("returned_ok_red.docx")
        self.assertEqual(result["changes_outside_fields"], [])
        self.assertEqual(statuses(result), [("filled", ml.MONTH), ("filled", ml.MOMENT)])

    def test_filled_in_black(self):
        result = run("returned_ok_black.docx")
        self.assertEqual(result["changes_outside_fields"], [])
        self.assertEqual(statuses(result), [("filled", ml.MONTH), ("filled", ml.MOMENT)])

    def test_comma_changed_outside_fields(self):
        result = run("returned_comma.docx")
        changes = result["changes_outside_fields"]
        self.assertEqual(len(changes), 1)
        self.assertEqual((changes[0]["sent"], changes[0]["returned"]), (",", ";"))
        self.assertEqual(statuses(result), [("filled", ml.MONTH), ("filled", ml.MOMENT)])

    def test_one_field_left_as_sent(self):
        result = run("returned_one_blank.docx")
        self.assertEqual(result["changes_outside_fields"], [])
        self.assertEqual(statuses(result), [("filled", ml.MONTH), ("left as sent", ml.P3_PH)])

    def test_one_field_erased(self):
        result = run("returned_one_deleted.docx")
        self.assertEqual(result["changes_outside_fields"], [])
        self.assertEqual(statuses(result), [("filled", ml.MONTH), ("erased", "")])


class Text(unittest.TestCase):
    """Cases built from plain strings, no .docx needed."""
    SENT = [("fixed", "We met in "), ("field", "[ADD_YEAR]"), ("fixed", ". They are kind.")]

    def test_extra_words_next_to_a_field_are_part_of_the_answer(self):
        result = cr.compare(self.SENT, "We met in about 2018, I think. They are kind.")
        self.assertEqual(result["changes_outside_fields"], [])
        self.assertEqual(statuses(result), [("filled", "about 2018, I think")])

    def test_word_changed_far_from_field(self):
        result = cr.compare(self.SENT, "We met in 2018. They are lovely.")
        self.assertEqual(len(result["changes_outside_fields"]), 1)
        self.assertEqual(statuses(result), [("filled", "2018")])

    def test_changes_are_shown_as_whole_words(self):
        sent = [("fixed", "They moved in March 2025. "), ("field", "[ADD_X]")]
        result = cr.compare(sent, "They moved in May 2025. Yes.")
        changes = result["changes_outside_fields"]
        self.assertEqual([(c["sent"], c["returned"]) for c in changes], [("March", "May")])

    def test_character_right_before_field_changed(self):
        result = cr.compare(self.SENT, "We met in:2018. They are kind.")
        changes = result["changes_outside_fields"]
        self.assertEqual([(c["sent"], c["returned"]) for c in changes], [(" ", ":")])
        self.assertEqual(statuses(result), [("filled", "2018")])

    def test_brackets_kept_with_answer(self):
        result = cr.compare(self.SENT, "We met in [ADD_YEAR] 2018. They are kind.")
        self.assertEqual(statuses(result), [("partly filled", "[ADD_YEAR] 2018")])

    def test_answer_resembling_the_placeholder(self):
        result = cr.compare(self.SENT, "We met in [YEAR UNSURE]. They are kind.")
        self.assertEqual(result["changes_outside_fields"], [])
        self.assertEqual(statuses(result)[0][1], "[YEAR UNSURE]")

    def test_dark_red_counts_as_red(self):
        from docx import Document
        from docx.shared import RGBColor
        doc = Document()
        run = doc.add_paragraph().add_run("[ADD_X]")
        run.font.color.rgb = RGBColor(0xCC, 0x00, 0x00)
        self.assertTrue(cr.is_red(run))


if __name__ == "__main__":
    unittest.main()
