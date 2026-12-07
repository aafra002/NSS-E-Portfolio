# Password Analysis and Two-Factor Authentication

## Aim

The aim of this lab is to develop my understanding of password security and authentication in Python. As an aspiring software developer, I want to understand how applications can protect user credentials and reduce the risk of unauthorised access.

## Section 1 – Password Strength Analysis

This section explores password strength and the importance of choosing passwords that are difficult to guess.

```powershell
python strength_analysis.py
```

## Section 2 – Password Hashing

Rather than storing passwords as plaintext, applications should store password hashes. This section introduces the concept of hashing and its role in protecting user credentials.

```powershell
python hashing.py
```

## Section 3 – Salt and Pepper

This section explores how salts and peppers can strengthen password storage and make password cracking more difficult.

```powershell
python hashing2.py
```

## Section 4 – Two-Factor Authentication (2FA)

Abas's authentication system combines password verification with time-based one-time passwords (TOTP). Users can register, scan a QR code with an authenticator app and verify their identity using a temporary code.

Install the required dependencies before running the authentication script:

```powershell
python -m pip install pyotp bcrypt qrcode
python 2fa.py
```

## Reflection

These exercises highlight why authentication is an important part of secure software development. Password hashing helps protect stored credentials, while two-factor authentication adds another layer of protection beyond the password itself. I want to apply these concepts when developing future applications that require user accounts.

The authentication script is a learning exercise rather than a production-ready system. Its demonstration pepper is hardcoded and its TOTP secrets are stored in a CSV file. Account data and authenticator secrets should not be uploaded to GitHub.
