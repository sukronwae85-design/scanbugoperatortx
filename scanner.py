#!/usr/bin/env python3
"""
Bug Hunter Scanner - Main Module
Author: sukronwae85
"""

import os
import sys
import socket
import requests
import json
import time
from datetime import datetime
from modules.subdomain_scanner import SubdomainScanner
from modules.cdn_isp_detector import CDNISPDetector
from modules.whois_lookup import WhoisLookup
from modules.port_scanner import PortScanner
from modules.http_analyzer import HTTPAnalyzer

class BugHunterScanner:
    def __init__(self, domain):
        self.domain = domain
        self.results = {
            'domain': domain,
            'scan_date': str(datetime.now()),
            'subdomains': [],
            'cdn_info': {},
            'whois_info': {},
            'ports': [],
            'http_headers': {},
            'vulnerabilities': []
        }
        
    def run_full_scan(self):
        """Jalankan scan lengkap"""
        print(f"\n🔍 [BUG HUNTER SCAN]")
        print(f"Target: {self.domain}")
        print(f"Waktu: {self.results['scan_date']}")
        print("="*50)
        
        # 1. Subdomain scan
        print("\n[1] 🎯 Scanning subdomains...")
        sub_scanner = SubdomainScanner(self.domain)
        self.results['subdomains'] = sub_scanner.scan()
        print(f"    Found: {len(self.results['subdomains'])} subdomains")
        
        # 2. CDN & ISP detection
        print("\n[2] 🌐 Detecting CDN & ISP...")
        cdn_detector = CDNISPDetector(self.domain)
        self.results['cdn_info'] = cdn_detector.detect()
        print(f"    CDN: {self.results['cdn_info'].get('cdn', 'Unknown')}")
        print(f"    ISP: {self.results['cdn_info'].get('isp', 'Unknown')}")
        
        # 3. WHOIS lookup
        print("\n[3] 📄 WHOIS lookup...")
        whois = WhoisLookup(self.domain)
        self.results['whois_info'] = whois.lookup()
        print(f"    Registrar: {self.results['whois_info'].get('registrar', 'Unknown')}")
        
        # 4. Port scan
        print("\n[4] 🚪 Scanning ports...")
        port_scanner = PortScanner(self.domain)
        self.results['ports'] = port_scanner.scan([80, 443, 8080, 8443, 21, 22, 25])
        print(f"    Open ports: {len(self.results['ports'])}")
        
        # 5. HTTP analysis
        print("\n[5] 📊 Analyzing HTTP headers...")
        http_analyzer = HTTPAnalyzer(f"http://{self.domain}")
        self.results['http_headers'] = http_analyzer.analyze()
        print(f"    Status: {self.results['http_headers'].get('status_code', 'Unknown')}")
        
        # 6. Save results
        self.save_results()
        
    def save_results(self):
        """Simpan hasil scan"""
        scan_dir = os.path.expanduser("~/scan_results")
        os.makedirs(scan_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{scan_dir}/fullscan_{self.domain}_{timestamp}.json"
        
        with open(filename, 'w') as f:
            json.dump(self.results, f, indent=4)
            
        # Buat report text
        txt_file = f"{scan_dir}/report_{self.domain}_{timestamp}.txt"
        with open(txt_file, 'w') as f:
            f.write(f"BUG HUNTER SCAN REPORT\n")
            f.write("="*50 + "\n")
            f.write(f"Domain: {self.domain}\n")
            f.write(f"Scan Date: {self.results['scan_date']}\n")
            f.write("\n" + "="*50 + "\n")
            
            f.write("\n[SUBDOMAINS]\n")
            for sub in self.results['subdomains']:
                f.write(f"  • {sub}\n")
                
            f.write("\n[CDN & ISP]\n")
            f.write(f"  CDN: {self.results['cdn_info'].get('cdn', 'N/A')}\n")
            f.write(f"  ISP: {self.results['cdn_info'].get('isp', 'N/A')}\n")
            
            f.write("\n[OPEN PORTS]\n")
            for port in self.results['ports']:
                f.write(f"  • Port {port['port']} ({port['service']})\n")
            
            f.write("\n[HTTP HEADERS]\n")
            f.write(f"  Status: {self.results['http_headers'].get('status_code', 'N/A')}\n")
            f.write(f"  Server: {self.results['http_headers'].get('server', 'N/A')}\n")
            
        print(f"\n✅ [SCAN COMPLETE]")
        print(f"📁 JSON Report: {filename}")
        print(f"📄 Text Report: {txt_file}")
        print("\n🔧 Untuk analisis lanjutan, gunakan menu utama:")
        print("   $ bugmenu")

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 scanner.py <domain>")
        print("Example: python3 scanner.py example.com")
        sys.exit(1)
        
    domain = sys.argv[1]
    scanner = BugHunterScanner(domain)
    scanner.run_full_scan()

if __name__ == "__main__":
    main()