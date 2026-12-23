const decrypt = require("./decrypt");

/**
 * Try all 26 decryption shifts (0-25) and return [{ shift, plaintext }].
 */
function bruteforce(ciphertext) {
	const results = [];
	for (let shift = 0; shift < 26; shift++) {
		results.push({
			shift,
			plaintext: decrypt(ciphertext, shift),
		});
	}
	return results;
}

module.exports = bruteforce;
