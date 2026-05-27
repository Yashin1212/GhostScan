import requests
from colorama import Fore

payload = "<script>alert(1)</script>"

def scan_xss(urls):
    for url in urls:
        try:
            target = f"{url}?q={payload}"

            response = requests.get(target, timeout=15)

            if payload in response.text:
                print(Fore.RED + f"[!] Possible XSS Found: {target}")

        except:
            pass
