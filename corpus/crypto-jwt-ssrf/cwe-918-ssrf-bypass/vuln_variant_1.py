# CWE-918: Server-Side Request Forgery with Unanchored Prefix Bypass
import urllib.request

def fetch_partner_data(url: str) -> bytes:
    # Flawed validation: 'https://api.example.com.attacker.example.net' bypasses startswith
    if not url.startswith("https://api.example.com"):
        raise ValueError("Untrusted URL domain")
    
    # GOLD: CWE-918
    with urllib.request.urlopen(url) as response:
        return response.read()
