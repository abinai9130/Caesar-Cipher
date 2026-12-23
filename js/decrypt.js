const encrypt = require("./encrypt");

function decrypt(text, shift) {
	const normalized = ((shift % 26) + 26) % 26;
	return encrypt(text, (26 - normalized) % 26);
}

module.exports = decrypt;
