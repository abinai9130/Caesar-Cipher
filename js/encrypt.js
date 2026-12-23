function normalizeShift(shift) {
	const mod = shift % 26;
	return mod < 0 ? mod + 26 : mod;
}

function encrypt(text, shift) {
	const normalized = normalizeShift(shift);
	let result = "";

	for (let i = 0; i < text.length; i++) {
		const code = text.charCodeAt(i);
		if (code >= 65 && code <= 90) {
			result += String.fromCharCode(65 + ((code - 65 + normalized) % 26));
		} else if (code >= 97 && code <= 122) {
			result += String.fromCharCode(97 + ((code - 97 + normalized) % 26));
		} else {
			result += text[i];
		}
	}

	return result;
}

module.exports = encrypt;
