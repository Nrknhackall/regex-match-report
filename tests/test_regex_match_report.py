import unittest

from regex_match_report import report_matches


class ReportTests(unittest.TestCase):
    def test_positions_on_one_line(self):
        result = report_matches("cat", "a cat!")[0]
        self.assertEqual((result["start"], result["end"], result["line"], result["column"]), (2, 5, 1, 3))

    def test_positions_across_lines(self):
        result = report_matches("second", "first\nsecond")[0]
        self.assertEqual((result["line"], result["column"], result["endLine"], result["endColumn"]), (2, 1, 2, 7))

    def test_capture_groups_and_names(self):
        result = report_matches(r"(?P<word>\w+)-(\d+)", "item-42")[0]
        self.assertEqual(result["groups"], [
            {"index": 1, "name": "word", "text": "item", "start": 0, "end": 4},
            {"index": 2, "name": None, "text": "42", "start": 5, "end": 7},
        ])

    def test_unmatched_optional_group(self):
        result = report_matches(r"(a)?b", "b")[0]
        self.assertIsNone(result["groups"][0]["text"])
        self.assertEqual(result["groups"][0]["start"], -1)

    def test_ignore_case(self):
        self.assertEqual(len(report_matches("abc", "ABC", ignore_case=True)), 1)

    def test_multiline_flag(self):
        self.assertEqual(len(report_matches("^x$", "x\ny", multiline=True)), 1)

    def test_dotall_flag(self):
        self.assertEqual(len(report_matches("a.b", "a\nb", dotall=True)), 1)

    def test_multiple_matches(self):
        self.assertEqual([item["start"] for item in report_matches("x", "x x")], [0, 2])

    def test_zero_width_matches(self):
        self.assertEqual([item["start"] for item in report_matches(r"(?=b)", "bb")], [0, 1])

    def test_no_matches(self):
        self.assertEqual(report_matches("missing", "text"), [])


if __name__ == "__main__":
    unittest.main()
