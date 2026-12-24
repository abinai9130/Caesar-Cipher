"""Vigenere cipher encryption, decryption, and IoC + chi-squared auto-cracker.

How breaking Vigenere works (classic two-stage attack):
  1. Estimate the key length k using the Index of Coincidence (IoC):

         IoC = sum(n_i * (n_i - 1)) / (N * (N - 1))

     - Random uniform text has IoC ~ 0.0385 (1/26).
     - English text has IoC ~ 0.0667.
     When you split the ciphertext into k columns (every k-th letter),
     the true key length makes every column a single-shift Caesar cipher,
     so the columns' average IoC jumps up toward ~0.0667.

  2. Once k is known, each column is just a Caesar cipher! Reuse crack()
     from py/crack.py on each column to recover its shift (key letter),
     then join the decrypted letters back in order.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from crack import ENGLISH_FREQ, chi_squared_score, crack  # noqa: E402

LETTERS_LOWER = "abcdefghijklmnopqrstuvwxyz"
ENGLISH_IOC = 0.0667


def _extract_key_shifts(key):
    """Convert alphabetic characters of key into shift values 0..25."""
    shifts = [ord(ch.lower()) - ord("a") for ch in key if ch.isascii() and ch.isalpha()]
    if not shifts:
        raise ValueError("Key must contain at least one ASCII letter (A-Z).")
    return shifts


def _shift_char(ch, shift):
    """Shift a single ASCII letter by shift (mod 26), preserving case."""
    if "a" <= ch <= "z":
        return chr(ord("a") + (ord(ch) - ord("a") + shift) % 26)
    if "A" <= ch <= "Z":
        return chr(ord("A") + (ord(ch) - ord("A") + shift) % 26)
    return ch


def encrypt(plaintext, key):
    """Encrypt plaintext with the Vigenere cipher, preserving case and non-letters.

    The key index only advances on ASCII letters.
    """
    shifts = _extract_key_shifts(key)
    output = []
    key_index = 0

    for ch in plaintext:
        if ch.isascii() and ch.isalpha():
            shift = shifts[key_index % len(shifts)]
            output.append(_shift_char(ch, shift))
            key_index += 1
        else:
            output.append(ch)

    return "".join(output)


def decrypt(ciphertext, key):
    """Decrypt Vigenere ciphertext, preserving case and non-letters."""
    shifts = _extract_key_shifts(key)
    output = []
    key_index = 0

    for ch in ciphertext:
        if ch.isascii() and ch.isalpha():
            shift = shifts[key_index % len(shifts)]
            output.append(_shift_char(ch, -shift))
            key_index += 1
        else:
            output.append(ch)

    return "".join(output)


def _letters_only(text):
    """Extract lowercase ASCII letters from text."""
    return "".join(ch.lower() for ch in text if ch.isascii() and ch.isalpha())


def index_of_coincidence(text):
    """Compute the Index of Coincidence for ASCII letters in text.

    English averages ~0.0667; uniform random letters average ~0.0385.
    Returns 0.0 when fewer than 2 ASCII letters are present.
    """
    counts = {letter: 0 for letter in ENGLISH_FREQ}
    total = 0
    for ch in text.lower():
        if ch in counts:
            counts[ch] += 1
            total += 1

    if total < 2:
        return 0.0

    numerator = sum(n * (n - 1) for n in counts.values())
    denominator = total * (total - 1)
    return numerator / denominator


def split_columns(letters, key_length):
    """Split a letters-only string into key_length Caesar columns."""
    return [letters[i::key_length] for i in range(key_length)]


def estimate_key_lengths(ciphertext, max_key_len=16):
    """Score candidate key lengths 1..max_key_len by average column IoC.

    Returns a list of {"length": k, "avg_ioc": float} sorted by highest IoC.
    """
    letters = _letters_only(ciphertext)
    if len(letters) < 4:
        return [{"length": 1, "avg_ioc": index_of_coincidence(letters)}]

    limit = max(1, min(max_key_len, len(letters) // 2))
    results = []

    for k in range(1, limit + 1):
        columns = split_columns(letters, k)
        avg_ioc = sum(index_of_coincidence(col) for col in columns) / len(columns)
        results.append({"length": k, "avg_ioc": avg_ioc})

    results.sort(key=lambda item: item["avg_ioc"], reverse=True)
    return results


def crack_with_key_length(ciphertext, key_length):
    """Recover the best Vigenere key of an exact length by cracking each column."""
    letters = _letters_only(ciphertext)
    if key_length < 1:
        raise ValueError("key_length must be >= 1.")

    columns = split_columns(letters, key_length)
    key_chars = []
    for col in columns:
        best_shift = crack(col)["shift"] if col else 0
        key_chars.append(LETTERS_LOWER[best_shift])

    key = "".join(key_chars)
    plaintext = decrypt(ciphertext, key)
    return {
        "key": key,
        "key_length": key_length,
        "plaintext": plaintext,
        "score": chi_squared_score(plaintext),
    }


def _reduce_key(key):
    """Collapse repeated key patterns, e.g. 'keykey' -> 'key'."""
    n = len(key)
    for period in range(1, n // 2 + 1):
        if n % period == 0 and key == key[:period] * (n // period):
            return key[:period]
    return key


def crack_vigenere(ciphertext, key_length=None, max_key_len=16):
    """Automatically crack a Vigenere cipher using IoC + column Caesar cracking.

    When key_length is omitted, evaluates the top IoC-ranked key lengths and
    picks the one minimizing (chi^2 + penalty * k) so longer multiples like
    'keykey' or 4*k cannot overfit short columns and beat the true key 'key'.
    """
    ioc_table = estimate_key_lengths(ciphertext, max_key_len=max_key_len)

    if key_length is not None:
        result = crack_with_key_length(ciphertext, key_length)
        avg_ioc = next((r["avg_ioc"] for r in ioc_table if r["length"] == key_length), 0.0)
        result["avg_ioc"] = avg_ioc
        result["ioc_table"] = ioc_table
        return result

    top_lengths = [entry["length"] for entry in ioc_table[:8]]
    candidates = []
    for k in sorted(top_lengths):
        candidate = crack_with_key_length(ciphertext, k)
        candidate["avg_ioc"] = next(r["avg_ioc"] for r in ioc_table if r["length"] == k)
        # Small complexity penalty (Occam's razor) prevents overfitting to multiples of k.
        candidate["adjusted_score"] = candidate["score"] + 8.0 * k
        candidates.append(candidate)

    chosen = min(candidates, key=lambda c: c["adjusted_score"])
    reduced = _reduce_key(chosen["key"])
    if reduced != chosen["key"]:
        chosen["key"] = reduced
        chosen["key_length"] = len(reduced)
    chosen.pop("adjusted_score", None)
    chosen["ioc_table"] = ioc_table
    return chosen


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage:")
        print('  python3 py/vigenere.py encrypt "<plaintext>" "<key>"')
        print('  python3 py/vigenere.py decrypt "<ciphertext>" "<key>"')
        print('  python3 py/vigenere.py crack "<ciphertext>" [key_length]')
        sys.exit(1)

    command = sys.argv[1].lower()
    if command == "encrypt" and len(sys.argv) >= 4:
        print(encrypt(sys.argv[2], sys.argv[3]))
    elif command == "decrypt" and len(sys.argv) >= 4:
        print(decrypt(sys.argv[2], sys.argv[3]))
    elif command == "crack":
        forced_len = int(sys.argv[3]) if len(sys.argv) >= 4 else None
        res = crack_vigenere(sys.argv[2], key_length=forced_len)
        print(f"Estimated key : {res['key']} (length {res['key_length']})")
        print(f"Average IoC   : {res['avg_ioc']:.4f} (English ~ {ENGLISH_IOC:.4f})")
        print(f"Chi^2 score   : {res['score']:.2f}")
        print(f"Plaintext     : {res['plaintext']}")
        print("\nTop key lengths by average column IoC:")
        for row in res["ioc_table"][:5]:
            print(f"  k={row['length']:2d}  avg_ioc={row['avg_ioc']:.4f}")
    else:
        print(f"Unknown command or missing arguments: {command}")
        sys.exit(1)
