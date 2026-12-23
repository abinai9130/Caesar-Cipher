import resources.*;
import java.util.*;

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
        int normalizedKey = normalizeKey(key);
        String shiftedAlphabet = ALPHABET.substring(normalizedKey) + ALPHABET.substring(0, normalizedKey);
        StringBuilder encrypted = new StringBuilder(input.length());

        for (int i = 0; i < input.length(); i++) {
            encrypted.append(shiftChar(input.charAt(i), shiftedAlphabet));
        }
        return encrypted.toString();
    }

    public static String decrypt(String input, int key) {
        int inverseKey = (26 - normalizeKey(key)) % 26;
        return encrypt(input, inverseKey);
    }

    public static String encryptTwoKeys(String input, int key1, int key2) {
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
        int inverseKey1 = (26 - normalizeKey(key1)) % 26;
        int inverseKey2 = (26 - normalizeKey(key2)) % 26;
        return encryptTwoKeys(input, inverseKey1, inverseKey2);
    }

    public static void main(String[] args) {
        // Get the keys from the user
        Scanner sc = new Scanner(System.in);
        System.out.println("Enter a key: ");
        int key1 = sc.nextInt();
        System.out.println("Enter a second key: ");
        int key2 = sc.nextInt();

        String message;
        if (args.length > 0) {
            FileResource fr = new FileResource(args[0]);
            message = fr.asString();
        } else {
            sc.nextLine(); // consume trailing newline
            System.out.println("Enter a message (or pass a file path as the first argument): ");
            message = sc.hasNextLine() ? sc.nextLine() : "";
        }
        sc.close();

        // Encrypt the message
        String encrypted = encrypt(message, key1);
        System.out.println(encrypted);

        // Decrypt the message
        String decrypted = decrypt(encrypted, key1);
        System.out.println(decrypted);

        // Encrypt the message with two keys
        String encryptedTwoKeys = encryptTwoKeys(message, key1, key2);
        System.out.println(encryptedTwoKeys);

        // Decrypt the message with two keys
        String decryptedTwoKeys = decryptTwoKeys(encryptedTwoKeys, key1, key2);
        System.out.println(decryptedTwoKeys);
    }
}
