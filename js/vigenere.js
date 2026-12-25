const { ENGLISH_FREQ, chiSquaredScore, crack } = require("./crack");

const LETTERS_LOWER = "abcdefghijklmnopqrstuvwxyz";
const ENGLISH_IOC = 0.0667;

function extractKeyShifts(key) {
	if (typeof key !== "string") {
		throw new TypeError("Key must be a string.");
	}
	const shifts = [];
	for (let i = 0; i < key.length; i++) {
		const code = key.charCodeAt(i);
		if (code >= 65 && code <= 90) {
			shifts.push(code - 65);
		} else if (code >= 97 && code <= 122) {
			shifts.push(code - 97);
		}
	}
	if (shifts.length === 0) {
		throw new Error("Key must contain at least one ASCII letter (A-Z).");
	}
	return shifts;
}

function shiftChar(ch, shift) {
	const code = ch.charCodeAt(0);
	const s = ((shift % 26) + 26) % 26;
	if (code >= 65 && code <= 90) {
		return String.fromCharCode(65 + ((code - 65 + s) % 26));
	}
	if (code >= 97 && code <= 122) {
		return String.fromCharCode(97 + ((code - 97 + s) % 26));
	}
	return ch;
}

function transform(text, key, decryptMode) {
	const shifts = extractKeyShifts(key);
	let out = "";
	let keyIndex = 0;
	for (let i = 0; i < text.length; i++) {
		const ch = text[i];
		const code = ch.charCodeAt(0);
		if ((code >= 65 && code <= 90) || (code >= 97 && code <= 122)) {
			const s = shifts[keyIndex % shifts.length];
			out += shiftChar(ch, decryptMode ? -s : s);
			keyIndex += 1;
		} else {
			out += ch;
		}
	}
	return out;
}

function encrypt(plaintext, key) {
	return transform(plaintext, key, false);
}

function decrypt(ciphertext, key) {
	return transform(ciphertext, key, true);
}

function lettersOnly(text) {
	let out = "";
	for (let i = 0; i < text.length; i++) {
		const code = text.charCodeAt(i);
		if (code >= 65 && code <= 90) {
			out += String.fromCharCode(code + 32);
		} else if (code >= 97 && code <= 122) {
			out += text[i];
		}
	}
	return out;
}

function indexOfCoincidence(text) {
	const counts = {};
	for (const letter of Object.keys(ENGLISH_FREQ)) {
		counts[letter] = 0;
	}
	let total = 0;
	for (const ch of lettersOnly(text)) {
		counts[ch] += 1;
		total += 1;
	}
	if (total < 2) {
		return 0.0;
	}
	let numerator = 0;
	for (const n of Object.values(counts)) {
		numerator += n * (n - 1);
	}
	return numerator / (total * (total - 1));
}

function splitColumns(letters, keyLength) {
	const cols = Array.from({ length: keyLength }, () => "");
	for (let i = 0; i < letters.length; i++) {
		cols[i % keyLength] += letters[i];
	}
	return cols;
}

function estimateKeyLengths(ciphertext, maxKeyLen = 16) {
	const letters = lettersOnly(ciphertext);
	if (letters.length < 4) {
		return [{ length: 1, avgIoc: indexOfCoincidence(letters) }];
	}
	const limit = Math.max(1, Math.min(maxKeyLen, Math.floor(letters.length / 2)));
	const results = [];
	for (let k = 1; k <= limit; k++) {
		const cols = splitColumns(letters, k);
		const avgIoc = cols.reduce((acc, col) => acc + indexOfCoincidence(col), 0) / cols.length;
		results.push({ length: k, avgIoc });
	}
	results.sort((a, b) => b.avgIoc - a.avgIoc);
	return results;
}

function crackWithKeyLength(ciphertext, keyLength) {
	if (!Number.isInteger(keyLength) || keyLength < 1) {
		throw new Error("keyLength must be an integer >= 1.");
	}
	const letters = lettersOnly(ciphertext);
	const cols = splitColumns(letters, keyLength);
	const key = cols.map((col) => LETTERS_LOWER[col.length > 0 ? crack(col).shift : 0]).join("");
	const plaintext = decrypt(ciphertext, key);
	return {
		key,
		keyLength,
		plaintext,
		score: chiSquaredScore(plaintext),
	};
}

function reduceKey(key) {
	const n = key.length;
	for (let period = 1; period <= Math.floor(n / 2); period++) {
		if (n % period === 0 && key.slice(0, period).repeat(n / period) === key) {
			return key.slice(0, period);
		}
	}
	return key;
}

function crackVigenere(ciphertext, keyLength = null, maxKeyLen = 16) {
	const iocTable = estimateKeyLengths(ciphertext, maxKeyLen);
	if (keyLength !== null) {
		const result = crackWithKeyLength(ciphertext, keyLength);
		const entry = iocTable.find((r) => r.length === keyLength);
		return { ...result, avgIoc: entry ? entry.avgIoc : 0.0, iocTable };
	}

	const topLengths = iocTable.slice(0, 8).map((r) => r.length).sort((a, b) => a - b);
	let chosen = null;
	let bestAdjusted = Infinity;

	for (const k of topLengths) {
		const cand = crackWithKeyLength(ciphertext, k);
		const entry = iocTable.find((r) => r.length === k);
		const adjusted = cand.score + 8.0 * k;
		if (adjusted < bestAdjusted) {
			bestAdjusted = adjusted;
			chosen = { ...cand, avgIoc: entry ? entry.avgIoc : 0.0 };
		}
	}

	const reduced = reduceKey(chosen.key);
	if (reduced !== chosen.key) {
		chosen.key = reduced;
		chosen.keyLength = reduced.length;
	}
	return { ...chosen, iocTable };
}

if (require.main === module) {
	const [cmd, text, arg] = process.argv.slice(2);
	if (!cmd || text === undefined) {
		console.error("Usage:");
		console.error('  node js/vigenere.js encrypt "<plaintext>" "<key>"');
		console.error('  node js/vigenere.js decrypt "<ciphertext>" "<key>"');
		console.error('  node js/vigenere.js crack "<ciphertext>" [key_length]');
		process.exit(1);
	}
	if (cmd === "encrypt" && arg !== undefined) {
		console.log(encrypt(text, arg));
	} else if (cmd === "decrypt" && arg !== undefined) {
		console.log(decrypt(text, arg));
	} else if (cmd === "crack") {
		const forcedLen = arg !== undefined ? parseInt(arg, 10) : null;
		const res = crackVigenere(text, forcedLen);
		console.log(`Estimated key : ${res.key} (length ${res.keyLength})`);
		console.log(`Average IoC   : ${res.avgIoc.toFixed(4)} (English ~ ${ENGLISH_IOC.toFixed(4)})`);
		console.log(`Chi^2 score   : ${res.score.toFixed(2)}`);
		console.log(`Plaintext     : ${res.plaintext}`);
	} else {
		console.error(`Unknown command or missing arguments: ${cmd}`);
		process.exit(1);
	}
}

module.exports = {
	ENGLISH_IOC,
	encrypt,
	decrypt,
	indexOfCoincidence,
	splitColumns,
	estimateKeyLengths,
	crackWithKeyLength,
	crackVigenere,
};
