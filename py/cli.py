"""Unified CLI for Caesar, ROT13, Vigenere, Affine, Atbash, Rail Fence, and Playfair.

Examples:
  python3 py/cli.py encrypt "Hello World!" --shift 4
  python3 py/cli.py decrypt "Lipps Asvph!" --shift 4
  python3 py/cli.py rot13 "Hello World!"
  python3 py/cli.py bruteforce "gymmuay"
  python3 py/cli.py crack --file secret.txt
  python3 py/cli.py crack "Wklv lv d vhfuhw phvvdjh" --out decoded.txt
  python3 py/cli.py vigenere encrypt "Attack at dawn!" --key LEMON
  python3 py/cli.py vigenere crack --file vig.txt
  python3 py/cli.py affine encrypt "Hello World!" --a 5 --b 8
  python3 py/cli.py affine crack --file aff.txt
  python3 py/cli.py atbash "Hello World!"
  python3 py/cli.py railfence encrypt "HELLO WORLD" --rails 3
  python3 py/cli.py playfair encrypt "Hide the gold" --key "PLAYFAIR EXAMPLE"
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import affine  # noqa: E402
from bruteforce import bruteforce  # noqa: E402
from classical import (  # noqa: E402
    atbash,
    playfair_decrypt,
    playfair_encrypt,
    rail_fence_decrypt,
    rail_fence_encrypt,
    rot13,
)
from crack import crack, rank_candidates  # noqa: E402
from decrypt import decrypt as caesar_decrypt  # noqa: E402
from encrypt import encrypt as caesar_encrypt  # noqa: E402
import vigenere  # noqa: E402


def _add_io_args(parser):
    parser.add_argument("text", nargs="?", help="Input text (or use --file)")
    parser.add_argument("--file", dest="input_file", help="Read input text from a file")
    parser.add_argument("--out", dest="output_file", help="Write output text to a file")


def _read_input(args):
    if args.input_file:
        return Path(args.input_file).read_text(encoding="utf-8")
    if args.text is not None:
        return args.text
    raise SystemExit("Error: provide input text as an argument or via --file <path>.")


def _write_output(text, output_file):
    if output_file:
        Path(output_file).write_text(text + ("\n" if not text.endswith("\n") else ""), encoding="utf-8")
    else:
        print(text)


def build_parser():
    parser = argparse.ArgumentParser(description="Unified classical cipher CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    # Top-level Caesar shortcuts
    p_enc = sub.add_parser("encrypt", help="Encrypt with Caesar cipher")
    _add_io_args(p_enc)
    p_enc.add_argument("--shift", type=int, default=3)

    p_dec = sub.add_parser("decrypt", help="Decrypt with Caesar cipher")
    _add_io_args(p_dec)
    p_dec.add_argument("--shift", type=int, default=3)

    p_rot = sub.add_parser("rot13", help="Apply ROT13 (self-inverse Caesar shift 13)")
    _add_io_args(p_rot)

    p_bf = sub.add_parser("bruteforce", help="List all 26 Caesar decryption candidates")
    _add_io_args(p_bf)

    p_crack = sub.add_parser("crack", help="Auto-crack Caesar cipher using chi-squared scoring")
    _add_io_args(p_crack)
    p_crack.add_argument("--top", type=int, default=1, help="Show top N candidates (default 1)")

    # Atbash
    p_atbash = sub.add_parser("atbash", help="Apply Atbash alphabet reversal")
    _add_io_args(p_atbash)

    # Vigenere
    p_vig = sub.add_parser("vigenere", help="Vigenere cipher commands")
    vig_sub = p_vig.add_subparsers(dest="action", required=True)
    for act in ("encrypt", "decrypt"):
        pv = vig_sub.add_parser(act)
        _add_io_args(pv)
        pv.add_argument("--key", required=True)
    pvc = vig_sub.add_parser("crack")
    _add_io_args(pvc)
    pvc.add_argument("--key-length", type=int, default=None)

    # Affine
    p_aff = sub.add_parser("affine", help="Affine cipher commands")
    aff_sub = p_aff.add_subparsers(dest="action", required=True)
    for act in ("encrypt", "decrypt"):
        pa = aff_sub.add_parser(act)
        _add_io_args(pa)
        pa.add_argument("--a", type=int, required=True)
        pa.add_argument("--b", type=int, required=True)
    pac = aff_sub.add_parser("crack")
    _add_io_args(pac)

    # Rail Fence
    p_rf = sub.add_parser("railfence", help="Rail Fence transposition cipher commands")
    rf_sub = p_rf.add_subparsers(dest="action", required=True)
    for act in ("encrypt", "decrypt"):
        pr = rf_sub.add_parser(act)
        _add_io_args(pr)
        pr.add_argument("--rails", type=int, default=3)

    # Playfair
    p_pf = sub.add_parser("playfair", help="Playfair 5x5 digraph cipher commands")
    pf_sub = p_pf.add_subparsers(dest="action", required=True)
    for act in ("encrypt", "decrypt"):
        pp = pf_sub.add_parser(act)
        _add_io_args(pp)
        pp.add_argument("--key", required=True)

    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    text = _read_input(args)

    if args.command == "encrypt":
        out = caesar_encrypt(text, args.shift)
    elif args.command == "decrypt":
        out = caesar_decrypt(text, args.shift)
    elif args.command == "rot13":
        out = rot13(text)
    elif args.command == "bruteforce":
        candidates = bruteforce(text, print_results=False)
        out = "\n".join(f"{shift:2d} : {cand}" for shift, cand in candidates.items())
    elif args.command == "crack":
        if args.top <= 1:
            res = crack(text)
            out = res["plaintext"]
        else:
            ranked = rank_candidates(text)[: args.top]
            out = "\n".join(
                f"#{i}  shift={c['shift']:2d}  chi^2={c['score']:7.2f}  {c['plaintext']}"
                for i, c in enumerate(ranked, start=1)
            )
    elif args.command == "atbash":
        out = atbash(text)
    elif args.command == "vigenere":
        if args.action == "encrypt":
            out = vigenere.encrypt(text, args.key)
        elif args.action == "decrypt":
            out = vigenere.decrypt(text, args.key)
        else:
            res = vigenere.crack_vigenere(text, key_length=args.key_length)
            out = res["plaintext"]
    elif args.command == "affine":
        if args.action == "encrypt":
            out = affine.encrypt(text, args.a, args.b)
        elif args.action == "decrypt":
            out = affine.decrypt(text, args.a, args.b)
        else:
            out = affine.crack_affine(text)["plaintext"]
    elif args.command == "railfence":
        out = (
            rail_fence_encrypt(text, args.rails)
            if args.action == "encrypt"
            else rail_fence_decrypt(text, args.rails)
        )
    elif args.command == "playfair":
        out = (
            playfair_encrypt(text, args.key)
            if args.action == "encrypt"
            else playfair_decrypt(text, args.key)
        )
    else:
        raise SystemExit(f"Unsupported command: {args.command}")

    _write_output(out, args.output_file)


if __name__ == "__main__":
    main()
