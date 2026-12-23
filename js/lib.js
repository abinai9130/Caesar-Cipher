/************************

Simple bridge

***********************/

const encrypt = require("./encrypt");
const decrypt = require("./decrypt");
const bruteforce = require("./bruteforce");
const { crack, rankCandidates, chiSquaredScore } = require("./crack");

module.exports = {
	encrypt,
	decrypt,
	bruteforce,
	crack,
	rankCandidates,
	chiSquaredScore,
};
