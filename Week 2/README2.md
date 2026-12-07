# Week 2 – Encrypted Socket Communication (RSA + AES)

## Aim

The aim of this week's lab was to understand how two Python applications can communicate securely over a network. I explored hybrid encryption, using RSA to protect the AES key and AES to encrypt the message itself. I also looked at the weaknesses of the original implementation and how they could be addressed.

As someone interested in software development, I wanted to understand how networking, encryption and error handling work together when building secure applications.

## What I Did

| File | Purpose |
|---|---|
| [`generate_keys.py`](generate_keys.py) | Generates a 2048-bit RSA public and private key pair and stores them in PEM format. |
| [`receiver.py`](receiver.py) | Acts as the server, accepts a connection and decrypts the received AES key and message. |
| [`sender.py`](sender.py) | Acts as the client, encrypts the message using AES-256 and protects the AES key using RSA before transmission. |
| [`tamper_demo.py`](tamper_demo.py) | Demonstrates whether changes to encrypted data can be detected by the receiver. |
| [`secure_sender.py`](secure_sender.py) / [`secure_receiver.py`](secure_receiver.py) | Improved implementation using AES-GCM, JSON serialisation and length-prefixed messages. |

### How to Run

Install the required Python library:

```bash
pip install cryptography
```

Generate the RSA keys:

```bash
python generate_keys.py
```

Start the receiver in one terminal:

```bash
python receiver.py
```

Once the receiver is listening, open another terminal and run:

```bash
python sender.py
```

## How It Works

The communication process begins by generating an RSA key pair. The public key is available to the sender, whereas the private key must remain protected by the receiver.

The sender generates a random 256-bit AES key and an initialisation vector (IV) using `os.urandom()`. AES encrypts the original message, while RSA with OAEP padding encrypts the AES key. The encrypted information is packaged and transmitted through a TCP socket on port `65432`.

On the receiving side, the RSA private key is used to recover the AES key. The receiver then uses that key to decrypt the message and recover its original contents.

Combining the two algorithms allows the application to benefit from both symmetric and asymmetric encryption. RSA is computationally expensive and has a limited message capacity (190 bytes for RSA-2048 with OAEP using SHA-256). AES is more suitable for encrypting larger amounts of data, but requires both parties to have access to the same secret key.

This demonstrates the broader principle of hybrid cryptography used in secure communication protocols such as TLS, although modern TLS does not use this exact RSA key transport mechanism.

## Testing the Security

The original implementation protects the confidentiality of the message, but confidentiality alone is not enough to guarantee secure communication. The following table outlines the weaknesses identified in the lab and the changes made in the improved implementation.

| Security weakness | Potential impact | Improvement |
|---|---|---|
| AES-CFB does not authenticate ciphertext | An encrypted message can be modified without the receiver detecting the change. The tamper demonstration changes `GBP 100` to `GBP 900` without knowing the secret key. | AES-GCM provides authenticated encryption and rejects modified ciphertext. |
| Unsafe deserialisation with `pickle.loads()` | Untrusted network data could cause arbitrary code execution on the receiver. | Replaced pickle with JSON and base64 encoding for binary data. |
| Unrestricted message size | Excessive incoming data could consume the receiver's available memory. | Introduced a 4-byte length prefix and a maximum message size of 64 KB. |
| Missing sender authentication | Anyone with access to the public key can construct an encrypted message. | Remains a limitation. Digital signatures and trusted sender keys could address this. |

The original implementation also produced a `CryptographyDeprecationWarning` relating to CFB mode being moved into the library's decrepit module. This highlighted the importance of keeping dependencies up to date and reviewing the security of the technologies used in an application.

### Tamper Demo Output

```text
CFB original : b'Transfer to Alice: GBP 100'
CFB received : b'Transfer to Alice: GBP 900' <- changed, no error raised
GCM received : REJECTED - tampering detected
```

The recorded output demonstrates the difference between encryption alone and authenticated encryption. AES-CFB accepts the altered message, whereas AES-GCM detects the modification and rejects it.

## Challenges & Fixes

One issue documented during the lab was the following connection error:

```text
ConnectionRefusedError: [WinError 10061] No connection could be made because the target machine actively refused it
```

The issue occurred because the sender was started before the receiver. Since no server was listening on port `65432`, the client could not establish a connection.

The solution was to start `receiver.py` first, wait for the listening message and then execute `sender.py` in a separate terminal.

This helped me understand the relationship between a client and a server and the importance of checking the execution environment when debugging. A further improvement would be to handle connection exceptions and provide a clearer error message or a controlled retry mechanism.

## Reflection

The most important lesson I took from this week was that developing an application that works is different from developing one that is secure. The original program could successfully encrypt and decrypt messages, but it did not provide a way to verify that the encrypted data had remained unchanged.

This links directly to the CIA Triad covered in Week 1. Although confidentiality was addressed, integrity was missing from the original encryption method. The tamper demonstration illustrates how a message can be altered even when its contents are protected by encryption. AES-GCM addresses this weakness by authenticating the encrypted data, and authenticated encryption is also a requirement of TLS 1.3.

Another important takeaway was the risk of using pickle to process untrusted data. Before this lab, it would have been easy to focus entirely on the encryption algorithms and overlook how the application handles incoming information. Strong encryption cannot protect an application from unsafe deserialisation. This reinforces the importance of considering the security of the entire application rather than individual features.

The improved implementation still has limitations. It does not authenticate the sender, the private key is stored without password protection, and there is no mechanism to prevent previously captured messages from being replayed. These limitations helped me understand why established protocols such as TLS are preferable to designing a new security protocol for production software.

I can also relate the concepts from this lab to my SecureU project, where I explored AES-GCM encryption and testing whether modified ciphertext is rejected. As I work towards a graduate software development role, I want to continue improving my understanding of networking, secure coding, exception handling and software testing. These skills will help me build applications that are not only functional but also reliable and maintainable.

**Note:** Private PEM key files should not be committed to a public GitHub repository. Exposing a private key could compromise the confidentiality of encrypted messages.
