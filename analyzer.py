
from urllib.parse import urlparse
import re

print("Phishing URL Analyzer")
print("=====================")

print()
url = input("Enter a URL: ").strip()

if not url:
	print("[!] No URL was entered.")
	exit()

parsed_url = urlparse(url)

if not parsed_url.scheme or not parsed_url.hostname:
	print("[!] Invalid URL format")
	exit()

print()
print("You entered: ", url)
print("Scheme: ", parsed_url.scheme)
print("Domain: ", parsed_url.hostname)
print("Path: ", parsed_url.path)

risk_score = 0

# Check HTTPS
print()
if parsed_url.scheme != "https":
	print("[!] URL does not use https")
	risk_score += 1
else:
	print("[+] URL uses HTTPS")

# Check for IP address
if re.match(r"^\d+\.\d+\.\d+\.\d+$", parsed_url.hostname or ""):
	print("[!] URL uses an IP address")
	risk_score += 2
else:
	print("[+] URL uses a domain name")

# Check Suspicious keywords
suspicious_keywords = [
	"login",
	"verify",
	"account",
	"password",
	"update",
	"secure",
	"bank"
]

for keyword in suspicious_keywords:
	if keyword in url.lower():
		print("[!] Suspicious keyword found: ", keyword)
		risk_score += 1

# Check URL Length
if len(url) > 100:
	print("[!] URL is unusually long")
	risk_score += 1

# Display Result
print()
print("Risk Score: ", risk_score)

if risk_score <= 1:
	print("Assessment: LOW RISK")
elif risk_score <= 3:
	print("Assessment: SUSPICIOUS")
else:
	print("Assessment: HIGH RISK")
