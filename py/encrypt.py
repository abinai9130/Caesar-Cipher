LETTERS_LOWER = 'abcdefghijklmnopqrstuvwxyz'
LETTERS_UPPER = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def encrypt(initial, shift):
    """Use: encrypt("Hello World!", 4) -> 'Lipps Asvph!'
    Use: encrypt("message", 98) -> 'gymmuay'

    Encrypts text using Caesar Cipher (mod 26), preserving case and
    non-letter characters.
    """
    normalized = shift % len(LETTERS_LOWER)
    output = []

    for char in initial:
        if char in LETTERS_LOWER:
            output.append(LETTERS_LOWER[(LETTERS_LOWER.index(char) + normalized) % len(LETTERS_LOWER)])
        elif char in LETTERS_UPPER:
            output.append(LETTERS_UPPER[(LETTERS_UPPER.index(char) + normalized) % len(LETTERS_UPPER)])
        else:
            output.append(char)

    return "".join(output)
