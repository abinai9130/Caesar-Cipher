import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from classical import (
    atbash,
    playfair_decrypt,
    playfair_encrypt,
    playfair_matrix,
    rail_fence_decrypt,
    rail_fence_encrypt,
    rot13,
)
from crack import chi_squared_score


class TestClassicalCiphers(unittest.TestCase):
    def test_rot13_is_self_inverse(self):
        text = "Hello, Caesar 2026!"
        self.assertEqual(rot13(text), "Uryyb, Pnrfne 2026!")
        self.assertEqual(rot13(rot13(text)), text)

    def test_atbash_is_self_inverse_and_preserves_case(self):
        self.assertEqual(atbash("abc XYZ! 123"), "zyx CBA! 123")
        self.assertEqual(atbash(atbash("Attack at Dawn!")), "Attack at Dawn!")

    def test_rail_fence_round_trip_and_preserves_frequencies(self):
        text = "WE ARE DISCOVERED FLEE AT ONCE"
        encrypted = rail_fence_encrypt(text, rails=3)
        self.assertEqual(rail_fence_decrypt(encrypted, rails=3), text)
        # Transposition preserves single-letter frequencies identically!
        self.assertAlmostEqual(chi_squared_score(text), chi_squared_score(encrypted), places=10)
        self.assertEqual(rail_fence_encrypt("", 3), "")
        self.assertEqual(rail_fence_decrypt("", 3), "")
        with self.assertRaises(ValueError):
            rail_fence_encrypt("abc", rails=1)
        with self.assertRaises(ValueError):
            rail_fence_decrypt("abc", rails=1)

    def test_playfair_matrix_and_round_trip(self):
        mat = playfair_matrix("PLAYFAIR EXAMPLE")
        self.assertEqual(len(mat), 5)
        self.assertTrue(all(len(row) == 5 for row in mat))
        flat = [ch for row in mat for ch in row]
        self.assertEqual(len(set(flat)), 25)
        self.assertNotIn("J", flat)

        ct = playfair_encrypt("Hide the gold in the tree stump", "PLAYFAIR EXAMPLE")
        self.assertEqual(ct, "BMODZBXDNABEKUDMUIXMMOUVIF")
        self.assertEqual(playfair_decrypt(ct, "PLAYFAIR EXAMPLE"), "HIDETHEGOLDINTHETREXESTUMP")

        with self.assertRaises(ValueError):
            playfair_decrypt("ABC", "KEY")


if __name__ == "__main__":
    unittest.main()
