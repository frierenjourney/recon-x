import subprocess

def run_nmap(domain):
    print(f"[*] Running nmap on {domain}...")
    
    results = {
        'open_ports': [],
        'services': {}
    }
    
    result = subprocess.run(
        ["nmap", "-sV", "--open", "-T4", domain],
        capture_output=True,
        text=True
    )
    
    for line in result.stdout.split("\n"):
        line = line.strip()
        
        # look for open port lines
        # format: 80/tcp   open  http    Apache 2.4.49
        if "/tcp" in line and "open" in line:
            parts = line.split()
            if len(parts) >= 3:
                port = parts[0].split("/")[0]
                state = parts[1]
                service = parts[2] if len(parts) > 2 else "unknown"
                version = " ".join(parts[3:]) if len(parts) > 3 else "unknown"
                
                port_info = {
                    'port': port,
                    'state': state,
                    'service': service,
                    'version': version
                }
                
                results['open_ports'].append(port_info)
                results['services'][port] = {
                    'service': service,
                    'version': version
                }
    
    print(f"[+] nmap found {len(results['open_ports'])} open ports:")
    for p in results['open_ports']:
        print(f"    {p['port']}/tcp  →  {p['service']}  {p['version']}")
    
    return results
