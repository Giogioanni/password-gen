import string
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
import main


class TestGeneratePassword(unittest.TestCase):
    def test_length(self):
        for length in (4, 12, 128):
            self.assertEqual(len(main.generate_password(length)), length)

    def test_includes_every_type(self):
        for _ in range(500):
            password = main.generate_password(4)
            for group in (string.ascii_lowercase, string.ascii_uppercase, string.digits, string.punctuation):
                self.assertTrue(any(c in group for c in password))

    def test_no_special_characters(self):
        for _ in range(500):
            self.assertTrue(main.generate_password(12, use_special=False).isalnum())

    def test_too_short(self):
        with self.assertRaises(ValueError):
            main.generate_password(2)


class TestLabel(unittest.TestCase):
    def test_good_labels(self):
        for label in ("gmail", "Work email", "me@site.com", "bank_2"):
            self.assertTrue(main.is_valid_label(label))

    def test_bad_labels(self):
        for label in ("", "work/email", "../../name", "a\\b", "a:b"):
            self.assertFalse(main.is_valid_label(label))


class TestSaving(unittest.TestCase):
    def save(self, folder, replace):
        with patch.object(main, "PASSWORDS_DIR", Path(folder)), patch.object(main, "tk"), \
             patch.object(main, "simpledialog") as dialog, patch.object(main, "messagebox") as box:
            dialog.askstring.return_value = "gmail"
            dialog.askinteger.return_value = 12
            box.askyesno.return_value = replace
            main.prompt_and_save()

    def test_only_replaces_when_told_to(self):
        with tempfile.TemporaryDirectory() as folder:
            file_path = Path(folder) / "gmail.txt"
            file_path.write_text("old")
            self.save(folder, replace=False)
            self.assertEqual(file_path.read_text(), "old")
            self.save(folder, replace=True)
            self.assertEqual(len(file_path.read_text()), 12)


if __name__ == "__main__":
    unittest.main()
