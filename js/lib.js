/************************

Simple bridge

***********************/

const encrypt = require("./encrypt");
const decrypt = require("./decrypt");
const bruteforce = require("./bruteforce");
const { crack, rankCandidates, chiSquaredScore } = require("./crack");
const vigenere = require("./vigenere");
const affine = require("./affine");

const rot13 = (text) => encrypt(text, 13);

module.exports = {
	encrypt,
	decrypt,
	rot13,
	bruteforce,
	crack,
	rankCandidates,
	chiSquaredScore,
	vigenere,
	affine,
};
