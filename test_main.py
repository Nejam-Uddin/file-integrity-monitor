import unittest
import main as m


class Checks(unittest.TestCase):
    def test_unchanged(self):
        self.assertEqual(list(m.compare({"x": "a"}, {"x": "a"})), [])

    def test_change(self):
        self.assertEqual(
            list(m.compare({"a": "1"}, {"b": "2"})), [("deleted", "a"), ("added", "b")]
        )

    def test_missing(self):
        self.assertRaises(ValueError, m.snapshot, m.Path("main.py"))
