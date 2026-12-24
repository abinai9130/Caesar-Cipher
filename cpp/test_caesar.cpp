#include <cassert>
#include <climits>
#include <cmath>
#include <iostream>
#include "message.h"

int main() {
    assert(message::shiftText("Hello World! 123", 4) == "Lipps Asvph! 123");
    assert(message::shiftText("Lipps Asvph! 123", -4) == "Hello World! 123");
    assert(message::shiftText("ZATTACKZ", 4) == "DEXXEGOD");
    assert(message::shiftText("DEXXEGOD", -4) == "ZATTACKZ");
    assert(message::shiftText("attack", -4) == "wppwyg");
    assert(message::shiftText("message", 98) == "gymmuay");
    assert(message::shiftText("gymmuay", -98) == "message");
    assert(message::shiftText("", 4) == "");

    // Repeated encrypt/decrypt calls must not accumulate state and decrypt() returns text
    message m;
    m.encrypt("zattackz", 4);
    assert(m.decrypt() == "zattackz");
    m.encrypt("Hello!", INT_MIN);
    assert(m.decrypt() == "Hello!");
    m.encrypt("Hello!", INT_MAX);
    assert(m.decrypt() == "Hello!");

    // Round-trip extreme shifts directly via shiftText
    assert(message::shiftText(message::shiftText("Hello!", INT_MIN), (26 - ((INT_MIN % 26 + 26) % 26)) % 26) == "Hello!");
    assert(message::shiftText(message::shiftText("Hello!", INT_MAX), (26 - (INT_MAX % 26)) % 26) == "Hello!");

    // bruteForce & chi-squared crack
    auto candidates = message::bruteForce("gymmuay");
    assert(candidates.size() == 26);
    assert(candidates[0] == "gymmuay");
    assert(candidates[20] == "message");
    assert(std::isinf(message::chiSquaredScore("12345 !!!")));

    const std::string plaintext =
        "This is a secret message through Caesar cipher. Don't forget to compare "
        "the observed letter frequencies against typical English to watch the chi-squared score drop!";
    const std::string ciphertext = message::shiftText(plaintext, 3);
    CrackResult cracked = message::crack(ciphertext);
    assert(cracked.shift == 3);
    assert(cracked.plaintext == plaintext);
    assert(cracked.score < message::chiSquaredScore(ciphertext));

    std::cout << "All C++ tests passed." << std::endl;
    return 0;
}
