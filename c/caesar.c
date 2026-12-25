#include "caesar.h"
#include <math.h>
#include <stdlib.h>
#include <string.h>

static const double ENGLISH_FREQ[26] = {
    8.167, 1.492, 2.782, 4.253, 12.702, 2.228, 2.015, 6.094, 6.966,
    0.153, 0.772, 4.025, 2.406, 6.749, 7.507, 1.929, 0.095, 5.987,
    6.327, 9.056, 2.758, 0.978, 2.360, 0.150, 1.974, 0.074
};

int caesar_normalize_shift(int shift) {
    int mod = shift % 26;
    return mod < 0 ? mod + 26 : mod;
}

void caesar_shift(const char *input, char *output, int shift) {
    int s = caesar_normalize_shift(shift);
    size_t i = 0;
    while (input[i] != '\0') {
        unsigned char ch = (unsigned char)input[i];
        if (ch >= 'a' && ch <= 'z') {
            output[i] = (char)('a' + (ch - 'a' + s) % 26);
        } else if (ch >= 'A' && ch <= 'Z') {
            output[i] = (char)('A' + (ch - 'A' + s) % 26);
        } else {
            output[i] = (char)ch;
        }
        i++;
    }
    output[i] = '\0';
}

void caesar_encrypt(const char *input, char *output, int shift) {
    caesar_shift(input, output, caesar_normalize_shift(shift));
}

void caesar_decrypt(const char *input, char *output, int shift) {
    int inverse = (26 - caesar_normalize_shift(shift)) % 26;
    caesar_shift(input, output, inverse);
}

void caesar_rot13(const char *input, char *output) {
    caesar_shift(input, output, 13);
}

double caesar_chi_squared(const char *text) {
    int counts[26] = {0};
    int total = 0;
    for (size_t i = 0; text[i] != '\0'; i++) {
        unsigned char ch = (unsigned char)text[i];
        if (ch >= 'a' && ch <= 'z') {
            counts[ch - 'a']++;
            total++;
        } else if (ch >= 'A' && ch <= 'Z') {
            counts[ch - 'A']++;
            total++;
        }
    }
    if (total == 0) {
        return INFINITY;
    }
    double score = 0.0;
    for (int i = 0; i < 26; i++) {
        double expected = (double)total * (ENGLISH_FREQ[i] / 100.0);
        double diff = (double)counts[i] - expected;
        score += (diff * diff) / expected;
    }
    return score;
}

CaesarCrackResult caesar_crack(const char *ciphertext, char *output) {
    size_t len = strlen(ciphertext);
    char *candidate = (char *)malloc(len + 1);
    CaesarCrackResult best = {0, INFINITY};

    if (candidate == NULL) {
        output[0] = '\0';
        return best;
    }

    for (int shift = 0; shift < 26; shift++) {
        caesar_decrypt(ciphertext, candidate, shift);
        double score = caesar_chi_squared(candidate);
        if (shift == 0 || score < best.score) {
            best.shift = shift;
            best.score = score;
            memcpy(output, candidate, len + 1);
        }
    }

    free(candidate);
    return best;
}
