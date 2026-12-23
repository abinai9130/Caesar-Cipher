"""Crack a Caesar cipher automatically using chi-squared frequency analysis.

How it works:
  1. Generate all 26 candidate plaintexts (decryption shifts 0..25).
  2. For each candidate, count how often each letter a-z appears (observed, O_i).
  3. Compare against expected English counts (E_i = total_letters * freq_i / 100)
     using the chi-squared statistic:

         chi^2 = sum((O_i - E_i)^2 / E_i)

  4. A lower chi^2 score means the letter distribution is closer to English,
     so the candidate with the smallest score is the best guess.

Caveat: Short ciphertexts (under ~20-30 letters) can deviate heavily from
average English frequencies, so always inspect the top few ranked candidates.
"""

import sys
from pathlib import Path

# Support running both as a module (from repo root) and directly (python3 py/crack.py)
sys.path.insert(0, str(Path(__file__).resolve().parent))

from decrypt import decrypt  # noqa: E402

# Approximate English letter frequencies (%) from standard corpus analyses.
ENGLISH_FREQ = {
    "a": 8.167, "b": 1.492, "c": 2.782, "d": 4.253, "e": 12.702,
    "f": 2.228, "g": 2.015, "h": 6.094, "i": 6.966, "j": 0.153,
    "k": 0.772, "l": 4.025, "m": 2.406, "n": 6.749, "o": 7.507,
    "p": 1.929, "q": 0.095, "r": 5.987, "s": 6.327, "t": 9.056,
    "u": 2.758, "v": 0.978, "w": 2.360, "x": 0.150, "y": 1.974,
    "z": 0.074,
}


def letter_counts(text):
    """Return a dict mapping each lowercase ASCII letter a-z to its count."""
    counts = {letter: 0 for letter in ENGLISH_FREQ}
    for char in text.lower():
        if char in counts:
            counts[char] += 1
    return counts


def chi_squared_score(text):
    """Return the chi-squared distance from typical English letter frequencies.

    Lower scores indicate a closer match to English. Returns inf if text
    contains no ASCII letters.
    """
    counts = letter_counts(text)
    total = sum(counts.values())
    if total == 0:
        return float("inf")

    score = 0.0
    for letter, freq_percent in ENGLISH_FREQ.items():
        observed = counts[letter]
        expected = total * (freq_percent / 100.0)
        score += ((observed - expected) ** 2) / expected
    return score


def rank_candidates(ciphertext):
    """Return all 26 decryption candidates sorted best-first (lowest chi^2)."""
    candidates = []
    for shift in range(26):
        plaintext = decrypt(ciphertext, shift)
        candidates.append({
            "shift": shift,
            "plaintext": plaintext,
            "score": chi_squared_score(plaintext),
        })
    candidates.sort(key=lambda item: item["score"])
    return candidates


def crack(ciphertext):
    """Return the most likely decryption candidate as {shift, plaintext, score}."""
    return rank_candidates(ciphertext)[0]


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('Usage: python3 py/crack.py "<ciphertext>"')
        sys.exit(1)

    ciphertext_arg = " ".join(sys.argv[1:])
    print("Top 3 candidates (lower chi^2 = closer to English):")
    for rank, candidate in enumerate(rank_candidates(ciphertext_arg)[:3], start=1):
        print(
            f"  #{rank}  shift={candidate['shift']:2d}  "
            f"chi^2={candidate['score']:7.2f}  {candidate['plaintext']}"
        )
