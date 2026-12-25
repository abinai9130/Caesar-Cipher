#ifndef CAESAR_H
#define CAESAR_H

#include <stddef.h>

typedef struct {
    int shift;
    double score;
} CaesarCrackResult;

int caesar_normalize_shift(int shift);
void caesar_shift(const char *input, char *output, int shift);
void caesar_encrypt(const char *input, char *output, int shift);
void caesar_decrypt(const char *input, char *output, int shift);
void caesar_rot13(const char *input, char *output);
double caesar_chi_squared(const char *text);
CaesarCrackResult caesar_crack(const char *ciphertext, char *output);

#endif /* CAESAR_H */
