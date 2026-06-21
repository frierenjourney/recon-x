import subprocess

def run_whois(domain):
    print(f"[*] Running whois on {domain}...")
    
    results = {
        'registrar': '',
        'creation_date': '',
        'expiry_date': '',
        'owner': '',
        'country': '',
        'nameservers': set()
    }
    
    result = subprocess.run(
        ["whois", domain],
        capture_output=True,
        text=True
    )
    
    for line in result.stdout.split("\n"):
        line = line.strip()
        
        if "Registrar:" in line:
            results['registrar'] = line.split(":", 1)[1].strip()
            
        elif "Creation Date:" in line or "Created:" in line:
            results['creation_date'] = line.split(":", 1)[1].strip()
            
        elif "Expiry Date:" in line or "Expiration:" in line:
            results['expiry_date'] = line.split(":", 1)[1].strip()
            
        elif "Registrant Organization:" in line:
            results['owner'] = line.split(":", 1)[1].strip()
            
        elif "Registrant Country:" in line:
            results['country'] = line.split(":", 1)[1].strip()
            
        elif "Name Server:" in line:
            ns = line.split(":", 1)[1].strip().lower()
            results['nameservers'].add(ns)
    
    print(f"[+] whois found:")
    print(f"    Registrar : {results['registrar']}")
    print(f"    Owner     : {results['owner']}")
    print(f"    Country   : {results['country']}")
    print(f"    Created   : {results['creation_date']}")
    print(f"    Expires   : {results['expiry_date']}")
    
    return results
