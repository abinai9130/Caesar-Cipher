using System;

namespace CaesarLib
{
    public class Caesar
    {
        private static char[] _letters = {
            'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
            'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z'
        };
        /// <summary>
        /// Encrypt string using Caesar Cipher
        /// </summary>
        /// <param name="text">string to encrypt</param>
        /// <param name="shift">Shift by how many letters</param>
        /// <returns>encrypted string</returns>
        static public string Encrypt(string text, int shift)
        {
            ArgumentNullException.ThrowIfNull(text);
            return ShiftText(text, NormalizeShift(shift));
        }

        static public string Decrypt(string encryptedString, int shift)
        {
            ArgumentNullException.ThrowIfNull(encryptedString);
            int inverseShift = (_letters.Length - NormalizeShift(shift)) % _letters.Length;
            return ShiftText(encryptedString, inverseShift);
        }

        static private string ShiftText(string text, int normalizedShift)
        {
            char[] message = new char[text.Length];
            for (int i = 0; i < text.Length; i++)
            {
                char ch = text[i];
                if (ch >= 'a' && ch <= 'z')
                {
                    message[i] = _letters[MathMod((ch - 'a') + normalizedShift, _letters.Length)];
                }
                else if (ch >= 'A' && ch <= 'Z')
                {
                    message[i] = char.ToUpperInvariant(_letters[MathMod((ch - 'A') + normalizedShift, _letters.Length)]);
                }
                else
                {
                    message[i] = ch;
                }
            }
            return new string(message);
        }

        private static readonly double[] _englishFreq = {
            8.167, 1.492, 2.782, 4.253, 12.702, 2.228, 2.015, 6.094, 6.966,
            0.153, 0.772, 4.025, 2.406, 6.749, 7.507, 1.929, 0.095, 5.987,
            6.327, 9.056, 2.758, 0.978, 2.360, 0.150, 1.974, 0.074
        };

        /// <summary>Result returned by <see cref="Crack"/>.</summary>
        public readonly record struct CrackResult(int Shift, string Plaintext, double Score);

        /// <summary>
        /// Return all 26 decryption candidates indexed by decryption shift (0-25).
        /// </summary>
        static public string[] BruteForce(string ciphertext)
        {
            ArgumentNullException.ThrowIfNull(ciphertext);
            string[] candidates = new string[_letters.Length];
            for (int shift = 0; shift < _letters.Length; shift++)
            {
                candidates[shift] = Decrypt(ciphertext, shift);
            }
            return candidates;
        }

        /// <summary>
        /// Compute chi-squared distance from typical English letter frequencies.
        /// Lower scores indicate a closer match to English.
        /// </summary>
        static public double ChiSquaredScore(string text)
        {
            ArgumentNullException.ThrowIfNull(text);
            int[] counts = new int[_letters.Length];
            int total = 0;
            for (int i = 0; i < text.Length; i++)
            {
                char ch = text[i];
                if (ch >= 'a' && ch <= 'z')
                {
                    counts[ch - 'a']++;
                    total++;
                }
                else if (ch >= 'A' && ch <= 'Z')
                {
                    counts[ch - 'A']++;
                    total++;
                }
            }
            if (total == 0)
            {
                return double.PositiveInfinity;
            }
            double score = 0.0;
            for (int i = 0; i < _letters.Length; i++)
            {
                double expected = total * (_englishFreq[i] / 100.0);
                double diff = counts[i] - expected;
                score += (diff * diff) / expected;
            }
            return score;
        }

        /// <summary>
        /// Automatically recover the most likely Caesar decryption shift using chi-squared scoring.
        /// </summary>
        static public CrackResult Crack(string ciphertext)
        {
            ArgumentNullException.ThrowIfNull(ciphertext);
            string[] candidates = BruteForce(ciphertext);
            int bestShift = 0;
            double bestScore = ChiSquaredScore(candidates[0]);
            for (int shift = 1; shift < candidates.Length; shift++)
            {
                double score = ChiSquaredScore(candidates[shift]);
                if (score < bestScore)
                {
                    bestScore = score;
                    bestShift = shift;
                }
            }
            return new CrackResult(bestShift, candidates[bestShift], bestScore);
        }

        static int NormalizeShift(int shift)
        {
            int mod = shift % _letters.Length;
            return mod < 0 ? mod + _letters.Length : mod;
        }

        static int MathMod(int a, int b)
        {
            int mod = a % b;
            return mod < 0 ? mod + b : mod;
        }
    }
}
