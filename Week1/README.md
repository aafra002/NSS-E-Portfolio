# Week 1 – Environment Setup & Python Basics

## Aim

This week had three parts:

1. **Python fundamentals:** set up VS Code and Jupyter, and practise the core Python skills that I will use throughout my Computer Science degree and in future software development roles.
2. **CIA Triad workshop:** analyse six real-world attacks against Confidentiality, Integrity and Availability, and understand how security principles affect the development of reliable software.
3. **Career readiness:** research graduate and junior software developer roles, identify the skills employers expect, and assess the areas I need to improve.

## What I Did

- Installed VS Code with the Python and Jupyter extensions, selected the base Python interpreter and ran `print('Hello World')` to check that the setup worked.
- Analysed six real-world incidents against the CIA Triad: [CIA_Triad_Analysis.md](CIA_Triad_Analysis.md)
- Researched graduate and junior software development roles and completed a skills gap analysis: [Software_Development_Career_Readiness.md](Software_Development_Career_Readiness.md)
- Completed all eight Python exercises in [`Week01_Python_Fundamentals.ipynb`](Week01_Python_Fundamentals.ipynb):

| Exercise | Topic |
|---|---|
| 1 | Arithmetic operators (`+ - * / % **`) |
| 2 | Lists, tuples, dictionaries, sets and strings |
| 3 | Conditions with user input |
| 4 | `for` and `while` loops, including the Fibonacci sequence |
| 5 | Functions: sum, largest value, vowel count |
| 6 | Password strength checker |
| 7 | Caesar cipher encrypt/decrypt, plus a brute-force attack |
| 8 | Hangman game |

### Evidence

All outputs are saved in the notebook.

## How It Works

**Password checker:** checks the password against four rules (length, uppercase, lowercase, special character) using `len()`, `isupper()`, `islower()` and the `in` keyword. It collects every rule the password fails and reports them all together, so the user can fix everything in one go. This exercise helped me practise conditional logic, string methods and input validation, which are useful foundations when developing applications that handle user accounts.

**Caesar cipher:** each letter is converted to a position from 0 to 25 with `ord()`, shifted by the key, wrapped round with `% 26` and turned back into a letter with `chr()`. Decryption is the same operation with the key made negative. Characters that aren't letters are left unchanged. This gave me practice with functions, character encoding and implementing a simple algorithm.

**Input validation:** the vowel checker and Hangman both reject unexpected input, such as empty input, digits or more than one character, instead of crashing or behaving wrongly. Input validation is an important software development practice because applications should handle unexpected user input safely and predictably.

## Challenges & Fixes

- In the Caesar cipher, shifting near the end of the alphabet at first produced symbols instead of letters. Subtracting `ord('A')` before shifting and applying `% 26` fixed the wrap-around.
- This helped me understand how to break a programming problem down, test the behaviour of my code and correct the logic rather than only focusing on the final output.

## Week 1 Quiz

<img width="302" height="444" alt="week 1" src="https://github.com/user-attachments/assets/571cf683-c922-4832-9775-b0955484e185" />


## Reflection

This lab helped me strengthen the Python foundations that I will need for software development. The exercises covered important programming concepts such as variables, data types, collections, conditions, loops and functions. These are basic building blocks, but they are used when creating larger applications, so understanding them properly is important.

The password checker also made me think about the difference between code that works and code that provides meaningful security. It accepts `Pa$$word123` as "strong", even though it is one of the most common passwords and could appear in an attacker's wordlist. Composition rules measure what characters a password contains, not how hard it is to guess. This is why NIST SP 800-63B moved away from complexity rules and towards password length and checks against lists of breached passwords. A better version of my checker would also compare passwords against a breached-password list.

The Caesar cipher showed me why key space matters. With only 25 possible keys, my brute-force loop recovered the message instantly, and frequency analysis would break it even without trying every key. This is Kerckhoffs's principle in action: the algorithm is public, so security has to rest entirely on the key, and the key space must be too large to search. That is the gap between a Caesar cipher and modern ciphers such as AES-256. As someone interested in software development, I need to understand not only how to implement features but also the limitations and security implications of the methods I choose.

Finally, the input checks I added to Hangman and the vowel checker are a small version of a core secure-coding rule: never trust user input. Applications need to validate and handle input properly to avoid unexpected behaviour and potential vulnerabilities. This will become even more important when I develop applications that work with databases, APIs and network data.

The CIA Triad workshop showed that most real attacks affect more than one principle. SolarWinds, for example, used an integrity attack to achieve a confidentiality goal. Many of the incidents also began with basic failures such as missing patches, default passwords or no MFA, not advanced techniques. This reinforced the importance of considering security throughout the software development process rather than treating it as something to add at the end. My full analysis is in [CIA_Triad_Analysis.md](CIA_Triad_Analysis.md).

Overall, Week 1 gave me a stronger starting point for developing software. My next step is to keep practising Python, improve how I test and document my code, and apply these foundations in larger projects that I can publish on GitHub. I also want to keep security in mind when designing applications so that the software I build is not only functional but also reliable and safe to use.
