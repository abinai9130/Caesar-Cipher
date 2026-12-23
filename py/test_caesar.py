import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from bruteforce import bruteforce
from decrypt import decrypt
from encrypt import encrypt


class TestCaesarCipher(unittest.TestCase):
    def test_encrypt_and_decrypt_preserve_case_and_non_letters(self):
        self.assertEqual(encrypt("Hello World! 123", 4), "Lipps Asvph! 123")
        self.assertEqual(decrypt("Lipps Asvph! 123", 4), "Hello World! 123")

    def test_wrap_around(self):
        self.assertEqual(encrypt("ZATTACKZ", 4), "DEXXEGOD")
        self.assertEqual(decrypt("DEXXEGOD", 4), "ZATTACKZ")

    def test_negative_and_large_shifts(self):
        self.assertEqual(encrypt("attack", -4), "wppwyg")
        self.assertEqual(decrypt("wppwyg", -4), "attack")
        self.assertEqual(encrypt("message", 98), "gymmuay")
        self.assertEqual(decrypt("gymmuay", 98), "message")

    def test_zero_shift_and_empty_string(self):
        self.assertEqual(encrypt("abc 123!", 0), "abc 123!")
        self.assertEqual(encrypt("", 4), "")
        self.assertEqual(decrypt("", 4), "")

    def test_bruteforce_returns_labeled_candidates(self):
        results = bruteforce("gymmuay", print_results=False)
        self.assertEqual(len(results), 26)
        self.assertEqual(results[0], "gymmuay")
        self.assertEqual(results[20], "message")

        results_upper = bruteforce("DEXXEGOD", print_results=False)
        self.assertEqual(results_upper[4], "ZATTACKZ")


if __name__ == "__main__":
    unittest.main()
