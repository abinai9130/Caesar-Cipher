import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Objects;
import java.util.Scanner;

public class CaesarCipher {
    private static final String ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";

    private static int normalizeKey(int key) {
        int mod = key % 26;
        return mod < 0 ? mod + 26 : mod;
    }

    private static char shiftChar(char currChar, String shiftedAlphabet) {
        if (currChar >= 'A' && currChar <= 'Z') {
            return shiftedAlphabet.charAt(currChar - 'A');
        } else if (currChar >= 'a' && currChar <= 'z') {
            return Character.toLowerCase(shiftedAlphabet.charAt(currChar - 'a'));
        }
        return currChar;
    }

    public static String encrypt(String input, int key) {
        Objects.requireNonNull(input, "input must not be null");
        int normalizedKey = normalizeKey(key);
        String shiftedAlphabet = ALPHABET.substring(normalizedKey) + ALPHABET.substring(0, normalizedKey);
        StringBuilder encrypted = new StringBuilder(input.length());

        for (int i = 0; i < input.length(); i++) {
            encrypted.append(shiftChar(input.charAt(i), shiftedAlphabet));
        }
        return encrypted.toString();
    }

    public static String decrypt(String input, int key) {
        Objects.requireNonNull(input, "input must not be null");
        int inverseKey = (26 - normalizeKey(key)) % 26;
        return encrypt(input, inverseKey);
    }

    public static String encryptTwoKeys(String input, int key1, int key2) {
        Objects.requireNonNull(input, "input must not be null");
        int k1 = normalizeKey(key1);
        int k2 = normalizeKey(key2);
        String shiftedAlphabet1 = ALPHABET.substring(k1) + ALPHABET.substring(0, k1);
        String shiftedAlphabet2 = ALPHABET.substring(k2) + ALPHABET.substring(0, k2);
        StringBuilder encrypted = new StringBuilder(input.length());

        for (int i = 0; i < input.length(); i++) {
            String shiftedAlphabet = (i % 2 == 0) ? shiftedAlphabet1 : shiftedAlphabet2;
            encrypted.append(shiftChar(input.charAt(i), shiftedAlphabet));
        }
        return encrypted.toString();
    }

    public static String decryptTwoKeys(String input, int key1, int key2) {
        Objects.requireNonNull(input, "input must not be null");
        int inverseKey1 = (26 - normalizeKey(key1)) % 26;
        int inverseKey2 = (26 - normalizeKey(key2)) % 26;
        return encryptTwoKeys(input, inverseKey1, inverseKey2);
    }

    private static final double[] ENGLISH_FREQ = {
        8.167, 1.492, 2.782, 4.253, 12.702, 2.228, 2.015, 6.094, 6.966,
        0.153, 0.772, 4.025, 2.406, 6.749, 7.507, 1.929, 0.095, 5.987,
        6.327, 9.056, 2.758, 0.978, 2.360, 0.150, 1.974, 0.074
    };

    public record CrackResult(int shift, String plaintext, double score) {}

    public static String[] bruteForce(String ciphertext) {
        Objects.requireNonNull(ciphertext, "ciphertext must not be null");
        String[] candidates = new String[26];
        for (int shift = 0; shift < 26; shift++) {
            candidates[shift] = decrypt(ciphertext, shift);
        }
        return candidates;
    }

    public static double chiSquaredScore(String text) {
        Objects.requireNonNull(text, "text must not be null");
        int[] counts = new int[26];
        int total = 0;
        for (int i = 0; i < text.length(); i++) {
            char ch = text.charAt(i);
            if (ch >= 'a' && ch <= 'z') {
                counts[ch - 'a']++;
                total++;
            } else if (ch >= 'A' && ch <= 'Z') {
                counts[ch - 'A']++;
                total++;
            }
        }
        if (total == 0) {
            return Double.POSITIVE_INFINITY;
        }
        double score = 0.0;
        for (int i = 0; i < 26; i++) {
            double expected = total * (ENGLISH_FREQ[i] / 100.0);
            double diff = counts[i] - expected;
            score += (diff * diff) / expected;
        }
        return score;
    }

    public static CrackResult crack(String ciphertext) {
        Objects.requireNonNull(ciphertext, "ciphertext must not be null");
        String[] candidates = bruteForce(ciphertext);
        int bestShift = 0;
        double bestScore = chiSquaredScore(candidates[0]);
        for (int shift = 1; shift < 26; shift++) {
            double score = chiSquaredScore(candidates[shift]);
            if (score < bestScore) {
                bestScore = score;
                bestShift = shift;
            }
        }
        return new CrackResult(bestShift, candidates[bestShift], bestScore);
    }

    public static void main(String[] args) throws IOException {
        Scanner sc = new Scanner(System.in);
        System.out.println("Enter a key: ");
        int key1 = sc.nextInt();
        System.out.println("Enter a second key: ");
        int key2 = sc.nextInt();

        String message;
        if (args.length > 0) {
            message = Files.readString(Path.of(args[0]));
        } else {
            sc.nextLine(); // consume trailing newline
            System.out.println("Enter a message (or pass a file path as the first argument): ");
            message = sc.hasNextLine() ? sc.nextLine() : "";
        }
        sc.close();

        String encrypted = encrypt(message, key1);
        System.out.println(encrypted);

        String decrypted = decrypt(encrypted, key1);
        System.out.println(decrypted);

        String encryptedTwoKeys = encryptTwoKeys(message, key1, key2);
        System.out.println(encryptedTwoKeys);

        String decryptedTwoKeys = decryptTwoKeys(encryptedTwoKeys, key1, key2);
        System.out.println(decryptedTwoKeys);
    }
}
