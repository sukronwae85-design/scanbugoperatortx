#!/usr/bin/env python3
"""
Subdomain Scanner Module
"""

import socket
import requests
import concurrent.futures
from tldextract import extract

class SubdomainScanner:
    def __init__(self, domain):
        self.domain = domain
        self.found_subdomains = []
        self.common_subdomains = [
            'www', 'mail', 'ftp', 'admin', 'blog', 
            'api', 'dev', 'test', 'portal', 'secure',
            'webmail', 'cpanel', 'whm', 'webdisk', 'ns1',
            'ns2', 'ns3', 'ns4', 'mx', 'mail2',
            'shop', 'store', 'app', 'mobile', 'm',
            'support', 'help', 'forum', 'community',
            'wiki', 'docs', 'status', 'monitor', 'blog'
        ]
        
    def scan(self):
        """Scan subdomains"""
        print(f"🔎 Scanning subdomains for: {self.domain}")
        
        # Method 1: Common subdomains
        subdomains_to_check = [f"{sub}.{self.domain}" for sub in self.common_subdomains]
        
        # Method 2: Add domain variations
        domain_parts = self.domain.split('.')
        if len(domain_parts) > 1:
            base_domain = domain_parts[-2]
            subdomains_to_check.extend([
                f"www.{base_domain}.com",
                f"mail.{base_domain}.com",
                f"admin.{base_domain}.com"
            ])
        
        # Multi-threaded scanning
        with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
            futures = {executor.submit(self.check_subdomain, subdomain): subdomain 
                      for subdomain in subdomains_to_check}
            
            for future in concurrent.futures.as_completed(futures):
                subdomain = futures[future]
                try:
                    if future.result():
                        self.found_subdomains.append(subdomain)
                        print(f"  ✅ Found: {subdomain}")
                except:
                    pass
        
        return self.found_subdomains
    
    def check_subdomain(self, subdomain):
        """Check if subdomain exists"""
        try:
            socket.gethostbyname(subdomain)
            return True
        except:
            try:
                # Try HTTPS request
                requests.get(f"https://{subdomain}", timeout=3, verify=False)
                return True
            except:
                try:
                    # Try HTTP request
                    requests.get(f"http://{subdomain}", timeout=3)
                    return True
                except:
                    return False
    
    def save_results(self, filename):
        """Save results to file"""
        with open(filename, 'w') as f:
            f.write(f"Subdomain Scan Results for {self.domain}\n")
            f.write("="*50 + "\n")
            for sub in self.found_subdomains:
                f.write(f"{sub}\n")
        
        print(f"📁 Results saved to: {filename}")
        return len(self.found_subdomains)

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("Usage: python3 subdomain_scanner.py <domain>")
        sys.exit(1)
    
    scanner = SubdomainScanner(sys.argv[1])
    results = scanner.scan()
    
    print(f"\n📊 Summary: Found {len(results)} subdomains")
    if results:
        print("List of subdomains:")
        for sub in results:
            print(f"  • {sub}")
    
    # Save results
    import os
    scan_dir = os.path.expanduser("~/scan_results")
    os.makedirs(scan_dir, exist_ok=True)
    
    filename = f"{scan_dir}/subdomains_{sys.argv[1]}.txt"
    scanner.save_results(filename)