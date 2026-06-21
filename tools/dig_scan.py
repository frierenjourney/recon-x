import subprocess

def run_dig(domain):
    print(f"[*] Running dig scan on {domain}...")
    
    results = {
        'subdomains': set(),
        'ipv4': set(),
        'ipv6': set(),
        'mx_records': set(),
        'ns_records': set()
    }
    
    # check each record type separately
    record_types = ['A', 'AAAA', 'MX', 'NS']
    
    for record in record_types:
        result = subprocess.run(
            ["dig", domain, record, "+noall", "+answer"],
            capture_output=True,
            text=True
        )
        
        for line in result.stdout.split("\n"):
            if not line.strip():
                continue
            parts = line.split()
            if len(parts) < 5:
                continue
                
            if record == 'A':
                ip = parts[-1]
                results['ipv4'].add(ip)
                
            elif record == 'AAAA':
                ip = parts[-1]
                results['ipv6'].add(ip)
                
            elif record == 'MX':
                mx = parts[-1].rstrip(".")
                results['mx_records'].add(mx)
                results['subdomains'].add(mx)
                
            elif record == 'NS':
                ns = parts[-1].rstrip(".")
                results['ns_records'].add(ns)
    
    print(f"[+] dig found:")
    print(f"    IPv4: {results['ipv4']}")
    print(f"    IPv6: {results['ipv6']}")
    print(f"    MX:   {results['mx_records']}")
    print(f"    NS:   {results['ns_records']}")
    
    return results
