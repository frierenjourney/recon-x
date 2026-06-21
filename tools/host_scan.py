import subprocess

def run_host(domain):
    print(f"[*] Running host scan on {domain}...")
    result = subprocess.run(
        ["host", domain],
        capture_output=True,
        text=True
    )
    
    subdomains = set()
    
    for line in result.stdout.split("\n"):
        if "has address" in line:
            # extract just the domain name
            subdomain = line.split(" has address")[0].strip()
            subdomains.add(subdomain)
            
    print(f"[+] host found: {subdomains}")
    return subdomains
