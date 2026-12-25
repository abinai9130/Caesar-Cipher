"""Additional classical ciphers for learning and comparison.

Includes:
  - ROT13:     Caesar cipher with shift 13 (self-inverse).
  - Atbash:    Alphabet reversal (A<->Z, B<->Y, ...; self-inverse).
  - Rail Fence: Zig-zag transposition cipher (preserves letter frequencies,
                defeating naive monoalphabetic frequency analysis!).
  - Playfair:  5x5 digraph substitution cipher merging I and J.
"""

from encrypt import encrypt as caesar_encrypt


def rot13(text):
    """Apply ROT13 (Caesar shift 13); calling twice restores the original text."""
    return caesar_encrypt(text, 13)


def atbash(text):
    """Apply the Atbash cipher (A<->Z, a<->z), preserving case and non-letters."""
    out = []
    for ch in text:
        if "A" <= ch <= "Z":
            out.append(chr(ord("Z") - (ord(ch) - ord("A"))))
        elif "a" <= ch <= "z":
            out.append(chr(ord("z") - (ord(ch) - ord("a"))))
        else:
            out.append(ch)
    return "".join(out)


def _rail_pattern(length, rails):
    """Generate the rail index for each character position in a zig-zag wave."""
    if rails < 2:
        raise ValueError("rails must be >= 2.")
    rail = 0
    direction = 1
    pattern = []
    for _ in range(length):
        pattern.append(rail)
        rail += direction
        if rail == 0 or rail == rails - 1:
            direction *= -1
    return pattern


def rail_fence_encrypt(text, rails=3):
    """Encrypt text using a zig-zag Rail Fence transposition cipher."""
    if rails < 2:
        raise ValueError("rails must be >= 2.")
    if not text:
        return ""
    fence = [[] for _ in range(rails)]
    for ch, r in zip(text, _rail_pattern(len(text), rails)):
        fence[r].append(ch)
    return "".join("".join(row) for row in fence)


def rail_fence_decrypt(ciphertext, rails=3):
    """Decrypt a Rail Fence transposition ciphertext."""
    if rails < 2:
        raise ValueError("rails must be >= 2.")
    if not ciphertext:
        return ""
    pattern = _rail_pattern(len(ciphertext), rails)
    counts = [pattern.count(r) for r in range(rails)]

    rails_data = []
    idx = 0
    for count in counts:
        rails_data.append(list(ciphertext[idx:idx + count]))
        idx += count

    rail_pos = [0] * rails
    out = []
    for r in pattern:
        out.append(rails_data[r][rail_pos[r]])
        rail_pos[r] += 1
    return "".join(out)


def playfair_matrix(key):
    """Build the 5x5 Playfair key square (merging I and J)."""
    seen = set()
    square = []
    for ch in (key.upper() + "ABCDEFGHIKLMNOPQRSTUVWXYZ"):
        if not ("A" <= ch <= "Z"):
            continue
        ch = "I" if ch == "J" else ch
        if ch not in seen:
            seen.add(ch)
            square.append(ch)
    return [square[i:i + 5] for i in range(0, 25, 5)]


def _playfair_positions(matrix):
    pos = {}
    for r in range(5):
        for c in range(5):
            pos[matrix[r][c]] = (r, c)
    return pos


def _playfair_prepare(text):
    letters = [
        ("I" if ch == "J" else ch)
        for ch in text.upper()
        if "A" <= ch <= "Z"
    ]
    digraphs = []
    i = 0
    while i < len(letters):
        a = letters[i]
        if i + 1 < len(letters):
            b = letters[i + 1]
            if a == b:
                filler = "Q" if a == "X" else "X"
                digraphs.append((a, filler))
                i += 1
            else:
                digraphs.append((a, b))
                i += 2
        else:
            filler = "Q" if a == "X" else "X"
            digraphs.append((a, filler))
            i += 1
    return digraphs


def playfair_encrypt(text, key):
    """Encrypt text using the classic 5x5 Playfair digraph cipher (I/J merged)."""
    matrix = playfair_matrix(key)
    pos = _playfair_positions(matrix)
    out = []
    for a, b in _playfair_prepare(text):
        r1, c1 = pos[a]
        r2, c2 = pos[b]
        if r1 == r2:
            out.append(matrix[r1][(c1 + 1) % 5] + matrix[r2][(c2 + 1) % 5])
        elif c1 == c2:
            out.append(matrix[(r1 + 1) % 5][c1] + matrix[(r2 + 1) % 5][c2])
        else:
            out.append(matrix[r1][c2] + matrix[r2][c1])
    return "".join(out)


def playfair_decrypt(ciphertext, key):
    """Decrypt Playfair ciphertext (returns uppercase digraph stream; J maps to I)."""
    matrix = playfair_matrix(key)
    pos = _playfair_positions(matrix)
    letters = [
        ("I" if ch == "J" else ch)
        for ch in ciphertext.upper()
        if "A" <= ch <= "Z"
    ]
    if len(letters) % 2 != 0:
        raise ValueError("Playfair ciphertext must contain an even number of letters.")
    out = []
    for i in range(0, len(letters), 2):
        r1, c1 = pos[letters[i]]
        r2, c2 = pos[letters[i + 1]]
        if r1 == r2:
            out.append(matrix[r1][(c1 - 1) % 5] + matrix[r2][(c2 - 1) % 5])
        elif c1 == c2:
            out.append(matrix[(r1 - 1) % 5][c1] + matrix[(r2 - 1) % 5][c2])
        else:
            out.append(matrix[r1][c2] + matrix[r2][c1])
    return "".join(out)
