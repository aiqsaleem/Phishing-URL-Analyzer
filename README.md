# Phishing URL Analyzer

A beginner-friendly Python security tool that analyzes URLs for potentially suspicious characteristics and assigns a rule-based risk score.

## Features

- Checks whether the URL uses HTTPS
- Detects IP addresses used instead of domain names
- Checks for suspicious keywords
- Detects unusually long URLs
- Calculates a weighted risk score
- Classifies URLs as:
  - LOW RISK
  - SUSPICIOUS
  - HIGH RISK
- Handles empty and invalid URL input

## How It Works

The analyzer follows this process:

1. User enters a URL.
2. Python parses the URL into its components.
3. The program checks whether HTTPS is being used.
4. The program checks whether an IP address is being used instead of a domain.
5. The program searches for suspicious keywords.
6. The program checks the URL length.
7. Each indicator contributes points to a risk score.
8. The final score is classified into a risk level.

## Risk Scoring

| Indicator | Score |
|---|---:|
| No HTTPS | +1 |
| IP address instead of domain | +2 |
| Suspicious keyword | +1 |
| URL longer than 100 characters | +1 |

### Classification

- 0–1: LOW RISK
- 2–3: SUSPICIOUS
- 4+: HIGH RISK

## Technologies Used

- Python 3
- `urllib.parse`
- Regular Expressions
- Linux / Ubuntu

## Example

```text
Phishing URL Analyzer
=====================

You entered: http://192.168.1.50/login
Scheme: http
Domain: 192.168.1.50
Path: /login

[!] URL does not use HTTPS
[!] URL uses an IP address
[!] Suspicious keyword found: login

Risk Score: 4
Assessment: HIGH RISK
