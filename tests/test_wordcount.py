"""wordcount: 빈 입력, 한 줄, 여러 줄(한글 포함)."""
import io
import unittest
from contextlib import redirect_stdout
from unittest import mock

from src import wordcount


def run(text, *args):
    out = io.StringIO()
    with mock.patch("sys.stdin", io.StringIO(text)), redirect_stdout(out):
        wordcount.main(args)
    return out.getvalue()


class WordCount(unittest.TestCase):
    def test_empty_input(self):
        self.assertEqual(run(""), "0 0 0\n")

    def test_one_line(self):
        self.assertEqual(run("hello world\n"), "1 2 12\n")

    def test_several_lines_with_korean(self):
        self.assertEqual(run("안녕 세상\nhello\n하나 둘 셋\n"), "3 6 19\n")

    def test_chars_only(self):
        self.assertEqual(run("ab\ncd\n", "--chars-only"), "6\n")

    def test_lines_only(self):
        self.assertEqual(run("ab\ncd\n", "--lines-only"), "2\n")

    def test_words_only(self):
        self.assertEqual(run("a b\nc\n", "--words-only"), "3\n")

    def test_bytes_only(self):
        self.assertEqual(run("안\n", "--bytes-only"), "4\n")

    def test_max_line(self):
        self.assertEqual(run("ab\nabcd\n", "--max-line"), "4\n")

    def test_min_line(self):
        self.assertEqual(run("ab\nabcd\n", "--min-line"), "2\n")

    def test_blank(self):
        self.assertEqual(run("a\n\nb\n\n", "--blank"), "2\n")

    def test_tabs(self):
        self.assertEqual(run("a\tb\t\n", "--tabs"), "2\n")

    def test_spaces(self):
        self.assertEqual(run("a b c\n", "--spaces"), "2\n")

    def test_digits(self):
        self.assertEqual(run("a1b22\n", "--digits"), "3\n")

    def test_upper_count(self):
        self.assertEqual(run("aBC d\n", "--upper-count"), "2\n")

    def test_lower_count(self):
        self.assertEqual(run("aBc\n", "--lower-count"), "2\n")

    def test_vowels(self):
        self.assertEqual(run("Aeb\n", "--vowels"), "2\n")

    def test_punct(self):
        self.assertEqual(run("a,b.c!\n", "--punct"), "3\n")


if __name__ == "__main__":
    unittest.main()
