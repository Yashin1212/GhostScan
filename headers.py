import requests
from colorama import Fore

def check_headers(url):
    try:
        response = requests.get(url, timeout=15)

        headers = response.headers

        security_headers = [
            "X-Frame-Options",
            "Content-Security-Policy",
            "Strict-Transport-Security",
            "X-Content-Type-Options"
        ]

        for header in security_headers:
            if header in headers:
                print(Fore.GREEN + f"[+] {header} Found")
            else:
                print(Fore.RED + f"[-] {header} Missing")

    except requests.exceptions.Timeout:
        print(Fore.RED + "[-] Request Timed Out")

    except requests.exceptions.ConnectionError:
        print(Fore.RED + "[-] Connection Error")

    except Exception as e:
        print(Fore.RED + f"[-] Error: {e}")
