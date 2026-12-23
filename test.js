const assert = require("assert");
const path = require("path");

const { encrypt, decrypt } = require(path.join(__dirname, "js", "lib.js"));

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

console.log("All JS tests passed.");
