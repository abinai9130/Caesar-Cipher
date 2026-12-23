#include "message.h"

namespace {
int normalizeShift(int shift) {
    int normalized = shift % 26;
    if (normalized < 0) {
        normalized += 26;
    }
    return normalized;
}
} // namespace

std::string message::shiftText(const std::string& text, int shift) {
    int s = normalizeShift(shift);
    std::string result;
    result.reserve(text.size());

    for (unsigned char ch : text) {
        if (ch >= 'a' && ch <= 'z') {
            result.push_back(static_cast<char>('a' + (ch - 'a' + s) % 26));
        } else if (ch >= 'A' && ch <= 'Z') {
            result.push_back(static_cast<char>('A' + (ch - 'A' + s) % 26));
        } else {
            result.push_back(static_cast<char>(ch));
        }
    }
    return result;
}

void message::encrypt(std::string messageToEncrypt, int setShift) {
    this->setShift = normalizeShift(setShift);
    stre = shiftText(messageToEncrypt, this->setShift);
    std::cout << "Encrypted to: " << stre << std::endl;
}

void message::decrypt() const {
    int inverseShift = (26 - setShift) % 26;
    std::string decrypted = shiftText(stre, inverseShift);
    std::cout << "Decrypted to: " << decrypted << std::endl;
}
