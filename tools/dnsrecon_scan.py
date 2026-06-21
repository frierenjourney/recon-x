import subprocess

def run_dnsrecon(domain):
    print(f"[*] Running dnsrecon on {domain}...")

    results = {
        'subdomains': set(),
        'ipv4': set(),
        'ipv6': set(),
        'mx_records': set(),
        'ns_records': set(),
        'zone_transfer': False
    }

    # standard scan
    result = subprocess.run(
        ["dnsrecon", "-d", domain, "-t", "std"],
        capture_output=True,
        text=True
    )

    for line in result.stdout.split("\n"):
        line = line.strip()

        if "[*] A " in line or "[+] A " in line:
            parts = line.split()
            if len(parts) >= 4:
                results['subdomains'].add(parts[-2])
                results['ipv4'].add(parts[-1])

        elif "[*] AAAA " in line or "[+] AAAA " in line:
            parts = line.split()
            if len(parts) >= 4:
                results['ipv6'].add(parts[-1])

        elif "[*] MX " in line or "[+] MX " in line:
            parts = line.split()
            if len(parts) >= 4:
                results['mx_records'].add(parts[-2])

        elif "[*] NS " in line or "[+] NS " in line:
            parts = line.split()
            if len(parts) >= 4:
                results['ns_records'].add(parts[-2])

    # zone transfer attempt
    zt_result = subprocess.run(
        ["dnsrecon", "-d", domain, "-t", "axfr"],
        capture_output=True,
        text=True
    )

    if "Zone Transfer was successful" in zt_result.stdout:
        results['zone_transfer'] = True
        print("[!] ZONE TRANSFER SUCCESSFUL!")
    else:
        print("[-] Zone transfer failed (normal)")

    print(f"[+] dnsrecon found:")
    print(f"    subdomains: {len(results['subdomains'])}")
    print(f"    ipv4: {len(results['ipv4'])}")
    print(f"    mx: {len(results['mx_records'])}")
    print(f"    ns: {len(results['ns_records'])}")

    return results
