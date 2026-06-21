# ReconX - OSINT Reconnaissance Tool

Automated reconnaissance aggregator for information gathering during penetration testing.

## Features

- **Multi-tool Integration**: Runs 7 reconnaissance tools automatically
  - `host` - DNS lookup
  - `dig` - Detailed DNS records (A, AAAA, MX, NS)
  - `sublist3r` - Passive subdomain enumeration
  - `theHarvester` - OSINT (emails, subdomains, IPs)
  - `dnsrecon` - DNS enumeration & zone transfer
  - `nmap` - Port scanning & service detection
  - `whois` - Domain registration information

- **Vulnerability Detection**: Automatic CVE matching for discovered services
- **Web Interface**: Beautiful green hacker-style UI
- **Live Progress**: Real-time scan status updates
- **Scan History**: Database of past scans
- **Classified Reports**: Results organized by type (subdomains, IPs, emails, vulnerabilities)

## Installation

```bash
# Clone repo
git clone https://github.com/YOUR-USERNAME/recon-x.git
cd recon-x

# Install dependencies
pip install flask --break-system-packages

# Initialize database
python3 db_setup.py

# Start the app
python3 app.py
```

Then open browser:
