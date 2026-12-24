"""Affine cipher encryption, decryption, modular inverse, and chi-squared cracker.

The Affine cipher generalizes the Caesar cipher (which is the special case a = 1):

    Encrypt:  E(x) = (a * x + b) mod 26
    Decrypt:  D(y) = a^-1 * (y - b) mod 26

Key validity:
  The modular multiplicative inverse a^-1 mod 26 exists if and only if
  gcd(a, 26) == 1. That leaves exactly 12 valid values of a:
      [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]
  Combined with 26 values of b (0..25), the entire key space is only
  12 * 26 = 312 keys — so chi-squared scoring can still break it instantly!
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from crack import chi_squared_score  # noqa: E402

MOD = 26
VALID_A = tuple(a for a in range(MOD) if math.gcd(a, MOD) == 1)


def extended_gcd(a, b):
    """Return (g, x, y) such that a * x + b * y == g == gcd(a, b)."""
    if b == 0:
        return (a, 1, 0)
    g, x1, y1 = extended_gcd(b, a % b)
    return (g, y1, x1 - (a // b) * y1)


def mod_inverse(a, m=MOD):
    """Return the modular multiplicative inverse of a mod m.

    Raises ValueError when gcd(a, m) != 1 (no inverse exists).
    """
    a_mod = a % m
    g, x, _ = extended_gcd(a_mod, m)
    if g != 1:
        raise ValueError(
            f"a={a} has no modular inverse mod {m} because gcd({a_mod}, {m})={g} != 1. "
            f"Valid values of a mod 26: {list(VALID_A)}"
        )
    return x % m


def _transform(text, a, b, decrypt_mode=False):
    a_mod = a % MOD
    b_mod = b % MOD
    a_inv = mod_inverse(a_mod, MOD)  # Always validate key, even when encrypting.

    output = []
    for ch in text:
        if "a" <= ch <= "z":
            x = ord(ch) - ord("a")
            y = (a_inv * (x - b_mod)) % MOD if decrypt_mode else (a_mod * x + b_mod) % MOD
            output.append(chr(ord("a") + y))
        elif "A" <= ch <= "Z":
            x = ord(ch) - ord("A")
            y = (a_inv * (x - b_mod)) % MOD if decrypt_mode else (a_mod * x + b_mod) % MOD
            output.append(chr(ord("A") + y))
        else:
            output.append(ch)
    return "".join(output)


def encrypt(plaintext, a, b):
    """Encrypt plaintext with E(x) = (a*x + b) mod 26, preserving case & non-letters."""
    return _transform(plaintext, a, b, decrypt_mode=False)


def decrypt(ciphertext, a, b):
    """Decrypt ciphertext with D(y) = a^-1*(y - b) mod 26, preserving case & non-letters."""
    return _transform(ciphertext, a, b, decrypt_mode=True)


def rank_candidates(ciphertext):
    """Score all 312 valid (a, b) keys and return them sorted best-first (lowest chi^2)."""
    candidates = []
    for a in VALID_A:
        for b in range(MOD):
            plaintext = decrypt(ciphertext, a, b)
            candidates.append({
                "a": a,
                "b": b,
                "plaintext": plaintext,
                "score": chi_squared_score(plaintext),
            })
    candidates.sort(key=lambda item: item["score"])
    return candidates


def crack_affine(ciphertext):
    """Return the most likely Affine decryption as {a, b, plaintext, score}."""
    return rank_candidates(ciphertext)[0]


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage:")
        print('  python3 py/affine.py encrypt "<plaintext>" <a> <b>')
        print('  python3 py/affine.py decrypt "<ciphertext>" <a> <b>')
        print('  python3 py/affine.py crack "<ciphertext>"')
        sys.exit(1)

    command = sys.argv[1].lower()
    if command == "encrypt" and len(sys.argv) >= 5:
        print(encrypt(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    elif command == "decrypt" and len(sys.argv) >= 5:
        print(decrypt(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    elif command == "crack":
        print("Top 3 candidates out of 312 keys (lower chi^2 = closer to English):")
        for rank, cand in enumerate(rank_candidates(sys.argv[2])[:3], start=1):
            print(
                f"  #{rank}  a={cand['a']:2d} b={cand['b']:2d}  "
                f"chi^2={cand['score']:7.2f}  {cand['plaintext']}"
            )
    else:
        print(f"Unknown command or missing arguments: {command}")
        sys.exit(1)
