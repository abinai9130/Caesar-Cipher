#include "caesar.h"
#include <assert.h>
#include <limits.h>
#include <math.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    char buf[256];
    char buf2[256];

    caesar_encrypt("Hello World! 123", buf, 4);
    assert(strcmp(buf, "Lipps Asvph! 123") == 0);
    caesar_decrypt(buf, buf2, 4);
    assert(strcmp(buf2, "Hello World! 123") == 0);

    caesar_encrypt("ZATTACKZ", buf, 4);
    assert(strcmp(buf, "DEXXEGOD") == 0);
    caesar_decrypt(buf, buf2, 4);
    assert(strcmp(buf2, "ZATTACKZ") == 0);

    caesar_encrypt("attack", buf, -4);
    assert(strcmp(buf, "wppwyg") == 0);
    caesar_decrypt(buf, buf2, -4);
    assert(strcmp(buf2, "attack") == 0);

    caesar_encrypt("message", buf, 98);
    assert(strcmp(buf, "gymmuay") == 0);
    caesar_decrypt(buf, buf2, 98);
    assert(strcmp(buf2, "message") == 0);

    caesar_rot13("Hello, Caesar 2026!", buf);
    assert(strcmp(buf, "Uryyb, Pnrfne 2026!") == 0);
    caesar_rot13(buf, buf2);
    assert(strcmp(buf2, "Hello, Caesar 2026!") == 0);

    /* Extreme integer shifts (no UB / overflow) */
    caesar_encrypt("Hello!", buf, INT_MIN);
    caesar_decrypt(buf, buf2, INT_MIN);
    assert(strcmp(buf2, "Hello!") == 0);
    caesar_encrypt("Hello!", buf, INT_MAX);
    caesar_decrypt(buf, buf2, INT_MAX);
    assert(strcmp(buf2, "Hello!") == 0);

    assert(isinf(caesar_chi_squared("12345 !!!")));

    const char *plaintext =
        "This is a secret message through Caesar cipher. Don't forget to compare "
        "the observed letter frequencies against typical English to watch the chi-squared score drop!";
    caesar_encrypt(plaintext, buf, 3);
    CaesarCrackResult cracked = caesar_crack(buf, buf2);
    assert(cracked.shift == 3);
    assert(strcmp(buf2, plaintext) == 0);

    puts("All C tests passed.");
    return 0;
}
