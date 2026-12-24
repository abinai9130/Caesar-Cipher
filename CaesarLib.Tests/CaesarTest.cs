using CaesarLib;
using FluentAssertions;
namespace CaesarLib.Tests;

public class CaesarTest
{
    [Fact]
    public void Encryption_Returns_Expected_Result()
    {
        const string expectedOutput = "DEXXEGOD";
        const int shift = 4;
        const string input = "ZATTACKZ";

        var encrypted = Caesar.Encrypt(input,shift);
        encrypted.Should().Be(expectedOutput);
    }

    [Fact]
    public void Decryption_Returns_Expected_Result()
    {
        const string expectedOutput = "ZATTACKZ";
        const int shift = 4;
        const string input = "DEXXEGOD";

        var decrypted = Caesar.Decrypt(input,shift);
        decrypted.Should().Be(expectedOutput);
    }

    [Fact]
    public void RoundTrip_Yields_Equivalent(){
        var input ="ZATTACKZ";
        const int shift = 4;

        var encrypted = Caesar.Encrypt(input,shift);
        var output = Caesar.Decrypt(encrypted,shift);

        output.Should().Be(input);
    }

    [Fact]
    public void Preserves_Case_And_Non_Letters()
    {
        Caesar.Encrypt("Hello World! 123", 4).Should().Be("Lipps Asvph! 123");
        Caesar.Decrypt("Lipps Asvph! 123", 4).Should().Be("Hello World! 123");
    }

    [Fact]
    public void Handles_Negative_And_Large_Shifts()
    {
        Caesar.Encrypt("attack", -4).Should().Be("wppwyg");
        Caesar.Decrypt("wppwyg", -4).Should().Be("attack");
        Caesar.Encrypt("message", 98).Should().Be("gymmuay");
        Caesar.Decrypt("gymmuay", 98).Should().Be("message");
    }

    [Fact]
    public void Handles_Extreme_Integer_Shifts_Without_Overflow()
    {
        const string input = "Hello, Caesar!";
        Caesar.Decrypt(Caesar.Encrypt(input, int.MaxValue), int.MaxValue).Should().Be(input);
        Caesar.Decrypt(Caesar.Encrypt(input, int.MinValue), int.MinValue).Should().Be(input);
    }

    [Fact]
    public void Throws_ArgumentNullException_For_Null_Input()
    {
        Action encryptNull = () => Caesar.Encrypt(null!, 4);
        Action decryptNull = () => Caesar.Decrypt(null!, 4);
        encryptNull.Should().Throw<ArgumentNullException>();
        decryptNull.Should().Throw<ArgumentNullException>();
    }

    [Fact]
    public void BruteForce_Returns_All_26_Candidates()
    {
        var candidates = Caesar.BruteForce("gymmuay");
        candidates.Should().HaveCount(26);
        candidates[0].Should().Be("gymmuay");
        candidates[20].Should().Be("message");
    }

    [Fact]
    public void Crack_Recovers_English_Shift_And_Scores_NonLetters_As_Infinity()
    {
        const string plaintext = "This is a secret message through Caesar cipher. Don't forget to compare the observed letter frequencies against typical English to watch the chi-squared score drop!";
        var ciphertext = Caesar.Encrypt(plaintext, 3);
        var result = Caesar.Crack(ciphertext);
        result.Shift.Should().Be(3);
        result.Plaintext.Should().Be(plaintext);
        Caesar.ChiSquaredScore("12345 !!!").Should().Be(double.PositiveInfinity);
    }
}