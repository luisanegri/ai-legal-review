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
        self.assertEqual(statuses(result), [("filled", "[YEAR UNSURE]")])

    def test_answer_with_brackets_is_filled(self):
        result = cr.compare(self.SENT, "We met in June 2019 [approx.]. They are kind.")
        self.assertEqual(statuses(result), [("filled", "June 2019 [approx.]")])

    def test_dark_red_counts_as_red(self):
        from docx import Document
        from docx.shared import RGBColor
        doc = Document()
        run = doc.add_paragraph().add_run("[ADD_X]")
        run.font.color.rgb = RGBColor(0xCC, 0x00, 0x00)
        self.assertTrue(cr.is_red(run))


def pairs(result):
    return [(c["sent"], c["returned"]) for c in result["changes_outside_fields"]]


class Alignment(unittest.TestCase):
    """Black text edited right next to a field, or between two fields."""

    def test_punctuation_deleted_after_a_field(self):
        sent = [("fixed", "We met in "), ("field", "[ADD_YEAR]"), ("fixed", ". Done.")]
        result = cr.compare(sent, "We met in 2018 Done.")
        self.assertEqual(statuses(result), [("filled", "2018")])
        self.assertEqual(pairs(result), [(".", "")])

    def test_black_text_edited_between_two_close_fields(self):
        sent = [("fixed", "In "), ("field", "[X]"), ("fixed", ", in "),
                ("field", "[Y]"), ("fixed", " we went.")]
        result = cr.compare(sent, "On 2019, at Rio we went.")
        self.assertEqual(statuses(result), [("filled", "2019"), ("filled", "Rio")])
        self.assertEqual(pairs(result), [("In", "On"), ("in", "at")])

    def test_black_edit_near_a_field_is_reported(self):
        sent = [("fixed", "Born in Rio "), ("field", "[CITY]"), ("fixed", " area")]
        result = cr.compare(sent, "Born in Rio, Niteroi area")
        self.assertEqual(statuses(result), [("filled", "Niteroi")])
        self.assertEqual(pairs(result), [("", ",")])

    def test_edits_on_both_sides_of_a_field_stay_separate(self):
        sent = [("fixed", "I am a "), ("field", "[JOB]"), ("fixed", " in a city.")]
        result = cr.compare(sent, "I am the cook in the city.")
        self.assertEqual(statuses(result), [("filled", "cook")])
        self.assertEqual(pairs(result), [("a", "the"), ("a", "the")])


class WholeWords(unittest.TestCase):
    """Widen only when an edit cuts through a word."""
    SENT = [("fixed", "We met in "), ("field", "[ADD_YEAR]"),
            ("fixed", ". They are very kind people.\nSee you in Rio soon.")]
    BASE = "We met in 2018. They are very kind people.\nSee you in Rio soon."

    def check(self, returned, expected):
        result = cr.compare(self.SENT, returned)
        self.assertEqual(statuses(result), [("filled", "2018")])
        self.assertEqual(pairs(result), expected)

    def test_word_deleted(self):
        self.check(self.BASE.replace(" very", ""), [(" very", "")])

    def test_words_added(self):
        self.check(self.BASE.replace("kind", "kind and good"), [("", " and good")])

    def test_comma_added(self):
        self.check(self.BASE.replace("Rio", "Rio,"), [("", ",")])

    def test_paragraph_deleted(self):
        self.check(self.BASE.split("\n")[0], [("\nSee you in Rio soon.", "")])

    def test_letter_added_to_a_word(self):
        self.check(self.BASE.replace("people", "peoples"), [("people", "peoples")])


W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def raw_docx(path, body_xml):
    """A .docx whose single paragraph is the given w:p inner XML."""
    from docx import Document
    from lxml import etree
    doc = Document()
    p = doc.add_paragraph()._p
    for el in etree.fromstring(f'<x xmlns:w="{W}">{body_xml}</x>'):
        p.append(el)
    doc.save(path)
    return path


def r(text, red=False):
    color = '<w:rPr><w:color w:val="FF0000"/></w:rPr>' if red else ""
    return f'<w:r>{color}<w:t xml:space="preserve">{text}</w:t></w:r>'


def deleted(text):
    return (f'<w:del w:id="1" w:author="A"><w:r>'
            f'<w:delText xml:space="preserve">{text}</w:delText></w:r></w:del>')


def inserted(text):
    return f'<w:ins w:id="2" w:author="A">{r(text)}</w:ins>'


class WordMarkup(unittest.TestCase):
    """Tracked changes and hyperlinks."""

    def setUp(self):
        import tempfile
        self.tmp = Path(tempfile.mkdtemp())

    def test_tracked_changes_read_as_accepted(self):
        sent = raw_docx(self.tmp / "s.docx", r("We met in ") + r("[ADD_YEAR]", red=True) + r(". Bye."))
        ret = raw_docx(self.tmp / "r.docx", r("We met in ") + deleted("[ADD_YEAR]")
                       + inserted("2018") + r(". Bye") + deleted(".") + inserted("!"))
        result = cr.compare_files(sent, ret)
        self.assertEqual(statuses(result), [("filled", "2018")])
        self.assertEqual(pairs(result), [(".", "!")])
        self.assertTrue(result["tracked_changes"])

    def test_report_warns_about_tracked_changes(self):
        result = run("returned_ok_black.docx")
        self.assertNotIn("Tracked changes", cr.report(result))
        result["tracked_changes"] = True
        self.assertIn("Tracked changes", cr.report(result))

    def test_no_tracked_changes_flag_on_plain_file(self):
        self.assertFalse(run("returned_ok_black.docx")["tracked_changes"])

    def test_hyperlink_text_is_read_on_both_sides(self):
        link = (f'<w:hyperlink w:anchor="x">{r("ana@example.com")}'
                f'{r("[ADD_PHONE]", red=True)}</w:hyperlink>')
        sent = raw_docx(self.tmp / "s.docx", r("Write to ") + link + r(" anytime."))
        result = cr.compare_files(sent, sent)
        self.assertEqual(result["changes_outside_fields"], [])
        self.assertEqual(statuses(result), [("left as sent", "[ADD_PHONE]")])


if __name__ == "__main__":
    unittest.main()
