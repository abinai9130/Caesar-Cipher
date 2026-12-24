# Caesar Cipher

## History and usage

The Caesar Cipher was named after Julius Caesar (100 B.C. – 44 B.C.), who used it for secret military communication. The Caesar Cipher is a substitution cipher. Julius Caesar originally used a shift of three to encrypt and decrypt messages. The encryption is performed using an affine function: f(x)=x+b.

## Detailed Explanation : How it works?

1. Firstly, each character of the initial text (message to encrypt) is converted in a number from 0 to 25, corresponding to its position in the Latin alphabet which contains 26 letters --> (a = 0, b = 1 ... z = 25 ).

2. Then, each number obtained is transformed by an affine function (f(x) = 1x + b). "x" is representing the number while "b" is defined during the encryption. "b" is the key used to decrypt the final message.

3. If we take all the images and put them in a list, we obtain n numbers corresponding to n characters of the initial text. The next step consists in finding the values of modulo 26 of each number. (**Modulo means remainder**)

   > Example : Modulo 4 of 19 is **3** because `19 = 4 * 4 + 3`. On the other hand, modulo 26 of 26 is **0** because `26 = 26 * 1 + 0`.

4. Therefore, we obtain a new list with n elements, each between 0 and 25 inclusive. All these numbers are converted into letters of the Latin alphabet using the table below.

5. We finally create the final message by putting all the letters side by side.

Steps 1 and 4 can be done with these tables :

**A** | **B** | **C** | **D** | **E** | **F** | **G** | **H** | **I** | **J** | **K** | **L** | **M** | **N** | **O** | **P** | **Q** | **R** | **S** | **T** | **U** | **V** | **W** | **X** | **Y** | **Z**
----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | -----
0     | 1     | 2     | 3     | 4     | 5     | 6     | 7     | 8     | 9     | 10    | 11    | 12    | 13    | 14    | 15    | 16    | 17    | 18    | 19    | 20    | 21    | 22    | 23    | 24    | 25

## Weaknesses

- If an attacker knows that the message has been encrypted using Caesar Cipher, they can try all shifts (b values from 1 to 25) to decrypt the message. This is called the **bruteforce method**.

- We can also use **frequency analysis** to decrypt the message as each letter is encrypted with the same algorithm and the most common letters in English are :

![English letter frequency distribution](docs/english-letter-frequency.svg)

## Example

### Encrypting

- Message to encrypt : **ZATTACKZ**
- Shift used : 4 (f(x) = 1x + 4)
- That means that **b = 4**

Using the above table, **ZATTACKZ** can be written as : **25 0 19 19 0 2 10 25**. Images of each number :

- f(25) = 29
- f(0) = 4
- f(19) = 23
- f(2) = 6
- f(10) = 14

The new list is : **29 4 23 23 4 6 14 29**

Using the **modulo 26 method**, we obtain:

- Mod(29,26) = 3
- Mod(4,26) = 4
- Mod(23,26) = 23
- Mod(6,26) = 6
- Mod(14,26) = 14

The final message is **3 4 23 23 4 6 14 3** and using the table again, we convert them into the encrypted message :

> **DEXXEGOD**

**ZATTACKZ** is encrypted with the function **x + 4** and becomes **DEXXEGOD**.

### Decrypting

#### First method : Knowing the key (value of the shift used)

- Message to decrypt : **DEXXEGOD**
- Shift used : 4 (f(x) = 1x - 4)
- That means that **b = -4**

Using the above table, **DEXXEGOD** can be written as : **3 4 23 23 4 6 14 3**. Images of each number :

- f(3) = -1
- f(4) = 0
- f(23) = 19
- f(6) = 2
- f(14) = 10

The new list is : **-1 0 19 19 0 2 10 -1**

Using the **modulo 26 method**, we obtain :

- Mod(-1,26) = 25
- Mod(0,26) = 0
- Mod(19,26) = 19
- Mod(2,26) = 2
- Mod(10,26) = 10

The final message is **25 0 19 19 0 2 10 25** and using the table again, we convert them into the decrypted message :

