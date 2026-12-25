const { chiSquaredScore } = require("./crack");

const MOD = 26;

function gcd(a, b) {
	let x = Math.abs(a);
	let y = Math.abs(b);
	while (y !== 0) {
		const t = x % y;
		x = y;
		y = t;
	}
	return x;
}

const VALID_A = Array.from({ length: MOD }, (_, i) => i).filter((a) => gcd(a, MOD) === 1);

function extendedGcd(a, b) {
	if (b === 0) {
		return [a, 1, 0];
	}
	const [g, x1, y1] = extendedGcd(b, a % b);
	return [g, y1, x1 - Math.floor(a / b) * y1];
}

function modInverse(a, m = MOD) {
	const aMod = ((a % m) + m) % m;
	const [g, x] = extendedGcd(aMod, m);
	if (g !== 1) {
		throw new Error(
			`a=${a} has no modular inverse mod ${m} because gcd(${aMod}, ${m})=${g} != 1. ` +
			`Valid values of a mod 26: [${VALID_A.join(", ")}]`
		);
	}
	return ((x % m) + m) % m;
}

function transform(text, a, b, decryptMode) {
	const aMod = ((a % MOD) + MOD) % MOD;
	const bMod = ((b % MOD) + MOD) % MOD;
	const aInv = modInverse(aMod, MOD);

	let out = "";
	for (let i = 0; i < text.length; i++) {
		const code = text.charCodeAt(i);
		if (code >= 65 && code <= 90) {
			const x = code - 65;
			const y = decryptMode
				? (((aInv * (x - bMod)) % MOD) + MOD) % MOD
				: (aMod * x + bMod) % MOD;
			out += String.fromCharCode(65 + y);
		} else if (code >= 97 && code <= 122) {
			const x = code - 97;
			const y = decryptMode
				? (((aInv * (x - bMod)) % MOD) + MOD) % MOD
				: (aMod * x + bMod) % MOD;
			out += String.fromCharCode(97 + y);
		} else {
			out += text[i];
		}
	}
	return out;
}

function encrypt(plaintext, a, b) {
	return transform(plaintext, a, b, false);
}

function decrypt(ciphertext, a, b) {
	return transform(ciphertext, a, b, true);
}

function rankCandidates(ciphertext) {
	const candidates = [];
	for (const a of VALID_A) {
		for (let b = 0; b < MOD; b++) {
			const plaintext = decrypt(ciphertext, a, b);
			candidates.push({
				a,
				b,
				plaintext,
				score: chiSquaredScore(plaintext),
			});
		}
	}
	candidates.sort((x, y) => x.score - y.score);
	return candidates;
}

function crackAffine(ciphertext) {
	return rankCandidates(ciphertext)[0];
}

if (require.main === module) {
	const [cmd, text, aArg, bArg] = process.argv.slice(2);
	if (!cmd || text === undefined) {
		console.error("Usage:");
		console.error('  node js/affine.js encrypt "<plaintext>" <a> <b>');
		console.error('  node js/affine.js decrypt "<ciphertext>" <a> <b>');
		console.error('  node js/affine.js crack "<ciphertext>"');
		process.exit(1);
	}
	if (cmd === "encrypt" && aArg !== undefined && bArg !== undefined) {
		console.log(encrypt(text, parseInt(aArg, 10), parseInt(bArg, 10)));
	} else if (cmd === "decrypt" && aArg !== undefined && bArg !== undefined) {
		console.log(decrypt(text, parseInt(aArg, 10), parseInt(bArg, 10)));
	} else if (cmd === "crack") {
		console.log("Top 3 candidates out of 312 keys (lower chi^2 = closer to English):");
		rankCandidates(text).slice(0, 3).forEach((c, idx) => {
			console.log(
				`  #${idx + 1}  a=${String(c.a).padStart(2)} b=${String(c.b).padStart(2)}  ` +
				`chi^2=${c.score.toFixed(2).padStart(7)}  ${c.plaintext}`
			);
		});
	} else {
		console.error(`Unknown command or missing arguments: ${cmd}`);
		process.exit(1);
	}
}

module.exports = {
	VALID_A,
	extendedGcd,
	modInverse,
	encrypt,
	decrypt,
	rankCandidates,
	crackAffine,
};
