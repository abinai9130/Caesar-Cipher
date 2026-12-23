/*********************************
 *
 * Use: "Hello World!".encrypt(4)
 * => "Lipps Asvph!"
 *      "Lipps Asvph!".decrypt(4)
 * => "Hello World!"
 *
 *********************************/
extension String {
    private static func normalizeShift(_ n: Int) -> Int {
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

    func encrypt(_ n: Int) -> String {
        return shiftAlphabet(by: String.normalizeShift(n))
    }

    func decrypt(_ n: Int) -> String {
        let inverse = (26 - String.normalizeShift(n)) % 26
        return shiftAlphabet(by: inverse)
    }
}
