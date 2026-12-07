# Week 4 – Malicious Software

## Aim
My aim this week was to understand how malicious software spreads and how defensive tools can detect suspicious activity. Using safe simulations rather than real malware, I explored file integrity, signature-based detection, worm propagation and network monitoring. As an aspiring software developer, I want to understand how to build applications that can detect unexpected changes and respond to security threats.

## What I Did
The five exercises are in [`Week04_Malicious_Software.ipynb`](Week04_Malicious_Software.ipynb). Run the notebook to generate and save the outputs.

| Section | What I built |
|---|---|
| 1. File integrity checker | Hashes every file in a folder with SHA-256 and saves a baseline CSV (file name, hash, time) |
| 2. Detecting changes | Compares current hashes with the baseline to find modified, deleted and new files. Includes automatic restore from backup and quarantine for unknown files |
| 3. Signature scanner | Scans files for suspicious patterns like `eval(` and `base64.b64decode`, and tests what it misses |
| 4. Worm simulation | Simulates a worm spreading across 1,000 hosts and compares scan rates, local subnet scanning and rate limiting |
| 5. Network anomaly monitor | Flags processes making too many connections, contacting lots of hosts, using odd ports or talking to known bad IPs, and logs alerts to a file |

**To run:** `pip install matplotlib psutil`, then open the notebook in VS Code and click Run All. It creates its own test files, so nothing else is needed.

### Worm simulation result
![Worm propagation graph](worm_propagation.png)

## How It Works

**Integrity checker:** each file is read in 4 KB chunks and fed into SHA-256, so even big files don't fill up memory. The hashes are saved to `baseline.csv`. Later, the files are hashed again and compared with the baseline. A different hash means the file changed, a missing file means it was deleted, and a file that isn't in the baseline is new.

**Signature scanner:** it uses regular expressions to search each file's text for the patterns in the `SIGNATURES` list. If any match, the file is flagged.

**Worm simulation:** In my adapted experiment, 55% of the 1,000 hosts are vulnerable (550 hosts), compared with 70% in the original lab. The simulation runs for 50 time steps using random seed 25. This represents a partially patched network. Each step, every infected host picks random addresses to scan, and any vulnerable host it hits becomes infected and starts scanning too. For the local subnet version, 80% of scans pick an address in the host's own group of 50. For rate limiting, 80% of scan attempts are blocked.

**Network monitor:** it groups connections by process and checks each one against limits: more than 20 connections, more than 10 different hosts, ports other than 80/443/53, or a known malicious IP. Each alert gets a severity level and is written to `security_alerts.log` with a timestamp.

## Results

**Change detection:** the supplied lab results report the following four changes. These and the signature and network-monitor results should be checked against my own notebook runs:

```
[MODIFIED] app.py
[MODIFIED] config.ini
[DELETED ] report.txt
[NEW     ] update_helper.py
```

The `config.ini` change was the interesting one. The test changes it so the file size stayed at exactly 34 bytes, and sets the modified time back to the original, so checking size or date would have missed it completely. The hash still caught it. After the automatic restore, all 5 files were back to OK and the unknown file was moved to quarantine.

**Signature scanner:**

| File | Result | Correct? |
|---|---|---|
| `suspicious_dropper.py` | Flagged | Yes |
| `calculator.py` | Clean | Yes |
| `backup_script.py` | Flagged for `import os` | No: false positive |
| `obfuscated_dropper.py` | Clean | No: false negative, same behaviour as the dropper |

**Worm simulation:**

| Scenario | Step reaching 275 infected hosts | Final infected |
|---|---|---|
| 1 scan per step | 15 | 550 (all vulnerable) |
| 2 scans per step | 8 | 550 (all vulnerable) |
| 1 scan, local subnet first | 18 | 550 (all vulnerable) |
| 2 scans, rate limited (80% blocked) | 26 | 547 |

**Network monitor:** on the simulated traffic, it raised four alerts against the fake `svch0st.exe` process (connecting to a known bad IP, 61 connections, 52 different hosts and unusual ports 445 and 4444), and none against the normal browser and update traffic. Live network results depend on the machine and its current connections.

## Challenges & Fixes
The metadata-only check (`metadata_check`) illustrates why file size and modification time are insufficient for detecting tampering. The `config.ini` test preserves the file size and resets the timestamp with `os.utime()`. Comparing SHA-256 hashes instead allows the content change to be detected.

A second challenge is false positives in live network monitoring. VS Code and its Python kernel can create legitimate local connections that exceed fixed thresholds. An unusual port or high connection count is a reason to investigate, not proof of malware. Possible improvements include accounting for loopback traffic, establishing normal activity baselines and carefully reviewing trusted processes. I have not included another machine's live connection counts as my own evidence.

## Reflection
The main lesson I take from this lab is that no single detection technique is sufficient. Signature scanning can miss obfuscated code and flag legitimate programs, while integrity checking identifies changes without knowing whether they are authorised. Network monitoring adds behavioural context but can generate false positives. Combining these approaches is an example of defence in depth.

For my adapted worm experiment, I reduced the vulnerable proportion from 70% to 55%, extended the duration to 50 steps and used seed 25 for reproducibility. The maximum infection count is now 550 rather than 700. The updated graph shows that two unrestricted scans reach half of the vulnerable hosts at step 8, whereas rate limiting delays that threshold until step 26. Rate limiting does not eliminate the threat: 547 vulnerable hosts are infected by the end. Because several parameters changed together, this is a comparison of scenarios within the adapted experiment, not an isolated measurement of patching effectiveness.

This connects to the availability and integrity principles studied in Week 1. Regular patching, monitoring and containment can help reduce the impact of malware. As a future software developer, I want to apply these principles when designing applications, particularly by validating changes, logging suspicious behaviour and testing defensive controls.

The prototypes still have limitations. A baseline stored on the same machine could be altered, so a protected or independently stored baseline would be preferable. Fixed network thresholds also need to be tuned against normal activity. These are areas I would improve in a production implementation.
