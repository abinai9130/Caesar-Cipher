const assert = require("assert");
const path = require("path");

const {
	encrypt,
	decrypt,
	bruteforce,
	crack,
	rankCandidates,
	chiSquaredScore,
} = require(path.join(__dirname, "js", "lib.js"));

// Encryption
assert.strictEqual(encrypt("Hello World!", 4), "Lipps Asvph!");
assert.strictEqual(encrypt("ZATTACKZ", 4), "DEXXEGOD");
assert.strictEqual(encrypt("attack", -4), "wppwyg");
assert.strictEqual(encrypt("message", 98), "gymmuay");
assert.strictEqual(encrypt("abc 123!", 0), "abc 123!");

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

console.log("All JS tests passed.");
