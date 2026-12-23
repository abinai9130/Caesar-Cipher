public class CaesarCipherTest {
    private static void assertEquals(String actual, String expected, String label) {
        if (!actual.equals(expected)) {
            throw new AssertionError(label + ": expected \"" + expected + "\", got \"" + actual + "\"");
        }
    }

    private static void assertThrowsNull(Runnable action, String label) {
        try {
            action.run();
            throw new AssertionError(label + ": expected NullPointerException");
        } catch (NullPointerException expected) {
            // ok
        }
    }

    public static void main(String[] args) {
        assertEquals(CaesarCipher.encrypt("Hello World! 123", 4), "Lipps Asvph! 123", "encrypt");
        assertEquals(CaesarCipher.decrypt("Lipps Asvph! 123", 4), "Hello World! 123", "decrypt");
        assertEquals(CaesarCipher.encrypt("ZATTACKZ", 4), "DEXXEGOD", "wrap");
        assertEquals(CaesarCipher.decrypt("DEXXEGOD", 4), "ZATTACKZ", "unwrap");
        assertEquals(CaesarCipher.encrypt("attack", -4), "wppwyg", "negative shift");
        assertEquals(CaesarCipher.decrypt("wppwyg", -4), "attack", "negative decrypt");
        assertEquals(CaesarCipher.encrypt("message", 98), "gymmuay", "shift > 26");
        assertEquals(CaesarCipher.decrypt("gymmuay", 98), "message", "decrypt > 26");

        String twoKeys = CaesarCipher.encryptTwoKeys("Hello World!", 4, 17);
        assertEquals(twoKeys, CaesarCipher.encryptTwoKeys("Hello World!", 30, -9), "two-key normalize");
        assertEquals(CaesarCipher.decryptTwoKeys(twoKeys, 4, 17), "Hello World!", "two-key round-trip");

        assertEquals(
            CaesarCipher.decrypt(CaesarCipher.encrypt("Hello!", Integer.MIN_VALUE), Integer.MIN_VALUE),
            "Hello!",
            "Integer.MIN_VALUE round-trip"
        );
        assertEquals(
            CaesarCipher.decrypt(CaesarCipher.encrypt("Hello!", Integer.MAX_VALUE), Integer.MAX_VALUE),
            "Hello!",
            "Integer.MAX_VALUE round-trip"
        );

        assertThrowsNull(() -> CaesarCipher.encrypt(null, 4), "encrypt null");
        assertThrowsNull(() -> CaesarCipher.decrypt(null, 4), "decrypt null");
        assertThrowsNull(() -> CaesarCipher.encryptTwoKeys(null, 4, 17), "encryptTwoKeys null");
        assertThrowsNull(() -> CaesarCipher.decryptTwoKeys(null, 4, 17), "decryptTwoKeys null");

        System.out.println("All Java tests passed.");
    }
}
