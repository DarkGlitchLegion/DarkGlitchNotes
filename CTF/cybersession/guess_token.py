
import requests
from email.utils import parsedate_to_datetime

url = "http://10.0.1.1/"

# Create persistent HTTP session
session = requests.Session()

# Step 1: Trigger initial session
response = session.get(
    url,
    params={"token": "1"},
    timeout=10
)

# Step 2: Extract PHPSESSID
phpsessid = session.cookies.get("PHPSESSID")

# Step 3: Extract server timestamp
server_date = response.headers.get("Date")

print("[+] HTTP Status:", response.status_code)
print("[+] PHPSESSID:", phpsessid)
print("[+] Server Date:", server_date)

if server_date:
    timestamp = int(
        parsedate_to_datetime(server_date).timestamp()
    )
    print("[+] Unix Timestamp:", timestamp)

# Step 4: Analyze initial response
if "Malicious Activity" in response.text:
    print("[-] Malicious Activity Detected")
else:
    print("[+] Different response received")

print("[+] Response length:", len(response.text))
print("[+] Session cookies:", session.cookies.get_dict())
