import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from bruteforce import bruteforce
from crack import chi_squared_score, crack, rank_candidates
from decrypt import decrypt
from encrypt import encrypt


class TestCaesarCipher(unittest.TestCase):
    def test_shared_vectors(self):
        vectors = json.loads((ROOT / "test_vectors.json").read_text(encoding="utf-8"))
        for case in vectors["cipher_cases"]:
            with self.subTest(case=case["name"]):
                self.assertEqual(encrypt(case["plaintext"], case["shift"]), case["ciphertext"])
                self.assertEqual(decrypt(case["ciphertext"], case["shift"]), case["plaintext"])
        for case in vectors["crack_cases"]:
            with self.subTest(case=case["name"]):
                result = crack(case["ciphertext"])
                self.assertEqual(result["shift"], case["shift"])
                self.assertEqual(result["plaintext"], case["plaintext"])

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

    def test_chi_squared_scores_english_lower_than_shifted_text(self):
        plaintext = (
            "The Caesar cipher is a substitution cipher where each letter "
            "is replaced by a letter some fixed number of positions down the alphabet."
        )
        ciphertext = encrypt(plaintext, 7)
        self.assertLess(chi_squared_score(plaintext), chi_squared_score(ciphertext))
        self.assertEqual(chi_squared_score("12345 !!!"), float("inf"))

    def test_crack_recovers_english_shift_and_preserves_case(self):
        plaintext = (
            "We hold these truths to be self-evident, that all people are created equal, "
            "and frequency analysis breaks Caesar ciphers effortlessly."
        )
        ciphertext = encrypt(plaintext, 13)
        result = crack(ciphertext)
        self.assertEqual(result["shift"], 13)
        self.assertEqual(result["plaintext"], plaintext)

        ranked = rank_candidates(ciphertext)
        self.assertEqual(len(ranked), 26)
        self.assertLessEqual(ranked[0]["score"], ranked[1]["score"])


if __name__ == "__main__":
    unittest.main()
