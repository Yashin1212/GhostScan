from banner import show_banner, loading
from crawler import crawl
from headers import check_headers
from xss import scan_xss
from sqli import scan_sqli
import argparse

show_banner()
loading()

parser = argparse.ArgumentParser(description="GhostScan AI Web Vulnerability Scanner")
parser.add_argument("--url", required=True, help="Target URL")

args = parser.parse_args()

target = args.url

print("\n[+] Crawling Website...")
links = crawl(target)

print("\n[+] Checking Security Headers...")
check_headers(target)

print("\n[+] Running XSS Scan...")
scan_xss(links)

print("\n[+] Running SQL Injection Scan...")
scan_sqli(links)

print("\n[+] Scan Completed Successfully")
