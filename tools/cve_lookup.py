# known vulnerable versions database
VULNERABLE_VERSIONS = {
    'apache': [
        {'version': '2.4.49', 'cve': 'CVE-2021-41773', 'severity': 'CRITICAL',
         'description': 'Path traversal and RCE'},
        {'version': '2.4.50', 'cve': 'CVE-2021-42013', 'severity': 'CRITICAL',
         'description': 'Path traversal bypass'},
    ],
    'openssh': [
        {'version': '7.2', 'cve': 'CVE-2016-6210', 'severity': 'MEDIUM',
         'description': 'User enumeration via timing attack'},
        {'version': '8.5', 'cve': 'CVE-2021-28041', 'severity': 'HIGH',
         'description': 'Double free memory corruption'},
    ],
    'nginx': [
        {'version': '1.18', 'cve': 'CVE-2021-23017', 'severity': 'HIGH',
         'description': 'DNS resolver off-by-one heap write'},
    ],
    'vsftpd': [
        {'version': '2.3.4', 'cve': 'CVE-2011-2523', 'severity': 'CRITICAL',
         'description': 'Backdoor command execution'},
    ],
    'openssl': [
        {'version': '1.0.1', 'cve': 'CVE-2014-0160', 'severity': 'CRITICAL',
         'description': 'Heartbleed - memory leak'},
    ],
    'proftpd': [
        {'version': '1.3.5', 'cve': 'CVE-2015-3306', 'severity': 'CRITICAL',
         'description': 'Remote code execution via modcopy'},
    ]
}

# known risky ports
RISKY_PORTS = {
    '21':   {'service': 'FTP',    'risk': 'HIGH',   'reason': 'Unencrypted file transfer'},
    '23':   {'service': 'Telnet', 'risk': 'CRITICAL','reason': 'Unencrypted remote login'},
    '25':   {'service': 'SMTP',   'risk': 'MEDIUM', 'reason': 'Mail server exposed'},
    '445':  {'service': 'SMB',    'risk': 'CRITICAL','reason': 'Common ransomware target'},
    '3306': {'service': 'MySQL',  'risk': 'CRITICAL','reason': 'Database exposed publicly'},
    '5432': {'service': 'PostgreSQL','risk':'CRITICAL','reason':'Database exposed publicly'},
    '6379': {'service': 'Redis',  'risk': 'CRITICAL','reason': 'Often no auth by default'},
    '27017':{'service': 'MongoDB','risk': 'CRITICAL','reason': 'Often no auth by default'},
    '3389': {'service': 'RDP',    'risk': 'HIGH',   'reason': 'Remote desktop exposed'},
    '8080': {'service': 'HTTP-alt','risk':'MEDIUM',  'reason': 'Dev server exposed'},
}

def check_vulnerabilities(nmap_results):
    print(f"[*] Checking for vulnerabilities...")
    
    findings = []
    
    for port_info in nmap_results.get('open_ports', []):
        port = port_info['port']
        service = port_info['service'].lower()
        version = port_info['version'].lower()
        
        # check risky ports
        if port in RISKY_PORTS:
            risk = RISKY_PORTS[port]
            findings.append({
                'port': port,
                'severity': risk['risk'],
                'cve': 'N/A',
                'description': risk['reason'],
                'service': risk['service']
            })
        
        # check vulnerable versions
        for software, vulns in VULNERABLE_VERSIONS.items():
            if software in service or software in version:
                for vuln in vulns:
                    if vuln['version'] in version:
                        findings.append({
                            'port': port,
                            'severity': vuln['severity'],
                            'cve': vuln['cve'],
                            'description': vuln['description'],
                            'service': service
                        })
    
    # sort by severity
    severity_order = {'CRITICAL': 0, 'HIGH': 1, 'MEDIUM': 2, 'LOW': 3}
    findings.sort(key=lambda x: severity_order.get(x['severity'], 4))
    
    print(f"[+] Found {len(findings)} potential issues")
    return findings
