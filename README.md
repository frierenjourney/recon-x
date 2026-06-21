# ReconX - Professional OSINT Reconnaissance Tool

![GitHub stars](https://img.shields.io/github/stars/frierenjourney/recon-x?style=flat)
![License](https://img.shields.io/badge/license-MIT-blue)

**ReconX** is a professional-grade automated reconnaissance aggregator that automates the information gathering phase of penetration testing and bug bounty hunting.

## 🎯 What It Does

ReconX runs **7 reconnaissance tools automatically** in a single web interface, collects results, deduplicates data, and presents actionable findings with automatic CVE vulnerability detection.

Instead of manually running `host`, `dig`, `nmap`, `sublist3r`, `theHarvester`, `dnsrecon`, and `whois` separately — ReconX does it all for you in one click.

## ✨ Features

### Multi-Tool Integration
- **host** — Fast DNS lookups
- **dig** — Detailed DNS records (A, AAAA, MX, NS)
- **sublist3r** — Passive subdomain enumeration from search engines
- **theHarvester** — OSINT data (emails, subdomains, IPs)
- **dnsrecon** — Advanced DNS enumeration & zone transfer attempts
- **nmap** — Port scanning & service version detection
- **whois** — Domain registration & ownership information

### Intelligent Analysis
- **Automatic CVE Detection** — Matches discovered service versions against known CVEs
- **Risk Scoring** — Severity levels (CRITICAL/HIGH/MEDIUM/LOW)
- **Data Deduplication** — Smart merging of results from multiple sources
- **Classified Reports** — Results organized by type (subdomains, IPs, emails, vulnerabilities)

### Professional Features
- **Web Interface** — Beautiful green hacker-style UI
- **Live Progress** — Real-time scan status updates
- **Scan History** — SQLite database of all past scans
- **PDF Export** — Generate professional reports for clients
- **Responsive Design** — Works on desktop and mobile

## 📸 Usage

### Start the Web App
```bash
cd recon_tool
python3 app.py
```

Open browser: `http://localhost:5000`

### Web Interface Workflow
1. Enter target domain
2. Click "START SCAN"
3. Watch live progress
4. View comprehensive report
5. Download as PDF
6. Check scan history

### Terminal Mode (Legacy)
```bash
python3 main.py example.com
```

## 🚀 Installation

### Requirements
- Linux (Kali/Ubuntu/Debian)
- Python 3.8+
- Internet connection

### Setup

```bash
# Clone repository
git clone https://github.com/frierenjourney/recon-x.git
cd recon-x

# Install Python dependencies
pip install flask reportlab --break-system-packages

# Initialize database
python3 db_setup.py

# Start web app
python3 app.py
```

Navigate to: `http://localhost:5000`

## 🏗️ Project Structure
