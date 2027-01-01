import unittest
import study as s


class StudyChecks(unittest.TestCase):
    def test_ambiguous(self):
        self.assertEqual(len(list(s.correlate({"a": "x"}, {"b": "x", "c": "x"}))), 3)

    def test_move(self):
        self.assertEqual(
            list(s.correlate({"a": "x"}, {"b": "x"})), [("possible_move", "a", "b")]
        )
