import Foundation

// Run together with swift/lib.swift:
//   cat swift/lib.swift test.swift | swift -

#if os(Linux) || os(FreeBSD)
    import Glibc
#else
    import Darwin
#endif

func assertEqual(_ actual: String, _ expected: String, _ label: String) {
    if actual == expected {
        print("PASS: \(label)")
    } else {
        print("FAIL: \(label) — expected \"\(expected)\", got \"\(actual)\"")
        exit(1)
    }
}

func test() -> Int {
    assertEqual("Hello World!".encrypt(4), "Lipps Asvph!", "Encrypt preserves case and punctuation")
    assertEqual("Lipps Asvph!".decrypt(4), "Hello World!", "Decrypt restores original text")
    assertEqual("ZATTACKZ".encrypt(4), "DEXXEGOD", "Encrypt wraps Z -> D")
    assertEqual("DEXXEGOD".decrypt(4), "ZATTACKZ", "Decrypt wraps D -> Z")
    assertEqual("attack".encrypt(-4), "wppwyg", "Encrypt handles negative shift")
    assertEqual("wppwyg".decrypt(-4), "attack", "Decrypt handles negative shift")
    assertEqual("message".encrypt(98), "gymmuay", "Encrypt handles shift > 26")
    assertEqual("gymmuay".decrypt(98), "message", "Decrypt handles shift > 26")
    assertEqual("Hello".encrypt(Int.min), "Hello".decrypt(Int.min).encrypt(Int.min).encrypt(Int.min), "Handles Int.min safely")
    assertEqual("Hello".decrypt(Int.min).encrypt(Int.min), "Hello", "Round-trips Int.min safely")
    print("Tests are done.")
    return 0
}

let exec = test()
