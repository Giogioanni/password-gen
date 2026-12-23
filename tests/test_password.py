import string
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
import main

ALL_GROUPS = [string.ascii_uppercase, string.ascii_lowercase, string.digits, main.SYMBOLS]


class TestGeneratePassword(unittest.TestCase):
    def test_length(self):
        for length in (5, 15, 128):
            self.assertEqual(len(main.generate_password(length, ALL_GROUPS)), length)

    def test_includes_every_chosen_type(self):
        for _ in range(500):
            password = main.generate_password(5, ALL_GROUPS)
            for group in ALL_GROUPS:
                self.assertTrue(any(c in group for c in password))

    def test_only_uses_chosen_types(self):
        self.assertTrue(main.generate_password(50, [string.digits]).isdecimal())

    def test_length_out_of_range(self):
        for length in (0, 4, 129):
            with self.assertRaises(ValueError):
                main.generate_password(length, ALL_GROUPS)

    def test_nothing_chosen(self):
        with self.assertRaises(ValueError):
            main.generate_password(15, [])


if __name__ == "__main__":
    unittest.main()
