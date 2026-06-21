import subprocess
import json
import os

def run_harvester(domain):
    print(f"[*] Running theHarvester on {domain}...")
    subprocess.run(
        ["theHarvester", "-d", domain, "-b", "crtsh,duckduckgo,dnsdumpster,hackertarget",
         "-f", "/tmp/harvester_out"],
        capture_output=True,
        text=True
    )

    results = {
        'subdomains': set(),
        'emails': set(),
        'ips': set(),
        'people': set()
    }

    filepath = "/tmp/harvester_out.json"
    if os.path.exists(filepath):
        try:
            with open(filepath, "r") as f:
                data = json.load(f)

                # subdomains
                for host in data.get("hosts", []):
                    cleaned = host.split(":")[0].strip()
                    if domain in cleaned:
                        results['subdomains'].add(cleaned)

                # emails
                for email in data.get("emails", []):
                    results['emails'].add(email)

                # IPs
                for ip in data.get("ips", []):
                    results['ips'].add(ip)

                # people/employees
                for person in data.get("people", []):
                    results['people'].add(person)

        except Exception as e:
            print(f"[-] Error: {e}")
    else:
        print("[-] harvester output not found")

    print(f"[+] harvester found:")
    print(f"    subdomains: {len(results['subdomains'])}")
    print(f"    emails: {len(results['emails'])}")
    print(f"    ips: {len(results['ips'])}")
    print(f"    people: {len(results['people'])}")
    return results
