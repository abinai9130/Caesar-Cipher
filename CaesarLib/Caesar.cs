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
