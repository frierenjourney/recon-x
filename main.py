import sys
from tools.whois_scan import run_whois
from tools.nmap_scan import run_nmap
from tools.cve_lookup import check_vulnerabilities

if len(sys.argv) < 2:
    print("Usage: python3 main.py <domain>")
    sys.exit(1)

domain = sys.argv[1]
print(f"\n[*] Starting recon on: {domain}\n")

whois_results = run_whois(domain)
nmap_results = run_nmap(domain)
vulnerabilities = check_vulnerabilities(nmap_results)

print("\n--- Open Ports ---")
for port in nmap_results['open_ports']:
    print(f"  {port['port']}/tcp → {port['service']} {port['version']}")

print("\n--- Vulnerability Report ---")
if vulnerabilities:
    for v in vulnerabilities:
        print(f"  [{v['severity']}] Port {v['port']} - {v['service']}")
        print(f"    CVE: {v['cve']}")
        print(f"    Details: {v['description']}")
else:
    print("  No known vulnerabilities found")
