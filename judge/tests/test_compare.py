import unittest

from judge.compare import normalize_output, outputs_match, outputs_match_float


class TestCompare(unittest.TestCase):
    def test_exact_match(self) -> None:
        self.assertTrue(outputs_match("8\n-2\n15\n0\n", "8\n-2\n15\n0\n"))

    def test_crlf_and_lf_match(self) -> None:
        self.assertTrue(outputs_match("8\r\n-2\r\n", "8\n-2\n"))

    def test_trailing_spaces_and_tabs_ignored(self) -> None:
        self.assertTrue(outputs_match("8   \n-2\t\t\n", "8\n-2"))

    def test_trailing_empty_lines_ignored(self) -> None:
        self.assertTrue(outputs_match("8\n-2\n\n\n", "8\n-2\n"))

    def test_leading_whitespace_not_ignored(self) -> None:
        self.assertFalse(outputs_match(" 8\n", "8\n"))

    def test_internal_blank_lines_preserved(self) -> None:
        self.assertFalse(outputs_match("8\n\n-2\n", "8\n-2\n"))

    def test_empty_outputs_match(self) -> None:
        self.assertEqual(normalize_output("\r\n\n  \t \n"), "")
        self.assertTrue(outputs_match("", "\n\n"))

    def test_real_difference_fails(self) -> None:
        self.assertFalse(outputs_match("8\n-1\n", "8\n-2\n"))


class TestFloatCompare(unittest.TestCase):
    def test_absolute_tolerance(self) -> None:
        # FEATURES §5 acceptance check: 0.3333334 accepted for 0.333333 with eps=1e-6.
        self.assertTrue(outputs_match_float("0.3333334\n", "0.333333\n", 1e-6))
        self.assertFalse(outputs_match_float("0.333335\n", "0.333333\n", 1e-6))

    def test_relative_tolerance_for_large_numbers(self) -> None:
        self.assertTrue(outputs_match_float("1000000.5\n", "1000000.0\n", 1e-6))
        self.assertFalse(outputs_match_float("1000002.0\n", "1000000.0\n", 1e-6))

    def test_mixed_text_and_numbers(self) -> None:
        self.assertTrue(outputs_match_float("YES  1.0000001\n", "YES 1.0\n", 1e-6))
        self.assertFalse(outputs_match_float("NO 1.0\n", "YES 1.0\n", 1e-6))

    def test_token_count_must_match(self) -> None:
        self.assertFalse(outputs_match_float("1.0 2.0\n", "1.0\n", 1e-6))

    def test_nan_and_inf_rejected_for_numeric_expected(self) -> None:
        self.assertFalse(outputs_match_float("nan\n", "0.0\n", 1e-6))
        self.assertFalse(outputs_match_float("inf\n", "1e300\n", 1e-6))
        self.assertFalse(outputs_match_float("abc\n", "1.0\n", 1e-6))


if __name__ == "__main__":
    unittest.main()
