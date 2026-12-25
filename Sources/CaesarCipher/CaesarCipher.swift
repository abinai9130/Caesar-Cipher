public struct CaesarCrackResult: Equatable {
    public let shift: Int
    public let plaintext: String
    public let score: Double

    public init(shift: Int, plaintext: String, score: Double) {
        self.shift = shift
        self.plaintext = plaintext
        self.score = score
    }
}

public extension String {
    private static func normalizeCaesarShift(_ n: Int) -> Int {
        let mod = n % 26
        return mod < 0 ? mod + 26 : mod
    }

    private func shiftAlphabet(by normalizedShift: Int) -> String {
        var out = ""
        out.reserveCapacity(self.count)

        for scalar in self.unicodeScalars {
            let value = Int(scalar.value)
            if value >= 65 && value <= 90 {
                let shifted = 65 + (value - 65 + normalizedShift) % 26
                if let newScalar = UnicodeScalar(shifted) {
                    out.unicodeScalars.append(newScalar)
                }
            } else if value >= 97 && value <= 122 {
                let shifted = 97 + (value - 97 + normalizedShift) % 26
                if let newScalar = UnicodeScalar(shifted) {
                    out.unicodeScalars.append(newScalar)
                }
            } else {
                out.unicodeScalars.append(scalar)
            }
        }
        return out
    }

    func caesarEncrypt(_ n: Int) -> String {
        return shiftAlphabet(by: String.normalizeCaesarShift(n))
    }

    func caesarDecrypt(_ n: Int) -> String {
        let inverse = (26 - String.normalizeCaesarShift(n)) % 26
        return shiftAlphabet(by: inverse)
    }

    func caesarROT13() -> String {
        return caesarEncrypt(13)
    }

    func caesarBruteForce() -> [String] {
        return (0..<26).map { self.caesarDecrypt($0) }
    }

    func caesarChiSquaredScore() -> Double {
        let englishFreq: [Double] = [
            8.167, 1.492, 2.782, 4.253, 12.702, 2.228, 2.015, 6.094, 6.966,
            0.153, 0.772, 4.025, 2.406, 6.749, 7.507, 1.929, 0.095, 5.987,
            6.327, 9.056, 2.758, 0.978, 2.360, 0.150, 1.974, 0.074
        ]
        var counts = Array(repeating: 0, count: 26)
        var total = 0
        for scalar in self.unicodeScalars {
            let value = Int(scalar.value)
            if value >= 65 && value <= 90 {
                counts[value - 65] += 1
                total += 1
            } else if value >= 97 && value <= 122 {
                counts[value - 97] += 1
                total += 1
            }
        }
        if total == 0 {
            return .infinity
        }
        var score = 0.0
        for i in 0..<26 {
            let expected = Double(total) * (englishFreq[i] / 100.0)
            let diff = Double(counts[i]) - expected
            score += (diff * diff) / expected
        }
        return score
    }

    func caesarCrack() -> CaesarCrackResult {
        let candidates = self.caesarBruteForce()
        var bestShift = 0
        var bestScore = candidates[0].caesarChiSquaredScore()
        for shift in 1..<26 {
            let score = candidates[shift].caesarChiSquaredScore()
            if score < bestScore {
                bestScore = score
                bestShift = shift
            }
        }
        return CaesarCrackResult(shift: bestShift, plaintext: candidates[bestShift], score: bestScore)
    }
}
