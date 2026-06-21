import subprocess

def run_sublist3r(domain):
    print(f"[*] Running sublist3r on {domain}...")
    result = subprocess.run(
        ["sublist3r", "-d", domain, "-o", "/tmp/sublist3r_out.txt"],
        capture_output=True,
        text=True
    )

    subdomains = set()

    try:
        with open("/tmp/sublist3r_out.txt", "r") as f:
            for line in f:
                line = line.strip()
                if domain in line:
                    subdomains.add(line)
    except FileNotFoundError:
        print("[-] sublist3r output file not found")

    print(f"[+] sublist3r found: {len(subdomains)} subdomains")
    return subdomains
