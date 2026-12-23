#include <cassert>
#include <climits>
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

    // Repeated encrypt/decrypt calls must not accumulate state
    message m;
    m.encrypt("zattackz", 4);
    m.decrypt();
    m.encrypt("Hello!", INT_MIN);
    m.decrypt();
    m.encrypt("Hello!", INT_MAX);
    m.decrypt();

    // Round-trip extreme shifts directly via shiftText
    assert(message::shiftText(message::shiftText("Hello!", INT_MIN), (26 - ((INT_MIN % 26 + 26) % 26)) % 26) == "Hello!");
    assert(message::shiftText(message::shiftText("Hello!", INT_MAX), (26 - (INT_MAX % 26)) % 26) == "Hello!");

    std::cout << "All C++ tests passed." << std::endl;
    return 0;
}
