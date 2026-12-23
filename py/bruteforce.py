LETTERS_LOWER = 'abcdefghijklmnopqrstuvwxyz'
LETTERS_UPPER = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def bruteforce(initial, print_results=True):
    """Try all 26 decryption shifts (0-25) and return {shift: plaintext}.

    Use: bruteforce('gymmuay')[20] -> 'message'
    """
    results = {}

    for shift in range(26):
        output = []
        for char in initial:
            if char in LETTERS_LOWER:
                output.append(LETTERS_LOWER[(LETTERS_LOWER.index(char) - shift) % len(LETTERS_LOWER)])
            elif char in LETTERS_UPPER:
                output.append(LETTERS_UPPER[(LETTERS_UPPER.index(char) - shift) % len(LETTERS_UPPER)])
            else:
                output.append(char)
        candidate = "".join(output)
        results[shift] = candidate
        if print_results:
            print(f"{shift} : {candidate}")

    return results
