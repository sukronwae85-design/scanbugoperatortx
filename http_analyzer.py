#!/usr/bin/env python3
"""
HTTP Header Analyzer Module
"""

import requests
import ssl
import socket
from urllib.parse import urlparse

class HTTPAnalyzer:
    def __init__(self, url):
        self.url = url
        self.results = {}
        
    def analyze(self):
        """Analyze HTTP headers and SSL"""
        print(f"📊 Analyzing: {self.url}")
        
        # Parse URL
        parsed = urlparse(self.url)
        domain = parsed.netloc or parsed.path
        
        if not domain:
            print(f"  ❌ Invalid URL: {self.url}")
            return self.results
        
        # Ensure URL has scheme
        if not parsed.scheme:
            self.url = f"http://{self.url}"
            parsed = urlparse(self.url)
        
        print(f"  Domain: {domain}")
        
        # Check HTTP
        http_result = self.check_http()
        
        # Check HTTPS if available
        https_result = {}
        if parsed.scheme != 'https':
            https_url = f"https://{domain}"
            https_result = self.check_https(https_url)
        
        # Merge results
        self.results = {
            'url': self.url,
            'domain': domain,
            'http': http_result,
            'https': https_result if https_result else None,
            'security_headers': self.check_security_headers(http_result.get('headers', {}))
        }
        
        self.print_results()
        return self.results
    
    def check_http(self):
        """Check HTTP response"""
        result = {
            'status_code': None,
            'headers': {},
            'server': None,
            'redirects': []
        }
        
        try:
            response = requests.get(
                self.url,
                timeout=10,
                allow_redirects=True,
                verify=False
            )
            
            result['status_code'] = response.status_code
            result['headers'] = dict(response.headers)
            result['server'] = response.headers.get('Server', 'Unknown')
            
            # Check redirects
            if response.history:
                result['redirects'] = [resp.url for resp in response.history]
            
        except requests.exceptions.SSLError:
            result['error'] = 'SSL Error'
        except requests.exceptions.ConnectionError:
            result['error'] = 'Connection Error'
        except requests.exceptions.Timeout:
            result['error'] = 'Timeout'
        except Exception as e:
            result['error'] = str(e)
        
        return result
    
    def check_https(self, https_url):
        """Check HTTPS/SSL"""
        result = {
            'available': False,
            'ssl_valid': False,
            'ssl_info': {}
        }
        
        try:
            response = requests.get(https_url, timeout=5, verify=True)
            result['available'] = True
            result['ssl_valid'] = True
            result['status_code'] = response.status_code
            
            # Get SSL certificate info
            try:
                hostname = urlparse(https_url).netloc
                ctx = ssl.create_default_context()
                with ctx.wrap_socket(socket.socket(), server_hostname=hostname) as s:
                    s.connect((hostname, 443))
                    cert = s.getpeercert()
                    
                    result['ssl_info'] = {
                        'issuer': dict(x[0] for x in cert.get('issuer', [])),
                        'subject': dict(x[0] for x in cert.get('subject', [])),
                        'version': cert.get('version'),
                        'notBefore': cert.get('notBefore'),
                        'notAfter': cert.get('notAfter')
                    }
            except:
                pass
                
        except requests.exceptions.SSLError:
            result['available'] = True
            result['ssl_valid'] = False
            result['error'] = 'Invalid SSL Certificate'
        except:
            result['available'] = False
        
        return result
    
    def check_security_headers(self, headers):
        """Check important security headers"""
        security_headers = {
            'Content-Security-Policy': {'status': 'missing', 'value': None},
            'X-Frame-Options': {'status': 'missing', 'value': None},
            'X-Content-Type-Options': {'status': 'missing', 'value': None},
            'X-XSS-Protection': {'status': 'missing', 'value': None},
            'Strict-Transport-Security': {'status': 'missing', 'value': None},
            'Referrer-Policy': {'status': 'missing', 'value': None},
            'Permissions-Policy': {'status': 'missing', 'value': None}
        }
        
        for header, info in security_headers.items():
            if header in headers:
                info['status'] = 'present'
                info['value'] = headers[header]
        
        return security_headers
    
    def print_results(self):
        """Print formatted results"""
        print(f"\n📋 HTTP ANALYSIS RESULTS:")
        print(f"  URL: {self.results['url']}")
        
        http = self.results.get('http', {})
        if 'status_code' in http:
            status_emoji = "✅" if http['status_code'] == 200 else "⚠️"
            print(f"  HTTP Status: {status_emoji} {http['status_code']}")
        
        if 'server' in http and http['server']:
            print(f"  Server: {http['server']}")
        
        # Security headers summary
        security = self.results.get('security_headers', {})
        print(f"\n  🔐 SECURITY HEADERS:")
        
        present_count = 0
        for header, info in security.items():
            if info['status'] == 'present':
                present_count += 1
                print(f"    ✅ {header}: {info['value'][:30]}...")
            else:
                print(f"    ❌ {header}: Missing")
        
        print(f"\n  📊 Security Score: {present_count}/{len(security)}")
        
        # HTTPS info
        https = self.results.get('https')
        if https:
            if https.get('available'):
                ssl_status = "✅ Valid" if https.get('ssl_valid') else "⚠️ Invalid"
                print(f"\n  🔒 HTTPS: Available ({ssl_status})")
            else:
                print(f"\n  🔒 HTTPS: Not Available")

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("Usage: python3 http_analyzer.py <url>")
        print("Example: python3 http_analyzer.py https://example.com")
        sys.exit(1)
    
    analyzer = HTTPAnalyzer(sys.argv[1])
    results = analyzer.analyze()
    
    # Save results
    import os
    import json
    scan_dir = os.path.expanduser("~/scan_results")
    os.makedirs(scan_dir, exist_ok=True)
    
    domain = results.get('domain', 'unknown')
    filename = f"{scan_dir}/http_{domain}.txt"
    
    with open(filename, 'w') as f:
        f.write(f"HTTP Analysis Results\n")
        f.write("="*50 + "\n")
        f.write(f"URL: {results['url']}\n")
        f.write(f"Domain: {results['domain']}\n\n")
        
        # HTTP info
        http = results.get('http', {})
        if 'status_code' in http:
            f.write(f"HTTP Status Code: {http['status_code']}\n")
        
        if 'server' in http:
            f.write(f"Server: {http['server']}\n")
        
        # Headers
        if 'headers' in http and http['headers']:
            f.write("\nHTTP Headers:\n")
            for key, value in http['headers'].items():
                f.write(f"  {key}: {value}\n")
        
        # Security headers
        security = results.get('security_headers', {})
        f.write("\nSecurity Headers:\n")
        for header, info in security.items():
            status = "✓" if info['status'] == 'present' else "✗"
            f.write(f"  {status} {header}")
            if info['value']:
                f.write(f": {info['value']}")
            f.write("\n")
    
    print(f"\n📁 Results saved to: {filename}")