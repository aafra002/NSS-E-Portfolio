# Week 7 – Penetration Testing: Reconnaissance and Scanning

## Aim
My aim is to understand reconnaissance and service discovery from a secure software development perspective. This lab covers public information lookups, HTTP headers, TCP port checks and Nmap service detection.

## Ethics
Only test systems within an authorised scope. DNS and public IP lookups are distinct from direct HTTP requests. The port scanner and Nmap exercises are restricted to `127.0.0.1`.

## Lab exercises
Everything is in [`Week07_Penetration_Testing.ipynb`](Week07_Penetration_Testing.ipynb), where outputs can be recorded after running the cells.

| Section | What it does |
|---|---|
| 1. Passive recon | Looks up a domain's IP and which network/organisation owns it, using a public API, without touching the target |
| 2. Black box scanning | Reads a website's HTTP headers to see what server software it's running |
| 3. Port scanner | A simple TCP port scanner restricted to localhost |
| 4. Nmap | How Nmap is used to detect the service and version on each open port |

**To run:** `pip install requests python-nmap`, then open the notebook in VS Code and Run All. Section 4 also needs the Nmap program itself (from nmap.org), which must be installed separately.

## How It Works

**Passive recon:** the code does a DNS lookup to turn a domain name into an IP address, then asks a public info service who owns that IP. It's "passive" because the answers come from public records, not from the target's own server, without a direct request to the target web server. Real WHOIS goes further and can show who registered a domain and when it expires.

**Black box scanning:** `requests.head()` asks a website just for its headers, not the whole page. The `Server` and `X-Powered-By` headers can reveal the exact software a site runs, which is the first thing an attacker would look up for known bugs. The same output also shows which security headers are missing, which is useful for defenders.

**Port scanner:** for each port, the code tries to open a normal TCP connection with `connect_ex()`. If it returns 0, something is listening on that port. An open port is a possible way in, so finding them is an early step in a pen test.

**Nmap:** Nmap does the same port scanning but adds service and version detection (`-sV`) and can even guess the operating system. The `python-nmap` library lets you run it from Python and read the results.

## Controlled local test
The notebook now lets the operating system select an available port for a temporary localhost service. The scanner should report that port as open. The service closes automatically afterwards. The actual port varies between runs.

## Challenges & Fixes
The supplied lab notes describe `PortScannerError: nmap program was not found in path`. The Python package is a wrapper, so the separate Nmap executable must be installed and available on PATH. The notebook retains its missing-program error handling.

## Reflection
As a final-year Computer Science student aiming for software development roles, I want to understand how applications expose information and services. Header checks connect directly to Week 5, while local port discovery relates to Week 4 network monitoring. An open port does not automatically mean a vulnerability, and missing headers require context. These tools complement code review and defensive testing rather than replacing them.

## Evidence
Run the notebook in your own environment and record the actual outputs. No live reconnaissance, HTTP checks or Nmap results are claimed here.
