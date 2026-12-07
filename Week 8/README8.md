# Week 8 – Static Malware Analysis (Triage)

**Author: Abas**

## Aim
My aim is to understand how file inspection can support secure software development without executing an unfamiliar binary. The lab uses Microsoft Process Monitor as a benign reference sample.

## Safety
The notebook reads the sample rather than executing it. Use a trusted download and keep unknown binaries in an appropriate isolated environment.

## What I Did
The five exercises are in [Week08_Static_Malware_Analysis.ipynb](Week08_Static_Malware_Analysis.ipynb).

| Section | Purpose |
|---|---|
| 1 | Calculate MD5, SHA1 and SHA256 hashes |
| 2 | Extract printable ASCII strings and display 15 examples |
| 3 | Inspect PE headers and flag imports for review |
| 4 | Demonstrate YARA-style string matching in Python |
| 5 | Produce a combined triage report with candidate network indicators |

## Running the lab
Install `pefile` using `python -m pip install pefile`. Download Process Monitor from [Microsoft Sysinternals](https://learn.microsoft.com/sysinternals/downloads/procmon), extract the archive, open the notebook and enter the path to Procmon.exe when prompted.

## Reference results (supplied lab notes)
Analysing `Procmon.exe` (4,260,144 bytes):

**Hashes:**
```
MD5    : dcf6fa094db38da96926ca0399e80b63
SHA1   : b668c2457efc276ba4e4e42ea6b7e17de335678a
SHA256 : 92725ab527576eca667bd9284004a516f32fa6ac6550376b91bb7a54efbe0df8
```
SHA256 is the one I would prioritise, because MD5 and SHA1 have known collision weaknesses. I could paste this SHA256 into VirusTotal to confirm it's the genuine Microsoft file.

**Strings:** 26,852 readable strings were found. The first ones are the standard PE markers like `!This program cannot be run in DOS mode.` and section names (`.text`, `.rdata`, `.rsrc`), which is exactly what a normal Windows executable looks like.

**PE headers:** entry point `0xaaa30`, image base `0x400000`. The imports are telling: Procmon imports `WS2_32.dll` (Windows Sockets, i.e. networking) and `FLTLIB.DLL` (the filesystem filter driver library). Both make sense for a tool that monitors system and network activity, and it's a good example of how the import table hints at what a program can do.

**Suspicious-import check (watch-list extension):** my watch-list flagged `LoadLibraryA` and `GetProcAddress`. These turned out to be false positives, because almost every Windows program uses them, but it's a useful result: it shows the watch-list is a starting point for investigation, not proof of anything. The genuinely alarming combination (`CreateRemoteThread` + `VirtualAllocEx` + `WriteProcessMemory`, which together signal process injection) was not present.

**YARA matching:** the simple "contains http" rule matched, and my stricter "2 of these indicators" rule also matched (on `http` and `.exe`). A single common string like "http" causing a match shows exactly why real rules require several indicators together.

**IOC extraction:** 17 URLs were found, and they're all Microsoft certificate and CRL URLs (e.g. `http://crl.microsoft.com/...`), which is normal for a signed Microsoft binary. The two "IP addresses" it found (`2.0.0.0` and `6.0.0.0`) aren't real IPs at all, just numbers in the file that happen to match the pattern. That's a good reminder that automated IOC extraction always needs a human to sanity-check it.

These values are from the supplied reference, not a new execution. Replace them with your own output; different versions of Procmon can have different hashes, sizes and imports. The listed IP-like strings are syntactically valid IPv4 addresses but are not confirmed network indicators.

## Challenges and limitations
The supplied notes describe a yara-python build failure on Windows. The notebook uses a limited Python pattern matcher instead; it is not the full YARA engine. Interactive path entry avoids the original hardcoded Windows path.

## Reflection
As an aspiring software developer, I want to understand how integrity checks and static inspection can help protect applications. Hashes identify exact file contents, while strings, imports and rules provide clues that require interpretation. False positives and missed detections show why multiple defensive methods are important. This links to the signature and behavioural detection exercises in Week 4.

## Evidence
Run the notebook and capture your own hash output, strings, PE imports, rule matches and final triage report.
