#ifndef MESSAGE_H
#define MESSAGE_H
#include <iostream>
#include <string>
#include <vector>

struct CrackResult {
    int shift;
    std::string plaintext;
    double score;
};

class message
{
    public:
        void encrypt(std::string messageToEncrypt, int setShift);
        std::string decrypt() const;
        static std::string shiftText(const std::string& text, int shift);
        static std::vector<std::string> bruteForce(const std::string& ciphertext);
        static double chiSquaredScore(const std::string& text);
        static CrackResult crack(const std::string& ciphertext);

    private:
        std::string stre;
        int setShift = 0;
};

#endif // MESSAGE_H
