# Week 3 – Authentication and Access Control

## Aim

My aim this week was to develop a better understanding of how authentication and access control are implemented in Python applications. The lab covered password strength, hashing, salts and peppers, time-based two-factor authentication and account lockout. It also compared password guessing against different hashing algorithms.

As an aspiring software developer, I want to understand how to protect user accounts rather than simply build a login interface.

## What I Did
The six lab sections are documented in [`Week03_Authentication.ipynb`](Week03_Authentication.ipynb), where the corresponding outputs can be recorded.

| Section | What I built |
|---|---|
| 1. Password strength | A password meter that scores length and character types, blocks common passwords and works out entropy |
| 2. Hashing | MD5, SHA-256 and bcrypt hashes, plus a timing test to compare how fast each one is |
| 3. Salt and pepper | A demo showing the same password with no salt, with a salt, and with salt + pepper |
| 4. TOTP 2FA | A `TOTPAuthenticator` class using pyotp, which generates a QR code for an authenticator app |
| 5. Brute force (challenge) | A dictionary attack on MD5 and SHA-256, and an extra test on bcrypt that the lab sheet didn't include |
| 6. Complete system | An `AuthenticationSystem` class with registration, login, 2FA and account lockout |

**To run:** `pip install bcrypt pyotp qrcode pillow`, then open the notebook in VS Code and click Run All.

## How It Works

**Password meter:** it gives a point each for reaching 8 and 12 characters, and one each for lowercase, uppercase, numbers and symbols, so the maximum is 6. If the password is on the common password list, the score goes straight to 0. Entropy is worked out as `length × log2(pool size)`, where the pool is the number of possible characters (26 for lowercase, 26 for uppercase, 10 for digits, 32 for symbols).

**Hashing:** MD5 and SHA-256 just turn the password into a fixed-length string. bcrypt does the same but slowly on purpose, and it creates its own random salt. The bcrypt result looks like `$2b$12$...`, where `2b` is the version, `12` is the work factor, the next 22 characters are the salt and the rest is the hash. To check a login, `bcrypt.checkpw()` takes the salt back out of the stored hash, hashes the attempt with it and compares the two.

**Salt and pepper:** a salt is random and different for every user, and is stored next to the hash. A pepper is one secret for the whole system that is not stored in the database. It's kept in the app's settings or an environment variable instead. My demo showed that:
- without a salt, the same password gives the same hash every time
- with a salt, the same password gives a different hash each time
- with a pepper, even the correct password doesn't match if you don't know the pepper

**TOTP:** the server and the phone both have the same secret key. Every 30 seconds they each combine the secret with the current time to make a 6-digit code, so they match without ever talking to each other. I set `valid_window=1` so a code from just before or after is still accepted, in case the phone's clock is slightly off.

**Complete system:** registration rejects weak passwords, hashes the password with bcrypt (plus the pepper) and gives the user their own TOTP secret. Login checks the password and then the TOTP code, and locks the account after 5 failed attempts.

## Results

The following results are retained from the supplied lab notes; they should be checked against my own notebook runs before submission.

**Password meter:**

| Password | Score | Entropy | Real strength |
|---|---|---|---|
| `Pass123` | 0/6 | ~42 bits | Common password, blocked |
| `MyP@ssw0rd` | 5/6 | ~66 bits | Rated strong, but it's just "mypassword" with letter swaps |
| `asdfghjkl` | 2/6 | ~42 bits | A keyboard row, so it would be guessed straight away |
| `CorrectHorseBatteryStaple` | 4/6 | ~143 bits | Actually strong, but marked down for having no numbers or symbols |
| `blue-Coffee-river-42!` | 6/6 | ~138 bits | Strong |

**Hash speed:** in the supplied lab results, MD5 and SHA-256 each took about a microsecond per hash (over a million guesses a second on one core), while bcrypt with a work factor of 12 was thousands of times slower.

**Dictionary attack:** MD5 and SHA-256 hashes of `password` were cracked in well under a millisecond. Using the reported bcrypt speed, going through the full rockyou.txt list (about 14.3 million passwords) would take days for just one user, compared with a few seconds for SHA-256.

**Complete system:** a weak password was rejected, a strong one was accepted, the correct password + code logged in, a wrong code or password was refused, and the account locked after 5 failed attempts.

## Challenges & Fixes
A documented issue when starting the notebook was:

```
ModuleNotFoundError: No module named 'bcrypt'
```

This can happen when the VS Code notebook kernel uses a different Python environment from the terminal. Running `%pip install bcrypt pyotp qrcode pillow` inside the notebook installs the dependencies into the active kernel environment. Restarting the kernel afterwards allows the imports to be retried.

Another implementation issue concerns adding a pepper to bcrypt. bcrypt only accepts passwords up to 72 bytes, so adding a long pepper to a long password could break it. The documented solution is to run the password and pepper through HMAC-SHA256 first and base64-encoding the result, which always gives 44 bytes.

## Reflection

This week helped me understand why performance is not always the main priority in software development. Password hashing is a good example: bcrypt deliberately makes each calculation expensive, reducing the rate at which stolen hashes can be tested. Unlike MD5 and SHA-256, its work factor can be adjusted as hardware improves.

The password meter also highlighted the limitations of scoring passwords using character types. A predictable password such as `MyP@ssw0rd` can receive a high score, while a longer passphrase can score lower. The entropy calculation is only an estimate based on an assumption of random character selection. This connects to the password checker from Week 1 and the importance of checking against common and compromised passwords.

Salting prevents identical passwords from producing identical stored hashes and reduces the usefulness of precomputed tables. A separately protected pepper adds another layer of protection if the database alone is compromised. Neither replaces a strong password policy.

TOTP provides an additional authentication factor, but codes can still be stolen through phishing. Unlike SMS authentication, TOTP does not depend on the mobile telephone network. Phishing-resistant approaches such as passkeys are worth exploring in future projects.

The complete authentication system has several limitations: accounts are stored in memory, permanent lockout could be abused to deny access, and the pepper has a default value in the source code. For a more realistic application, I would introduce persistent storage, temporary lockouts or rate limiting, and secure configuration management.

As I prepare for graduate software development roles, I want to apply these principles when building applications that handle user accounts. This lab has shown me the importance of testing both successful and unsuccessful authentication attempts and considering security throughout development.

**Note:** Do not publish `totp_qr.png` or any real authentication secrets on GitHub. The QR code contains the secret used to generate valid TOTP codes.
