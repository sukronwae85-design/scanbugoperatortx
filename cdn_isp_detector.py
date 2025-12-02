#!/usr/bin/env python3
"""
CDN & ISP Detector Module
Support for Indonesian ISPs
"""

import socket
import requests
import ipwhois
import re

class CDNISPDetector:
    def __init__(self, target):
        self.target = target
        self.ip = None
        self.cdn = "Unknown"
        self.isp = "Unknown"
        
        # Database ISP Indonesia
        self.isp_database = {
            'TELKOM': {
                'ip_ranges': ['180.241.', '180.242.', '180.243.', '180.244.', '180.250.', '180.251.', '180.252.', '180.253.'],
                'names': ['Telkom Indonesia', 'INDIHOME']
            },
            'XL': {
                'ip_ranges': ['110.136.', '110.137.', '110.138.', '110.139.'],
                'names': ['XL Axiata']
            },
            'TRI': {
                'ip_ranges': ['120.160.', '120.161.', '120.162.', '120.163.'],
                'names': ['3 (Three)', 'Tri Indonesia']
            },
            'SMARTFREN': {
                'ip_ranges': ['103.78.', '103.79.', '103.80.', '103.81.'],
                'names': ['Smartfren']
            },
            'BIZNET': {
                'ip_ranges': ['103.11.', '103.12.', '103.13.', '103.14.'],
                'names': ['Biznet Networks']
            },
            'CBN': {
                'ip_ranges': ['103.147.', '103.148.', '103.149.'],
                'names': ['CBN']
            },
            'MYREPUBLIC': {
                'ip_ranges': ['103.26.', '103.27.', '103.28.'],
                'names': ['MyRepublic']
            },
            'FIRSTMEDIA': {
                'ip_ranges': ['175.176.', '175.177.', '175.178.'],
                'names': ['First Media']
            },
            'MNC': {
                'ip_ranges': ['202.152.', '202.153.', '202.154.'],
                'names': ['MNC Play']
            }
        }
        
        # Database CDN
        self.cdn_database = {
            'CLOUDFLARE': ['cloudflare.com', 'ns.cloudflare.com', 'cf-', 'cloudflare'],
            'AKAMAI': ['akamai.net', 'akamaiedge.net', 'akamaitechnologies'],
            'FASTLY': ['fastly.net', 'fastly'],
            'AMAZON CLOUDFRONT': ['cloudfront.net', 'aws', 'amazonaws'],
            'GOOGLE CLOUD CDN': ['googleusercontent.com', 'c.google.com', 'google'],
            'MICROSOFT AZURE': ['azureedge.net', 'azure', 'microsoft'],
            'BUNNY CDN': ['b-cdn.net', 'bunnycdn'],
            'CDN77': ['cdn77.org', 'cdn77'],
            'KEYCDN': ['kxcdn.com', 'keycdn'],
            'STACKPATH': ['stackpathcdn.com', 'stackpath']
        }
    
    def detect(self):
        """Detect CDN and ISP"""
        print(f"🌐 Detecting CDN & ISP for: {self.target}")
        
        # Get IP address
        self.get_ip()
        
        if not self.ip:
            return {'cdn': 'Unknown', 'isp': 'Unknown', 'ip': None}
        
        # Detect CDN
        self.detect_cdn()
        
        # Detect ISP
        self.detect_isp()
        
        # Get WHOIS info
        whois_info = self.get_whois()
        
        result = {
            'target': self.target,
            'ip': self.ip,
            'cdn': self.cdn,
            'isp': self.isp,
            'whois': whois_info
        }
        
        self.print_results(result)
        return result
    
    def get_ip(self):
        """Get IP address from domain"""
        try:
            self.ip = socket.gethostbyname(self.target)
            print(f"  IP Address: {self.ip}")
        except:
            # Check if it's already an IP
            if re.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$', self.target):
                self.ip = self.target
                print(f"  IP Address: {self.ip}")
            else:
                print(f"  ❌ Cannot resolve IP for: {self.target}")
    
    def detect_cdn(self):
        """Detect CDN provider"""
        print(f"  Checking CDN...")
        
        # Method 1: Check via DNS
        try:
            cname_records = socket.gethostbyaddr(self.ip)
            hostname = cname_records[0].lower()
            
            for cdn, patterns in self.cdn_database.items():
                for pattern in patterns:
                    if pattern.lower() in hostname:
                        self.cdn = cdn
                        return
        except:
            pass
        
        # Method 2: Check via HTTP headers
        try:
            response = requests.get(f"http://{self.target}", timeout=5, verify=False)
            headers = str(response.headers).lower()
            server = response.headers.get('Server', '').lower()
            
            for cdn, patterns in self.cdn_database.items():
                for pattern in patterns:
                    pattern_lower = pattern.lower()
                    if pattern_lower in headers or pattern_lower in server:
                        self.cdn = cdn
                        return
        except:
            pass
        
        # Method 3: Check common CDN IPs
        cdn_ip_ranges = {
            'CLOUDFLARE': ['104.', '172.', '198.', '141.', '173.'],
            'AKAMAI': ['23.', '95.', '184.', '2.'],
            'FASTLY': ['151.', '199.', '23.']
        }
        
        for cdn, ranges in cdn_ip_ranges.items():
            for range_start in ranges:
                if self.ip.startswith(range_start):
                    self.cdn = cdn
                    return
    
    def detect_isp(self):
        """Detect ISP provider"""
        print(f"  Checking ISP...")
        
        # Check Indonesian ISPs
        for isp_name, isp_data in self.isp_database.items():
            for ip_range in isp_data['ip_ranges']:
                if self.ip.startswith(ip_range):
                    self.isp = isp_name
                    return
        
        # If not Indonesian ISP, try to get from WHOIS
        try:
            obj = ipwhois.IPWhois(self.ip)
            results = obj.lookup_rdap()
            asn_desc = results.get('asn_description', '').upper()
            
            # Try to identify ISP from ASN description
            for isp_name, isp_data in self.isp_database.items():
                for name in isp_data['names']:
                    if name.upper() in asn_desc:
                        self.isp = isp_name
                        return
            
            # If not found, use ASN description
            if asn_desc:
                self.isp = asn_desc[:50]  # Limit length
        except:
            pass
    
    def get_whois(self):
        """Get WHOIS information"""
        try:
            obj = ipwhois.IPWhois(self.ip)
            results = obj.lookup_rdap()
            
            return {
                'asn': results.get('asn', 'N/A'),
                'asn_description': results.get('asn_description', 'N/A'),
                'network': results.get('network', {}).get('name', 'N/A')
            }
        except:
            return {'error': 'WHOIS lookup failed'}
    
    def print_results(self, result):
        """Print formatted results"""
        print(f"\n📊 DETECTION RESULTS:")
        print(f"  Target: {result['target']}")
        print(f"  IP Address: {result['ip']}")
        print(f"  CDN Provider: {result['cdn']}")
        print(f"  ISP Provider: {result['isp']}")
        
        if 'whois' in result and 'asn_description' in result['whois']:
            print(f"  ASN Description: {result['whois']['asn_description']}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("Usage: python3 cdn_isp_detector.py <domain/ip>")
        sys.exit(1)
    
    detector = CDNISPDetector(sys.argv[1])
    results = detector.detect()
    
    # Save results
    import os
    scan_dir = os.path.expanduser("~/scan_results")
    os.makedirs(scan_dir, exist_ok=True)
    
    filename = f"{scan_dir}/cdn_isp_{sys.argv[1]}.txt"
    with open(filename, 'w') as f:
        f.write(f"CDN & ISP Detection Results\n")
        f.write("="*50 + "\n")
        f.write(f"Target: {results['target']}\n")
        f.write(f"IP: {results['ip']}\n")
        f.write(f"CDN: {results['cdn']}\n")
        f.write(f"ISP: {results['isp']}\n")
        if 'whois' in results:
            f.write(f"ASN: {results['whois'].get('asn', 'N/A')}\n")
            f.write(f"Network: {results['whois'].get('network', 'N/A')}\n")
    
    print(f"\n📁 Results saved to: {filename}")