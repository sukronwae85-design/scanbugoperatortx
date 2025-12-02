#!/usr/bin/env python3
"""
Port Scanner Module
"""

import socket
import concurrent.futures
from datetime import datetime

class PortScanner:
    def __init__(self, target):
        self.target = target
        self.open_ports = []
        
        # Common ports to scan
        self.common_ports = [
            21,    # FTP
            22,    # SSH
            23,    # Telnet
            25,    # SMTP
            53,    # DNS
            80,    # HTTP
            110,   # POP3
            111,   # RPC
            135,   # MSRPC
            139,   # NetBIOS
            143,   # IMAP
            443,   # HTTPS
            445,   # SMB
            993,   # IMAPS
            995,   # POP3S
            1723,  # PPTP
            3306,  # MySQL
            3389,  # RDP
            5432,  # PostgreSQL
            5900,  # VNC
            8080,  # HTTP Proxy
            8443,  # HTTPS Alt
            27017, # MongoDB
        ]
    
    def scan(self, ports=None):
        """Scan ports"""
        if ports is None:
            ports = self.common_ports
        
        print(f"🚪 Scanning ports for: {self.target}")
        print(f"  Ports to scan: {len(ports)}")
        
        # Resolve target to IP
        try:
            ip = socket.gethostbyname(self.target)
            print(f"  IP Address: {ip}")
        except:
            print(f"  ❌ Cannot resolve: {self.target}")
            return self.open_ports
        
        # Multi-threaded scanning
        with concurrent.futures.ThreadPoolExecutor(max_workers=50) as executor:
            futures = {executor.submit(self.scan_port, ip, port): port for port in ports}
            
            for future in concurrent.futures.as_completed(futures):
                port = futures[future]
                try:
                    result = future.result()
                    if result['status'] == 'open':
                        self.open_ports.append(result)
                        print(f"  ✅ Port {port}: OPEN - {result.get('service', 'Unknown')}")
                except:
                    pass
        
        return self.open_ports
    
    def scan_port(self, ip, port):
        """Scan individual port"""
        result = {
            'port': port,
            'status': 'closed',
            'service': self.get_service_name(port),
            'banner': ''
        }
        
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            
            # Try to connect
            connection_result = sock.connect_ex((ip, port))
            
            if connection_result == 0:
                result['status'] = 'open'
                
                # Try to get banner
                try:
                    sock.send(b'HEAD / HTTP/1.0\r\n\r\n')
                    banner = sock.recv(1024).decode('utf-8', errors='ignore')
                    if banner:
                        result['banner'] = banner[:100]  # Limit length
                except:
                    pass
                
                # Try to identify service by banner
                if result['banner']:
                    service = self.identify_service_by_banner(result['banner'])
                    if service:
                        result['service'] = service
            
            sock.close()
            
        except:
            pass
        
        return result
    
    def get_service_name(self, port):
        """Get common service name for port"""
        service_map = {
            21: 'FTP',
            22: 'SSH',
            23: 'Telnet',
            25: 'SMTP',
            53: 'DNS',
            80: 'HTTP',
            110: 'POP3',
            143: 'IMAP',
            443: 'HTTPS',
            445: 'SMB',
            3306: 'MySQL',
            3389: 'RDP',
            5432: 'PostgreSQL',
            5900: 'VNC',
            8080: 'HTTP Proxy',
            8443: 'HTTPS Alt'
        }
        
        return service_map.get(port, 'Unknown')
    
    def identify_service_by_banner(self, banner):
        """Identify service from banner"""
        banner_lower = banner.lower()
        
        if 'apache' in banner_lower:
            return 'Apache'
        elif 'nginx' in banner_lower:
            return 'Nginx'
        elif 'iis' in banner_lower:
            return 'IIS'
        elif 'openbsd' in banner_lower:
            return 'OpenBSD'
        elif 'smtp' in banner_lower:
            return 'SMTP'
        elif 'ssh' in banner_lower:
            return 'SSH'
        elif 'ftp' in banner_lower:
            return 'FTP'
        elif 'mysql' in banner_lower:
            return 'MySQL'
        elif 'postgresql' in banner_lower:
            return 'PostgreSQL'
        
        return None
    
    def print_summary(self):
        """Print scan summary"""
        print(f"\n📊 PORT SCAN SUMMARY:")
        print(f"  Target: {self.target}")
        print(f"  Open ports: {len(self.open_ports)}")
        
        if self.open_ports:
            print(f"  List of open ports:")
            for port_info in self.open_ports:
                print(f"    • Port {port_info['port']}: {port_info['service']}")
                
                if port_info['banner']:
                    banner_preview = port_info['banner'].split('\n')[0][:50]
                    print(f"      Banner: {banner_preview}...")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python3 port_scanner.py <domain/ip> [port1,port2,...]")
        print("Example: python3 port_scanner.py example.com 80,443,8080")
        sys.exit(1)
    
    target = sys.argv[1]
    
    # Parse ports if provided
    ports = None
    if len(sys.argv) > 2:
        try:
            ports = [int(p.strip()) for p in sys.argv[2].split(',')]
        except:
            print("Using common ports...")
            ports = None
    
    scanner = PortScanner(target)
    results = scanner.scan(ports)
    scanner.print_summary()
    
    # Save results
    import os
    scan_dir = os.path.expanduser("~/scan_results")
    os.makedirs(scan_dir, exist_ok=True)
    
    filename = f"{scan_dir}/ports_{target}.txt"
    with open(filename, 'w') as f:
        f.write(f"Port Scan Results\n")
        f.write("="*50 + "\n")
        f.write(f"Target: {target}\n")
        f.write(f"Scan Time: {datetime.now()}\n")
        f.write(f"Open Ports: {len(results)}\n\n")
        
        if results:
            f.write("OPEN PORTS:\n")
            for port_info in results:
                f.write(f"Port {port_info['port']} - {port_info['service']}\n")
                if port_info['banner']:
                    f.write(f"Banner: {port_info['banner'][:200]}\n")
                f.write("-" * 30 + "\n")
    
    print(f"\n📁 Results saved to: {filename}")