const bruteforce = require("./bruteforce");

// Approximate English letter frequencies (%) from standard corpus analyses.
const ENGLISH_FREQ = {
	a: 8.167, b: 1.492, c: 2.782, d: 4.253, e: 12.702,
	f: 2.228, g: 2.015, h: 6.094, i: 6.966, j: 0.153,
	k: 0.772, l: 4.025, m: 2.406, n: 6.749, o: 7.507,
	p: 1.929, q: 0.095, r: 5.987, s: 6.327, t: 9.056,
	u: 2.758, v: 0.978, w: 2.360, x: 0.150, y: 1.974,
	z: 0.074,
};

/**
 * Compute chi-squared distance between text's letter counts and expected
 * English counts: sum((observed - expected)^2 / expected).
 * Lower scores indicate a closer match to English.
 */
function chiSquaredScore(text) {
	const counts = {};
	let total = 0;

	for (const letter of Object.keys(ENGLISH_FREQ)) {
		counts[letter] = 0;
	}
	for (const ch of text.toLowerCase()) {
		if (Object.prototype.hasOwnProperty.call(counts, ch)) {
			counts[ch] += 1;
			total += 1;
		}
	}

	if (total === 0) {
		return Infinity;
	}

	let score = 0;
	for (const [letter, freqPercent] of Object.entries(ENGLISH_FREQ)) {
		const observed = counts[letter];
		const expected = total * (freqPercent / 100);
		score += ((observed - expected) ** 2) / expected;
	}
	return score;
}

/**
 * Rank all 26 decryption candidates from best (lowest chi^2) to worst.
 */
function rankCandidates(ciphertext) {
	return bruteforce(ciphertext)
		.map(({ shift, plaintext }) => ({
			shift,
			plaintext,
			score: chiSquaredScore(plaintext),
		}))
		.sort((a, b) => a.score - b.score);
}

/**
 * Return the most likely decryption candidate as { shift, plaintext, score }.
 */
function crack(ciphertext) {
	return rankCandidates(ciphertext)[0];
}

if (require.main === module) {
	const args = process.argv.slice(2);
	if (args.length === 0) {
		console.error('Usage: node js/crack.js "<ciphertext>"');
		process.exit(1);
	}
	const input = args.join(" ");
	console.log("Top 3 candidates (lower chi^2 = closer to English):");
	rankCandidates(input).slice(0, 3).forEach((candidate, idx) => {
		console.log(
			`  #${idx + 1}  shift=${String(candidate.shift).padStart(2)}  ` +
			`chi^2=${candidate.score.toFixed(2).padStart(7)}  ${candidate.plaintext}`
		);
	});
}

module.exports = {
	ENGLISH_FREQ,
	chiSquaredScore,
	rankCandidates,
	crack,
};