> **ZATTACKZ**

**DEXXEGOD** is decrypted with the function **1x - 4** and becomes **ZATTACKZ**.

#### Second method : Not knowing the key (value of the shift used)

This is called the bruteforce method.

- Message to decrypt : **DEXXEGOD**

Using the above table, **DEXXEGOD** can be written as : **3 4 23 23 4 6 14 3**

a is a number between 0 and 25. (a = 0 would mean the message is already decrypted)

Using the function f(x) = Mod(1x + a, 26) :

We can get all these results :

a  | Decrypted text
-- | --------------
1  | efyyfhpe
2  | fgzzgiqf
3  | ghaahjrg
4  | hibbiksh
5  | ijccjlti
6  | jkddkmuj
7  | kleelnvk
8  | lmffmowl
9  | mnggnpxm
10 | nohhoqyn
11 | opiiprzo
12 | pqjjqsap
13 | qrkkrtbq
14 | rsllsucr
15 | stmmtvds
16 | tunnuwet
17 | uvoovxfu
18 | vwppwygv
19 | wxqqxzhw
20 | xyrryaix
21 | yzsszbjy
22 | zattackz
23 | abuubdla
24 | bcvvcemb
25 | cdwwdfnc

The only text that makes sense is `zattackz` so we can deduce that the inverse shift is `22` (`26 - b = 26 - 4 = 22`).

**DEXXEGOD** is decrypted with the function **f(x) = 1x - 4** or **f(x) = 1x + 22** and becomes **ZATTACKZ**.

# Implementations

All implementations use a consistent **mod-26 Latin alphabet** shift, preserve letter case, leave spaces/punctuation/digits untouched, accept any integer shift (including negative values and values larger than 26), and include **brute-force + χ² auto-cracking**. Canonical cases live in [test_vectors.json](test_vectors.json).

Language   | Encrypt                                     | Decrypt                                     | Notes
---------- | ------------------------------------------- | ------------------------------------------- | -----
C#         | [Caesar.cs](CaesarLib/Caesar.cs)            | [Caesar.cs](CaesarLib/Caesar.cs)            | Targets .NET 8; `BruteForce`, `Crack`; xUnit tests in [CaesarLib.Tests](CaesarLib.Tests/CaesarTest.cs)
C++        | [message.cpp](cpp/message.cpp)              | [message.cpp](cpp/message.cpp)              | `decrypt()` returns `std::string`; `bruteForce`, `crack`; tests in [test_caesar.cpp](cpp/test_caesar.cpp)
Java       | [CaesarCipher.java](java/CaesarCipher.java) | [CaesarCipher.java](java/CaesarCipher.java) | Alternating two-key mode; `bruteForce`, `crack`; tests in [CaesarCipherTest.java](java/CaesarCipherTest.java)
JavaScript | [encrypt.js](js/encrypt.js)                 | [decrypt.js](js/decrypt.js)                 | [bruteforce.js](js/bruteforce.js), [crack.js](js/crack.js); combined in [lib.js](js/lib.js)
Python     | [encrypt.py](py/encrypt.py)                 | [decrypt.py](py/decrypt.py)                 | [bruteforce.py](py/bruteforce.py), [crack.py](py/crack.py), [vigenere.py](py/vigenere.py), [affine.py](py/affine.py)
Swift      | [lib.swift](swift/lib.swift)                | [lib.swift](swift/lib.swift)                | `bruteForce()`, `crack()`; tests in [test.swift](test.swift)

## Auto-Cracking with Frequency Analysis (χ² Test)

Instead of manually reading all 26 brute-force outputs, [py/crack.py](py/crack.py) and [js/crack.js](js/crack.js) score each candidate automatically against typical English letter frequencies using the **chi-squared (χ²) statistic**:

$$\chi^2 = \sum_{i=0}^{25} \frac{(O_i - E_i)^2}{E_i}$$

