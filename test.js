const assert = require("assert");
const fs = require("fs");
const path = require("path");

const {
	encrypt,
	decrypt,
	rot13,
	bruteforce,
	crack,
	rankCandidates,
	chiSquaredScore,
	vigenere,
	affine,
} = require(path.join(__dirname, "js", "lib.js"));

// Shared cross-language test vectors
const vectors = JSON.parse(fs.readFileSync(path.join(__dirname, "test_vectors.json"), "utf8"));
for (const c of vectors.cipher_cases) {
	assert.strictEqual(encrypt(c.plaintext, c.shift), c.ciphertext, `encrypt vector: ${c.name}`);
	assert.strictEqual(decrypt(c.ciphertext, c.shift), c.plaintext, `decrypt vector: ${c.name}`);
}
for (const c of vectors.crack_cases) {
	const result = crack(c.ciphertext);
	assert.strictEqual(result.shift, c.shift, `crack shift vector: ${c.name}`);
	assert.strictEqual(result.plaintext, c.plaintext, `crack plaintext vector: ${c.name}`);
}

// Encryption
assert.strictEqual(encrypt("Hello World!", 4), "Lipps Asvph!");
assert.strictEqual(encrypt("ZATTACKZ", 4), "DEXXEGOD");
assert.strictEqual(encrypt("attack", -4), "wppwyg");
assert.strictEqual(encrypt("message", 98), "gymmuay");
assert.strictEqual(encrypt("abc 123!", 0), "abc 123!");
assert.strictEqual(rot13("Hello, Caesar 2026!"), "Uryyb, Pnrfne 2026!");
assert.strictEqual(rot13(rot13("Hello, Caesar 2026!")), "Hello, Caesar 2026!");

// Decryption
assert.strictEqual(decrypt("Lipps Asvph!", 4), "Hello World!");
assert.strictEqual(decrypt("DEXXEGOD", 4), "ZATTACKZ");
assert.strictEqual(decrypt("wppwyg", -4), "attack");
assert.strictEqual(decrypt("gymmuay", 98), "message");
assert.strictEqual(decrypt(encrypt("attack", 4), 4), "attack");

// Large shifts and round-trip
assert.strictEqual(decrypt(encrypt("Hello, Caesar 2026!", 1_000_000), 1_000_000), "Hello, Caesar 2026!");

// Bruteforce
const candidates = bruteforce("gymmuay");
assert.strictEqual(candidates.length, 26);
assert.strictEqual(candidates[0].plaintext, "gymmuay");
assert.strictEqual(candidates[20].plaintext, "message");

// Frequency-analysis cracker
const sample =
	"The Caesar cipher is a substitution cipher where each letter " +
	"is replaced by a letter some fixed number of positions down the alphabet.";
const shifted = encrypt(sample, 11);
assert.ok(chiSquaredScore(sample) < chiSquaredScore(shifted));
assert.strictEqual(chiSquaredScore("12345 !!!"), Infinity);

const cracked = crack(shifted);
assert.strictEqual(cracked.shift, 11);
assert.strictEqual(cracked.plaintext, sample);

const ranked = rankCandidates(shifted);
assert.strictEqual(ranked.length, 26);
assert.ok(ranked[0].score <= ranked[1].score);

// Vigenere
assert.strictEqual(vigenere.encrypt("Attack at dawn! 123", "LEMON"), "Lxfopv ef rnhr! 123");
assert.strictEqual(vigenere.decrypt("Lxfopv ef rnhr! 123", "LEMON"), "Attack at dawn! 123");
const vigPlain =
	"Frequency analysis works against a Caesar cipher because every letter is shifted " +
	"by the same amount. A Vigenere cipher hides those letter frequencies using a " +
	"repeating keyword, making it harder to break. However, once you estimate the key " +
	"length with the Index of Coincidence, each column becomes a simple Caesar cipher " +
	"that chi-squared scoring can solve automatically.";
const vigRes = vigenere.crackVigenere(vigenere.encrypt(vigPlain, "LEMON"), null, 12);
assert.strictEqual(vigRes.key, "lemon");
assert.strictEqual(vigRes.plaintext, vigPlain);

// Affine
assert.strictEqual(affine.VALID_A.length, 12);
assert.strictEqual(affine.modInverse(5, 26), 21);
assert.throws(() => affine.modInverse(2, 26));
assert.strictEqual(affine.encrypt("Hello World!", 5, 8), "Rclla Oaplx!");
assert.strictEqual(affine.decrypt("Rclla Oaplx!", 5, 8), "Hello World!");
const affPlain =
	"The Affine cipher multiplies each letter index by a coprime key and adds a shift " +
	"modulo twenty-six. Because only three hundred twelve valid key pairs exist, " +
	"chi-squared frequency analysis breaks it immediately.";
const affRes = affine.crackAffine(affine.encrypt(affPlain, 7, 15));
assert.strictEqual(affRes.a, 7);
assert.strictEqual(affRes.b, 15);
assert.strictEqual(affRes.plaintext, affPlain);

console.log("All JS tests passed.");
