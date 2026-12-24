#include "message.h"
#include <array>
#include <limits>

namespace {
constexpr std::array<double, 26> kEnglishFreq = {
    8.167, 1.492, 2.782, 4.253, 12.702, 2.228, 2.015, 6.094, 6.966,
    0.153, 0.772, 4.025, 2.406, 6.749, 7.507, 1.929, 0.095, 5.987,
    6.327, 9.056, 2.758, 0.978, 2.360, 0.150, 1.974, 0.074
};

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

std::string message::decrypt() const {
    int inverseShift = (26 - setShift) % 26;
    std::string decrypted = shiftText(stre, inverseShift);
    std::cout << "Decrypted to: " << decrypted << std::endl;
    return decrypted;
}

std::vector<std::string> message::bruteForce(const std::string& ciphertext) {
    std::vector<std::string> candidates;
    candidates.reserve(26);
    for (int shift = 0; shift < 26; ++shift) {
        int inverseShift = (26 - shift) % 26;
        candidates.push_back(shiftText(ciphertext, inverseShift));
    }
    return candidates;
}

double message::chiSquaredScore(const std::string& text) {
    std::array<int, 26> counts{};
    int total = 0;
    for (unsigned char ch : text) {
        if (ch >= 'a' && ch <= 'z') {
            ++counts[ch - 'a'];
            ++total;
        } else if (ch >= 'A' && ch <= 'Z') {
            ++counts[ch - 'A'];
            ++total;
        }
    }
    if (total == 0) {
        return std::numeric_limits<double>::infinity();
    }
    double score = 0.0;
    for (size_t i = 0; i < 26; ++i) {
        double expected = static_cast<double>(total) * (kEnglishFreq[i] / 100.0);
        double diff = static_cast<double>(counts[i]) - expected;
        score += (diff * diff) / expected;
    }
    return score;
}

CrackResult message::crack(const std::string& ciphertext) {
    auto candidates = bruteForce(ciphertext);
    int bestShift = 0;
    double bestScore = chiSquaredScore(candidates[0]);
    for (int shift = 1; shift < 26; ++shift) {
        double score = chiSquaredScore(candidates[shift]);
        if (score < bestScore) {
            bestScore = score;
            bestShift = shift;
        }
    }
    return CrackResult{bestShift, candidates[bestShift], bestScore};
}