- `O_i` is the **observed** count of letter `i` (`a`–`z`) in a candidate decryption.
- `E_i` is the **expected** count if the text were normal English (`total_letters * english_freq_i / 100`).
- **Lower χ² = closer match to English**, so sorting all 26 shifts ascending puts the most likely decryption first.

> **Caveat:** Short texts (under ~20–30 letters) can have unusual letter distributions (for example, `ZATTACKZ` has no `E` or `O` and contains two `Z`s), so always inspect the top 3 ranked candidates on short messages.

```bash
# Python
python3 py/crack.py "Wklv lv d vhfuhw phvvdjh wkurxjk Fdhvdu flskhu."

# JavaScript
node js/crack.js "Wklv lv d vhfuhw phvvdjh wkurxjk Fdhvdu flskhu."
```

## Interactive Visualizer

Open [web/index.html](web/index.html) directly in any browser (zero external dependencies, works offline) to:

- Slide through all 26 shifts with live decryption output and keyboard arrows (`←` / `→`).
- Compare output letter frequencies side-by-side with typical English (`A`–`Z`) and inspect each letter's χ² contribution on hover.
- View the χ² curve across all 26 shifts, click any bar to jump, or press **Auto-Crack (min χ²)**.

## Vigenère Cipher & Auto-Cracker (IoC + χ²)

[py/vigenere.py](py/vigenere.py) extends the Caesar cracker to polyalphabetic **Vigenère ciphers** in two stages:

1. **Estimate key length `k`** with the **Index of Coincidence (IoC)**:

   $$\text{IoC} = \frac{\sum_{i=0}^{25} n_i(n_i - 1)}{N(N - 1)}$$

   English averages **~0.0667** while uniform random letters average **~0.0385**. Splitting the ciphertext into `k` columns makes the true key length (and its multiples) spike toward English IoC.
2. **Crack each column as a Caesar cipher** by reusing `crack()` from [py/crack.py](py/crack.py), with a small complexity penalty (`chi^2 + 8 * k`) so longer multiples don't overfit short columns.

```bash
# Encrypt / decrypt
python3 py/vigenere.py encrypt "Attack at dawn!" "LEMON"
python3 py/vigenere.py decrypt "Lxfopv ef rnhr!" "LEMON"

# Auto-crack (estimates key length via IoC, or pass an explicit length)
python3 py/vigenere.py crack "<ciphertext>"
```

## Affine Cipher & Auto-Cracker (Modular Inverses)

[py/affine.py](py/affine.py) generalizes the Caesar cipher (where `a = 1`) to the full affine formula mentioned at the top of this README:

- **Encrypt:** $E(x) = (a \cdot x + b) \bmod 26$
- **Decrypt:** $D(y) = a^{-1} \cdot (y - b) \bmod 26$

A modular inverse $a^{-1} \bmod 26$ (computed with the Extended Euclidean Algorithm) exists only when $\gcd(a, 26) = 1$, leaving **12** valid values of `a` and **26** values of `b` (**312** keys total) — still trivially broken by χ² scoring.

```bash
# Encrypt / decrypt
python3 py/affine.py encrypt "Hello World!" 5 8
python3 py/affine.py decrypt "Rclla Oaplx!" 5 8

# Auto-crack all 312 valid (a, b) keys
python3 py/affine.py crack "<ciphertext>"
```

## How to Run & Test

```bash
# JavaScript
npm test

# Python (Caesar + Vigenère + Affine)
python3 -m unittest py/test_caesar.py py/test_vigenere.py py/test_affine.py -v

# C++
g++ -Wall -Wextra -std=c++17 cpp/test_caesar.cpp cpp/message.cpp -o /tmp/caesar_cpp_test && /tmp/caesar_cpp_test

# Java
javac -d /tmp/java_classes java/CaesarCipher.java java/CaesarCipherTest.java && java -cp /tmp/java_classes CaesarCipherTest

# C# (.NET 8+)
dotnet test CaesarSolution.sln

# Swift
cat swift/lib.swift test.swift | swift -
```

## License

MIT License — originally created by CryptoTools (see [LICENSE](LICENSE)).
