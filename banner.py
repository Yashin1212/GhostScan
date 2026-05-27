from pyfiglet import Figlet
from colorama import Fore, init
import time
import sys

init(autoreset=True)

def show_banner():
    f = Figlet(font='slant')

    banner = f.renderText('GhostScan')

    print(Fore.GREEN + banner)
    print(Fore.RED + "=" * 70)
    print(Fore.CYAN + " AI Powered Web Vulnerability Scanner")
    print(Fore.YELLOW + " Author : Yashin")
    print(Fore.YELLOW + " Version: 1.0")
    print(Fore.RED + "=" * 70)

def loading():
    animation = [
        "[■□□□□□□□□□]",
        "[■■□□□□□□□□]",
        "[■■■□□□□□□□]",
        "[■■■■□□□□□□]",
        "[■■■■■□□□□□]",
        "[■■■■■■□□□□]",
        "[■■■■■■■□□□]",
        "[■■■■■■■■□□]",
        "[■■■■■■■■■□]",
        "[■■■■■■■■■■]"
    ]

    for i in animation:
        sys.stdout.write(Fore.GREEN + f"\rScanning {i}")
        sys.stdout.flush()
        time.sleep(0.2)

    print("\n")
