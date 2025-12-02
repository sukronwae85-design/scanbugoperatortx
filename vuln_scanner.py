#!/usr/bin/env python3
"""
Vulnerability Scanner Module
"""

import requests
import re
from urllib.parse import urlparse, urljoin

class VulnerabilityScanner:
    def __init__(self, url):
        self.url = url
        self.vulnerabilities = []
        
        # Common vulnerability patterns
        self.vuln_patterns = {
            'sql_injection': [
                r"sql.*syntax.*error",
                r"warning.*mysql",
                r"unclosed quotation mark",
                r"you have an error in your sql syntax"
            ],
            'xss': [
                r"<script>",
                r"alert\(",
                r"onerror=",
                r"onload="
            ],
            'path_traversal': [
                r"\.\./",
                r"\.\.\\",
                r"etc/passwd",
                r"boot\.ini"
            ],
            'information_disclosure': [
                r"phpinfo\(\)",
                r"<title>Index of /",
                r"directory listing",
                r"server at.*port"
            ]
        }
    
    def scan(self):
        """Scan for vulnerabilities"""
        print(f"⚡ Scanning vulnerabilities for: {self.url}")
        
        # Check URL format
        parsed = urlparse(self.url)
        if not parsed.scheme:
            self.url = f"http://{self.url}"
            parsed = urlparse(self.url)
        
        domain = parsed.netloc
        print(f"  Domain: {domain}")
        
        # 1. Check for common files
        self.check_common_files()
        
        # 2. Check for sensitive directories
        self.check_sensitive_dirs()
        
        # 3. Check for open redirects
        self.check_open_redirect()
        
        # 4. Check for CORS misconfiguration
        self.check_cors()
        
        # 5. Check for security headers
        self.check_headers()
        
        # 6. Test for SQL injection
        self.test_sql_injection()
        
        # 7. Test for XSS
        self.test_xss()
        
        self.print_results()
        return self.vulnerabilities
    
    def check_common_files(self):
        """Check for common sensitive files"""
        common_files = [
            '/robots.txt',
            '/sitemap.xml',
            '/.git/HEAD',
            '/.env',
            '/config.php',
            '/wp-config.php',
            '/phpinfo.php',
            '/admin.php',
            '/test.php',
            '/backup.zip',
            '/error_log'
        ]
        
        for file in common_files:
            test_url = urljoin(self.url, file)
            try:
                response = requests.get(test_url, timeout=5, verify=False)
                if response.status_code == 200:
                    size = len(response.content)
                    if size > 0:
                        self.vulnerabilities.append({
                            'type': 'information_disclosure',
                            'severity': 'medium',
                            'description': f'Found sensitive file: {file}',
                            'url': test_url
                        })
                        print(f"  ⚠️ Found: {file}")
            except:
                pass
    
    def check_sensitive_dirs(self):
        """Check for sensitive directories"""
        sensitive_dirs = [
            '/admin/',
            '/administrator/',
            '/wp-admin/',
            '/backup/',
            '/config/',
            '/database/',
            '/logs/',
            '/tmp/',
            '/test/',
            '/debug/'
        ]
        
        for directory in sensitive_dirs:
            test_url = urljoin(self.url, directory)
            try:
                response = requests.get(test_url, timeout=5, verify=False)
                if response.status_code == 200:
                    # Check if it's directory listing
                    if 'Index of' in response.text or '<title>Index of' in response.text:
                        self.vulnerabilities.append({
                            'type': 'information_disclosure',
                            'severity': 'high',
                            'description': f'Directory listing enabled: {directory}',
                            'url': test_url
                        })
                        print(f"  ⚠️ Directory listing: {directory}")
            except:
                pass
    
    def check_open_redirect(self):
        """Check for open redirect vulnerability"""
        redirect_params = ['url', 'redirect', 'next', 'return', 'r', 'u']
        
        for param in redirect_params:
            test_url = f"{self.url}?{param}=https://evil.com"
            try:
                response = requests.get(test_url, timeout=5, verify=False, allow_redirects=False)
                if response.status_code in [301, 302, 307, 308]:
                    location = response.headers.get('Location', '')
                    if 'evil.com' in location or '//evil.com' in location:
                        self.vulnerabilities.append({
                            'type': 'open_redirect',
                            'severity': 'medium',
                            'description': f'Open redirect via parameter: {param}',
                            'url': test_url
                        })
                        print(f"  ⚠️ Open redirect: {param}")
            except:
                pass
    
    def check_cors(self):
        """Check for CORS misconfiguration"""
        try:
            headers = {
                'Origin': 'https://evil.com'
            }
            response = requests.get(self.url, headers=headers, timeout=5, verify=False)
            
            cors_header = response.headers.get('Access-Control-Allow-Origin', '')
            if cors_header == '*' or 'evil.com' in cors_header:
                self.vulnerabilities.append({
                    'type': 'cors_misconfiguration',
                    'severity': 'medium',
                    'description': 'CORS misconfiguration - allows any origin',
                    'url': self.url
                })
                print(f"  ⚠️ CORS misconfiguration")
                
        except:
            pass
    
    def check_headers(self):
        """Check security headers"""
        try:
            response = requests.get(self.url, timeout=5, verify=False)
            headers = response.headers
            
            # Check for missing security headers
            security_headers = [
                'Content-Security-Policy',
                'X-Frame-Options',
                'X-Content-Type-Options',
                'Strict-Transport-Security'
            ]
            
            missing = []
            for header in security_headers:
                if header not in headers:
                    missing.append(header)
            
            if missing:
                self.vulnerabilities.append({
                    'type': 'security_headers',
                    'severity': 'low',
                    'description': f'Missing security headers: {", ".join(missing)}',
                    'url': self.url
                })
                print(f"  ⚠️ Missing headers: {len(missing)}")
                
        except:
            pass
    
    def test_sql_injection(self):
        """Test for SQL injection"""
        # Simple test with single quote
        test_url = f"{self.url}?id=1'"
        try:
            response = requests.get(test_url, timeout=5, verify=False)
            content = response.text.lower()
            
            for pattern in self.vuln_patterns['sql_injection']:
                if re.search(pattern, content):
                    self.vulnerabilities.append({
                        'type': 'sql_injection',
                        'severity': 'critical',
                        'description': 'Possible SQL injection vulnerability',
                        'url': test_url
                    })
                    print(f"  ⚠️ Possible SQL injection")
                    break
                    
        except:
            pass
    
    def test_xss(self):
        """Test for XSS vulnerability"""
        test_payload = '<script>alert("XSS")</script>'
        test_url = f"{self.url}?q={test_payload}"
        
        try:
            response = requests.get(test_url, timeout=5, verify=False)
            content = response.text
            
            if test_payload in content:
                self.vulnerabilities.append({
                    'type': 'xss',
                    'severity': 'high',
                    'description': 'Possible XSS vulnerability',
                    'url': test_url
                })
                print(f"  ⚠️ Possible XSS")
                
        except:
            pass
    
    def print_results(self):
        """Print scan results"""
        print(f"\n📊 VULNERABILITY SCAN RESULTS:")
        print(f"  URL: {self.url}")
        print(f"  Vulnerabilities found: {len(self.vulnerabilities)}")
        
        if self.vulnerabilities:
            print(f"\n  🎯 DETAILS:")
            for vuln in self.vulnerabilities:
                severity_emoji = {
                    'critical': '🔴',
                    'high': '🟠',
                    'medium': '🟡',
                    'low': '🟢'
                }.get(vuln['severity'], '⚪')
                
                print(f"    {severity_emoji} [{vuln['severity'].upper()}] {vuln['type']}")
                print(f"       Description: {vuln['description']}")
                if 'url' in vuln:
                    print(f"       URL: {vuln['url']}")
                print()
        else:
            print(f"\n  ✅ No vulnerabilities found!")

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("Usage: python3 vuln_scanner.py <url>")
        print("Example: python3 vuln_scanner.py https://example.com")
        sys.exit(1)
    
    scanner = VulnerabilityScanner(sys.argv[1])
    results = scanner.scan()
    
    # Save results
    import os
    scan_dir = os.path.expanduser("~/scan_results")
    os.makedirs(scan_dir, exist_ok=True)
    
    parsed = urlparse(sys.argv[1])
    domain = parsed.netloc or parsed.path
    if not domain:
        domain = "unknown"
    
    filename = f"{scan_dir}/vuln_{domain}.txt"
    
    with open(filename, 'w') as f:
        f.write(f"Vulnerability Scan Results\n")
        f.write("="*50 + "\n")
        f.write(f"Target: {sys.argv[1]}\n")
        f.write(f"Vulnerabilities Found: {len(results)}\n\n")
        
        if results:
            f.write("VULNERABILITIES:\n")
            for vuln in results:
                f.write(f"\n[{vuln['severity'].upper()}] {vuln['type']}\n")
                f.write(f"Description: {vuln['description']}\n")
                if 'url' in vuln:
                    f.write(f"URL: {vuln['url']}\n")
                f.write("-" * 40 + "\n")
        else:
            f.write("\n✅ No vulnerabilities found!\n")
    
    print(f"\n📁 Results saved to: {filename}")