import unittest

from name_text import add, backspace, is_name, name_letters, reverse


class NameTextTests(unittest.TestCase):
    def test_keys_match_the_original_buttons(self):
        self.assertEqual(sorted(name_letters()), sorted("ABDULFTHIR"))
        self.assertEqual(name_letters("Ann Lee"), ["A", "N", "L", "E"])

    def test_typing_and_editing(self):
        text = ""
        for letter in "ABD":
            text = add(text, letter)
        self.assertEqual(text, "ABD")
        self.assertEqual(backspace(text), "AB")
        self.assertEqual(backspace(""), "")

    def test_reverse(self):
        self.assertEqual(reverse("ABDUL FATHIR"), "RIHTAF LUDBA")
        self.assertEqual(reverse(reverse("HI THERE")), "HI THERE")

    def test_is_name(self):
        self.assertTrue(is_name("abdul  fathir "))
        self.assertFalse(is_name("ABDUL"))


if __name__ == "__main__":
    unittest.main()
