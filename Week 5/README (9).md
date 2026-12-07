# Week 5 – Web Security: Vulnerability Scanning

**Abas | Networks and Systems Security**

## Aim
My aim is to understand how automated web security testing can help me develop safer applications. This lab uses Wapiti, a black-box vulnerability scanner, and Google Gruyere, a deliberately vulnerable training application. Testing must remain within my own authorised instance.

## What I Did / Lab Workflow
The five original sections are in [Week05_Web_Security.ipynb](Week05_Web_Security.ipynb): setup, target selection, scanning, report analysis and manual verification.

Install dependencies with `python -m pip install wapiti3 matplotlib`. Open the notebook in VS Code, select the correct kernel and enter your own instance ID. The scan uses folder scope and a 600-second time limit. The JSON report is analysed using Python and summarised in a chart.

## How It Works
Wapiti crawls pages and forms, tests inputs and checks responses and security headers. The notebook groups report entries by category and displays counts and severity. Manual verification helps distinguish genuine vulnerabilities from misleading scanner findings.

## Results – supplied reference scan
The original recorded scan crawled five pages and reported five vulnerabilities in approximately 0.8 minutes. These are reference results, not a new scan performed by me. Replace them with my own results after running the notebook.

| Finding | Severity | Count | Mitigation |
|---|---|---:|---|
| Reflected Cross Site Scripting | Medium | 1 | Context-aware output encoding |
| Content Security Policy Configuration | Low | 1 | Appropriate CSP |
| Clickjacking Protection | Low | 1 | Frame restrictions |
| HTTP Strict Transport Security (HSTS) | Low | 1 | Appropriate HSTS policy |
| MIME Type Confusion | Low | 1 | Correct content types and nosniff |

![Reference Wapiti findings](wapiti_findings.png)

The chart uses the supplied counts, with colour indicating the highest reported severity in each category. A fresh scan may produce different results.

## Manual check
The supplied report identifies reflected XSS in the `uid` parameter of `snippets.gtl`. I will verify this using a harmless fixed-message alert in my own training instance and capture my own screenshot. No personal session cookies are needed. Add `xss_manual_check.png` after completing this step.

## Challenges & Fixes
The supplied lab notes describe a Windows encoding error. The notebook explicitly uses UTF-8 when capturing Wapiti output. They also report that SSL testing was skipped because sslscan was unavailable. Check the actual scan output for skipped modules before interpreting coverage.

## Reflection
As an aspiring software developer, I want to use vulnerability scanning alongside manual testing and code review. A scan with few findings does not guarantee security, particularly when authenticated pages are not covered. Security headers provide defence in depth but do not replace fixing unsafe input handling. I would use these checks in a development pipeline and review findings before releasing an application. The scope and any external services contacted by a scanner must be understood before testing.

## Ethics
Only scan systems for which explicit authorisation has been granted. Do not publish instance identifiers, session cookies or raw reports containing sensitive information.
