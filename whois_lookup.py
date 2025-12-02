#!/usr/bin/env python3
"""
WHOIS Lookup Module
"""

import socket
import subprocess
import re

class WhoisLookup:
    def __init__(self, target):
        self.target = target
        
    def lookup(self):
        """Perform WHOIS lookup"""
        print(f"📄 WHOIS lookup for: {self.target}")
        
        result = {
            'target': self.target,
            'registrar': 'Unknown',
            'creation_date': 'Unknown',
            'expiration_date': 'Unknown',
            'name_servers': [],
            'status': 'Unknown'
        }
        
        try:
            # Use system whois command
            whois_output = subprocess.check_output(
                ['whois', self.target],
                stderr=subprocess.STDOUT,
                universal_newlines=True
            )
            
            # Parse WHOIS output
            result.update(self.parse_whois_output(whois_output))
            
        except subprocess.CalledProcessError as e:
            result['error'] = str(e.output)
        except Exception as e:
            result['error'] = str(e)
        
        self.print_results(result)
        return result
    
    def parse_whois_output(self, output):
        """Parse WHOIS output"""
        parsed = {}
        
        # Common WHOIS patterns
        patterns = {
            'registrar': r'Registrar:\s*(.+)',
            'creation_date': r'Creation Date:\s*(.+)',
            'expiration_date': r'Expiration Date:\s*(.+)',
            'updated_date': r'Updated Date:\s*(.+)',
            'name_servers': r'Name Server:\s*(.+)',
            'status': r'Status:\s*(.+)'
        }
        
        # Alternative patterns
        alt_patterns = {
            'registrar': r'Registrar:\s*\n.*Organization:\s*(.+)',
            'creation_date': r'created:\s*(.+)',
            'expiration_date': r'paid-till:\s*(.+)',
            'name_servers': r'nserver:\s*(.+)'
        }
        
        # Try primary patterns
        for key, pattern in patterns.items():
            match = re.search(pattern, output, re.IGNORECASE)
            if match:
                if key == 'name_servers':
                    # Get all name servers
                    all_matches = re.findall(pattern, output, re.IGNORECASE)
                    parsed[key] = [m.strip().upper() for m in all_matches]
                else:
                    parsed[key] = match.group(1).strip()
        
        # If not found, try alternative patterns
        if 'registrar' not in parsed:
            for key, pattern in alt_patterns.items():
                match = re.search(pattern, output, re.IGNORECASE)
                if match:
                    parsed[key] = match.group(1).strip()
        
        # If still no registrar, try to extract from raw output
        if 'registrar' not in parsed:
            lines = output.split('\n')
            for line in lines:
                if 'registrar' in line.lower():
                    parsed['registrar'] = line.split(':')[-1].strip()
                    break
        
        # Clean up name servers
        if 'name_servers' in parsed and isinstance(parsed['name_servers'], list):
            # Remove duplicates and sort
            parsed['name_servers'] = sorted(list(set(parsed['name_servers'])))
        
        return parsed
    
    def print_results(self, result):
        """Print formatted results"""
        print(f"\n📋 WHOIS RESULTS:")
        print(f"  Target: {result['target']}")
        
        if 'registrar' in result and result['registrar'] != 'Unknown':
            print(f"  Registrar: {result['registrar']}")
        
        if 'creation_date' in result:
            print(f"  Created: {result['creation_date']}")
        
        if 'expiration_date' in result:
            print(f"  Expires: {result['expiration_date']}")
        
        if 'name_servers' in result and result['name_servers']:
            print(f"  Name Servers:")
            for ns in result['name_servers'][:4]:  # Show first 4
                print(f"    • {ns}")
            if len(result['name_servers']) > 4:
                print(f"    • ... and {len(result['name_servers']) - 4} more")
        
        if 'status' in result and result['status'] != 'Unknown':
            print(f"  Status: {result['status']}")
        
        if 'error' in result:
            print(f"  Error: {result['error'][:100]}...")

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("Usage: python3 whois_lookup.py <domain>")
        sys.exit(1)
    
    lookup = WhoisLookup(sys.argv[1])
    results = lookup.lookup()
    
    # Save results
    import os
    scan_dir = os.path.expanduser("~/scan_results")
    os.makedirs(scan_dir, exist_ok=True)
    
    filename = f"{scan_dir}/whois_{sys.argv[1]}.txt"
    with open(filename, 'w') as f:
        f.write(f"WHOIS Lookup Results\n")
        f.write("="*50 + "\n")
        f.write(f"Target: {results['target']}\n")
        
        for key, value in results.items():
            if key not in ['target', 'error']:
                if isinstance(value, list):
                    f.write(f"{key.title()}:\n")
                    for item in value:
                        f.write(f"  • {item}\n")
                else:
                    f.write(f"{key.title()}: {value}\n")
        
        if 'error' in results:
            f.write(f"\nError: {results['error']}\n")
    
    print(f"\n📁 Results saved to: {filename}")