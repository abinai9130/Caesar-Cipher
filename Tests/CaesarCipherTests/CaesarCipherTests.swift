import XCTest
@testable import CaesarCipher

final class CaesarCipherTests: XCTestCase {
    func testEncryptDecryptAndWrap() {
        XCTAssertEqual("Hello World! 123".caesarEncrypt(4), "Lipps Asvph! 123")
        XCTAssertEqual("Lipps Asvph! 123".caesarDecrypt(4), "Hello World! 123")
        XCTAssertEqual("ZATTACKZ".caesarEncrypt(4), "DEXXEGOD")
        XCTAssertEqual("DEXXEGOD".caesarDecrypt(4), "ZATTACKZ")
    }

    func testNegativeLargeAndExtremeShifts() {
        XCTAssertEqual("attack".caesarEncrypt(-4), "wppwyg")
        XCTAssertEqual("wppwyg".caesarDecrypt(-4), "attack")
        XCTAssertEqual("message".caesarEncrypt(98), "gymmuay")
        XCTAssertEqual("gymmuay".caesarDecrypt(98), "message")
        XCTAssertEqual("Hello".caesarDecrypt(Int.min).caesarEncrypt(Int.min), "Hello")
        XCTAssertEqual("Hello".caesarDecrypt(Int.max).caesarEncrypt(Int.max), "Hello")
    }

    func testROT13BruteForceAndCrack() {
        XCTAssertEqual("Hello, Caesar 2026!".caesarROT13().caesarROT13(), "Hello, Caesar 2026!")
        let candidates = "gymmuay".caesarBruteForce()
        XCTAssertEqual(candidates.count, 26)
        XCTAssertEqual(candidates[20], "message")
        XCTAssertTrue("12345 !!!".caesarChiSquaredScore().isInfinite)

        let sample = "This is a secret message through Caesar cipher. Don't forget to compare the observed letter frequencies against typical English to watch the chi-squared score drop!"
        let cracked = sample.caesarEncrypt(3).caesarCrack()
        XCTAssertEqual(cracked.shift, 3)
        XCTAssertEqual(cracked.plaintext, sample)
    }
}
