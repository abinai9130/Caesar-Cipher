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

    let candidates = "gymmuay".bruteForce()
    assertEqual(candidates.count == 26 ? candidates[20] : "", "message", "bruteForce recovers shift 20")
    assertEqual("12345 !!!".chiSquaredScore().isInfinite ? "inf" : "finite", "inf", "Non-letter chi^2 is infinity")

    let sample = "This is a secret message through Caesar cipher. Don't forget to compare the observed letter frequencies against typical English to watch the chi-squared score drop!"
    let cracked = sample.encrypt(3).crack()
    assertEqual(cracked.shift == 3 ? cracked.plaintext : "shift=\(cracked.shift)", sample, "crack recovers shift 3")

    print("Tests are done.")
    return 0
}

let exec = test()
