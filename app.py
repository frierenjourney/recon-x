from flask import Flask, render_template, request, jsonify, redirect, url_for
import threading
import sys
import os
import json
from datetime import datetime
import sqlite3

sys.path.insert(0, os.path.dirname(__file__))

from tools.whois_scan import run_whois
from tools.nmap_scan import run_nmap
from tools.host_scan import run_host
from tools.dig_scan import run_dig
from tools.sublist3r_scan import run_sublist3r
from tools.harvester_scan import run_harvester
from tools.dnsrecon_scan import run_dnsrecon
from tools.cve_lookup import check_vulnerabilities
from utils.merger import merge_results
from utils.pdf_generator import generate_pdf
from db_setup import add_scan, get_scan_history

app = Flask(__name__)

scan_results = {}
scan_status = {}

def run_full_scan(domain):
    scan_status[domain] = 'running'
    results = {}
    try:
        results['whois'] = run_whois(domain)
        results['host'] = run_host(domain)
        results['dig'] = run_dig(domain)
        results['sublist3r'] = run_sublist3r(domain)
        results['harvester'] = run_harvester(domain)
        results['dnsrecon'] = run_dnsrecon(domain)
        results['nmap'] = run_nmap(domain)
        results['cve'] = check_vulnerabilities(results['nmap'])
        merged = merge_results(results['host'], results['dig'], results['sublist3r'], results['harvester'], results['dnsrecon'])
        results['merged'] = merged
        results['merged']['subdomains'] = list(merged['subdomains'])
        results['merged']['ipv4'] = list(merged['ipv4'])
        results['merged']['ipv6'] = list(merged['ipv6'])
        results['merged']['mx_records'] = list(merged['mx_records'])
        results['merged']['ns_records'] = list(merged['ns_records'])
        results['merged']['emails'] = list(merged['emails'])
        results['merged']['people'] = list(merged['people'])
        results['whois']['nameservers'] = list(results['whois']['nameservers'])
        scan_results[domain] = results
        critical_count = len([v for v in results['cve'] if v['severity'] == 'CRITICAL'])
        total_findings = len(results['cve'])
        add_scan(domain, 'completed', total_findings, critical_count)
        scan_status[domain] = 'done'
    except Exception as e:
        scan_status[domain] = f'error: {str(e)}'
        add_scan(domain, f'error: {str(e)}', 0, 0)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/history')
def history():
    scans = get_scan_history()
    return render_template('history.html', scans=scans)

@app.route('/scan', methods=['POST'])
def scan():
    domain = request.form.get('domain', '').strip()
    if not domain:
        return jsonify({'error': 'No domain provided'})
    thread = threading.Thread(target=run_full_scan, args=(domain,))
    thread.daemon = True
    thread.start()
    return jsonify({'status': 'started', 'domain': domain})

@app.route('/status/<domain>')
def status(domain):
    s = scan_status.get(domain, 'not started')
    return jsonify({'status': s})

@app.route('/results/<domain>')
def results(domain):
    if domain not in scan_results:
        return jsonify({'error': 'No results yet'})
    return jsonify(scan_results[domain])

@app.route('/report/<domain>')
def report(domain):
    if domain not in scan_results:
        return "Scan not complete yet", 404
    data = scan_results[domain]
    return render_template('report.html', domain=domain, data=data)

@app.route('/download/<domain>')
def download(domain):
    if domain not in scan_results:
        return "Scan not complete yet", 404
    data = scan_results[domain]
    filename = f"{domain}_report.pdf"
    filepath = f"/tmp/{filename}"
    try:
        generate_pdf(domain, data, filepath)
        with open(filepath, 'rb') as f:
            pdf_content = f.read()
        return pdf_content, 200, {'Content-Type': 'application/pdf', 'Content-Disposition': f'attachment; filename="{filename}"'}
    except Exception as e:
        return f"Error generating PDF: {str(e)}", 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

