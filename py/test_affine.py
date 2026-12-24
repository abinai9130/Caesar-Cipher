import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from affine import VALID_A, crack_affine, decrypt, encrypt, extended_gcd, mod_inverse, rank_candidates
from encrypt import encrypt as caesar_encrypt


class TestAffineCipher(unittest.TestCase):
    def test_valid_a_count_and_extended_gcd(self):
        self.assertEqual(len(VALID_A), 12)
        for a in VALID_A:
            g, x, y = extended_gcd(a, 26)
            self.assertEqual(g, 1)
            self.assertEqual(a * x + 26 * y, 1)
            self.assertEqual((a * mod_inverse(a, 26)) % 26, 1)

    def test_invalid_a_raises_value_error(self):
        for bad_a in (0, 2, 4, 13, 26):
            with self.assertRaises(ValueError):
                mod_inverse(bad_a, 26)
            with self.assertRaises(ValueError):
                encrypt("Hello", bad_a, 5)
            with self.assertRaises(ValueError):
                decrypt("Hello", bad_a, 5)

    def test_a_equals_1_matches_caesar_cipher(self):
        text = "Hello World! 123"
        self.assertEqual(encrypt(text, 1, 4), caesar_encrypt(text, 4))
        self.assertEqual(decrypt(encrypt(text, 1, 4), 1, 4), text)

    def test_encrypt_decrypt_round_trip_and_key_normalization(self):
        plaintext = "Affine Cipher: E(x) = (5x + 8) mod 26!"
        ciphertext = encrypt(plaintext, 5, 8)
        self.assertEqual(ciphertext, encrypt(plaintext, 5 + 26, 8 - 52))
        self.assertEqual(decrypt(ciphertext, 5, 8), plaintext)
        self.assertEqual(decrypt(ciphertext, -21, 34), plaintext)

    def test_crack_affine_recovers_keys_and_plaintext(self):
        plaintext = (
            "The Affine cipher multiplies each letter index by a coprime key and adds a shift "
            "modulo twenty-six. Because only three hundred twelve valid key pairs exist, "
            "chi-squared frequency analysis breaks it immediately."
        )
        ciphertext = encrypt(plaintext, 7, 15)
        result = crack_affine(ciphertext)
        self.assertEqual(result["a"], 7)
        self.assertEqual(result["b"], 15)
        self.assertEqual(result["plaintext"], plaintext)

        ranked = rank_candidates(ciphertext)
        self.assertEqual(len(ranked), 312)
        self.assertLessEqual(ranked[0]["score"], ranked[1]["score"])


if __name__ == "__main__":
    unittest.main()
