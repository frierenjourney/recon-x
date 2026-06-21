import sqlite3
import os

DB_FILE = 'scans.db'

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    
    c.execute('''CREATE TABLE IF NOT EXISTS scans (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        domain TEXT NOT NULL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        status TEXT,
        findings_count INTEGER,
        critical_count INTEGER
    )''')
    
    conn.commit()
    conn.close()

def add_scan(domain, status, findings_count, critical_count):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    
    c.execute('INSERT INTO scans (domain, status, findings_count, critical_count) VALUES (?, ?, ?, ?)',
              (domain, status, findings_count, critical_count))
    
    conn.commit()
    conn.close()

def get_scan_history():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    
    c.execute('SELECT * FROM scans ORDER BY timestamp DESC LIMIT 20')
    results = c.fetchall()
    
    conn.close()
    return results

if __name__ == '__main__':
    init_db()
    print('[+] Database initialized')
