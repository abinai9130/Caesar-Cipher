import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CLI = str(Path(__file__).resolve().parent / "cli.py")


def run_cli(*args):
    return subprocess.run(
        [sys.executable, CLI, *args],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


class TestUnifiedCLI(unittest.TestCase):
    def test_file_and_out_flags(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "plain.txt"
            enc = Path(tmp) / "cipher.txt"
            dec = Path(tmp) / "decoded.txt"
            sample = (
                "This is a secret message through Caesar cipher. "
                "Don't forget to compare observed letter frequencies against typical English!"
            )
            src.write_text(sample, encoding="utf-8")

            run_cli("encrypt", "--file", str(src), "--shift", "3", "--out", str(enc))
            self.assertEqual(enc.read_text(encoding="utf-8").strip(), run_cli("encrypt", sample, "--shift", "3"))

            run_cli("crack", "--file", str(enc), "--out", str(dec))
            self.assertEqual(dec.read_text(encoding="utf-8").strip(), sample)

    def test_rot13_atbash_railfence_playfair_affine_vigenere(self):
        self.assertEqual(run_cli("rot13", "Hello World!"), "Uryyb Jbeyq!")
        self.assertEqual(run_cli("atbash", "abc XYZ"), "zyx CBA")
        self.assertEqual(run_cli("railfence", "encrypt", "HELLO WORLD", "--rails", "3"), "HOREL OLLWD")
        self.assertEqual(run_cli("railfence", "decrypt", "HOREL OLLWD", "--rails", "3"), "HELLO WORLD")
        self.assertEqual(run_cli("affine", "encrypt", "Hello World!", "--a", "5", "--b", "8"), "Rclla Oaplx!")
        self.assertEqual(run_cli("vigenere", "encrypt", "Attack at dawn!", "--key", "LEMON"), "Lxfopv ef rnhr!")
        self.assertEqual(run_cli("playfair", "encrypt", "Hide the gold in the tree stump", "--key", "PLAYFAIR EXAMPLE"), "BMODZBXDNABEKUDMUIXMMOUVIF")
        self.assertIn("20 : message", run_cli("bruteforce", "gymmuay"))


if __name__ == "__main__":
    unittest.main()
