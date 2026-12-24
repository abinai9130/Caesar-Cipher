import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from vigenere import (
    crack_vigenere,
    decrypt,
    encrypt,
    estimate_key_lengths,
    index_of_coincidence,
    split_columns,
)


class TestVigenereCipher(unittest.TestCase):
    def test_encrypt_and_decrypt_preserve_case_and_non_letters(self):
        plaintext = "Attack at dawn! 123"
        ciphertext = encrypt(plaintext, "LEMON")
        self.assertEqual(ciphertext, "Lxfopv ef rnhr! 123")
        self.assertEqual(decrypt(ciphertext, "LEMON"), plaintext)

    def test_key_normalization_and_validation(self):
        self.assertEqual(encrypt("Hello, World!", "key"), encrypt("Hello, World!", "K-E-Y!"))
        with self.assertRaises(ValueError):
            encrypt("Hello", "12345")
        with self.assertRaises(ValueError):
            decrypt("Hello", "")

    def test_single_letter_key_matches_caesar_shift(self):
        self.assertEqual(encrypt("ZATTACKZ", "E"), "DEXXEGOD")
        self.assertEqual(decrypt("DEXXEGOD", "e"), "ZATTACKZ")

    def test_split_columns(self):
        self.assertEqual(split_columns("abcdefg", 3), ["adg", "be", "cf"])

    def test_index_of_coincidence_distinguishes_english_from_random(self):
        english = (
            "The Vigenere cipher is a method of encrypting alphabetic text by using a series "
            "of interwoven Caesar ciphers, based on the letters of a keyword."
        )
        encrypted = encrypt(english, "CRYPTO")
        self.assertGreater(index_of_coincidence(english), 0.055)
        self.assertLess(index_of_coincidence(encrypted), index_of_coincidence(english))
        self.assertEqual(index_of_coincidence("a"), 0.0)
        self.assertEqual(index_of_coincidence("12345"), 0.0)

    def test_crack_vigenere_recovers_key_and_plaintext(self):
        plaintext = (
            "Frequency analysis works against a Caesar cipher because every letter is shifted "
            "by the same amount. A Vigenere cipher hides those letter frequencies using a "
            "repeating keyword, making it harder to break. However, once you estimate the key "
            "length with the Index of Coincidence, each column becomes a simple Caesar cipher "
            "that chi-squared scoring can solve automatically."
        )
        key = "key"
        ciphertext = encrypt(plaintext, key)

        ioc_ranking = estimate_key_lengths(ciphertext, max_key_len=12)
        top_lengths = [row["length"] for row in ioc_ranking[:5]]
        self.assertIn(len(key), top_lengths)

        result = crack_vigenere(ciphertext, max_key_len=12)
        self.assertEqual(result["key"], key)
        self.assertEqual(result["plaintext"], plaintext)

    def test_crack_vigenere_with_explicit_key_length(self):
        plaintext = (
            "In cryptography, classical ciphers teach essential concepts about modular arithmetic, "
            "letter frequency distributions, statistical attacks, and why short repeating keys "
            "are vulnerable when ciphertext is long enough to analyze column by column. "
            "Every time a key repeats over English prose, the underlying statistics leak out "
            "through the Index of Coincidence and allow each column to be solved as a Caesar shift."
        )
        key = "cipher"
        ciphertext = encrypt(plaintext, key)
        result = crack_vigenere(ciphertext, key_length=len(key))
        self.assertEqual(result["key"], key)
        self.assertEqual(result["plaintext"], plaintext)

    def test_crack_vigenere_auto_finds_longer_key(self):
        plaintext = (
            "In cryptography, classical ciphers teach essential concepts about modular arithmetic, "
            "letter frequency distributions, statistical attacks, and why short repeating keys "
            "are vulnerable when ciphertext is long enough to analyze column by column. "
            "Every time a key repeats over English prose, the underlying statistics leak out "
            "through the Index of Coincidence and allow each column to be solved as a Caesar shift."
        )
        key = "lemon"
        ciphertext = encrypt(plaintext, key)
        result = crack_vigenere(ciphertext, max_key_len=12)
        self.assertEqual(result["key"], key)
        self.assertEqual(result["plaintext"], plaintext)


if __name__ == "__main__":
    unittest.main()
