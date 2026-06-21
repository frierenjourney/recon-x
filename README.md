# ReconX - Professional OSINT Reconnaissance Tool

**ReconX** is a professional-grade automated reconnaissance aggregator that automates the information gathering phase of penetration testing and bug bounty hunting.

## Features

- Multi-tool integration (host, dig, nmap, sublist3r, theHarvester, dnsrecon, whois)
- Automatic CVE vulnerability detection
- Web interface with beautiful UI
- Live progress tracking
- Scan history with SQLite database
- PDF export functionality
- Risk scoring and classification

## Installation

```bash
git clone https://github.com/frierenjourney/recon-x.git
cd recon-x
pip install flask reportlab --break-system-packages
python3 db_setup.py
python3 app.py
```

Open: `http://localhost:5000`

## Usage

1. Enter target domain
2. Click START SCAN
3. View results in web interface
4. Download PDF report
5. Check scan history

## Tech Stack

- Python 3 + Flask
- SQLite database
- HTML5/CSS3/JavaScript
- ReportLab for PDF export

## License

MIT
