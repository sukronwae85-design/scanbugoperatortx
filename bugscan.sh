#!/bin/bash

# ============================================
# BUG HUNTER - SCAN CEPAT
# ============================================

# Warna
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m'

# Banner
echo -e "${BLUE}"
echo "╔══════════════════════════════════════════════════╗"
echo "║               BUG HUNTER - SCAN                  ║"
echo "╚══════════════════════════════════════════════════╝"
echo -e "${NC}"

# Cek input
if [ -z "$1" ]; then
    echo -e "${RED}[!] Usage: bugscan <domain>${NC}"
    echo -e "${YELLOW}[*] Example: bugscan example.com${NC}"
    exit 1
fi

DOMAIN=$1
DATE=$(date +"%Y%m%d_%H%M%S")
SCAN_DIR="$HOME/scan_results/scan_${DOMAIN}_${DATE}"

# Buat directory
mkdir -p $SCAN_DIR

echo -e "${GREEN}[+] Target:${NC} $DOMAIN"
echo -e "${GREEN}[+] Directory:${NC} $SCAN_DIR"
echo ""

# Fungsi untuk menampilkan progress
progress() {
    echo -ne "${YELLOW}[*] $1...${NC}"
}

complete() {
    echo -e "\r${GREEN}[✓] $1${NC}"
}

# 1. Subdomain scan
progress "Subdomain scanning"
python3 $HOME/scanbug/modules/subdomain_scanner.py $DOMAIN > $SCAN_DIR/subdomains.txt
complete "Subdomain scanning"

# 2. CDN & ISP detection
progress "CDN & ISP detection"
python3 $HOME/scanbug/modules/cdn_isp_detector.py $DOMAIN > $SCAN_DIR/cdn_isp.txt
complete "CDN & ISP detection"

# 3. WHOIS lookup
progress "WHOIS lookup"
python3 $HOME/scanbug/modules/whois_lookup.py $DOMAIN > $SCAN_DIR/whois.txt
complete "WHOIS lookup"

# 4. Port scan
progress "Port scanning"
python3 $HOME/scanbug/modules/port_scanner.py $DOMAIN "80,443,8080,8443" > $SCAN_DIR/ports.txt
complete "Port scanning"

# 5. HTTP analysis
progress "HTTP header analysis"
python3 $HOME/scanbug/modules/http_analyzer.py "http://$DOMAIN" > $SCAN_DIR/http_headers.txt
complete "HTTP header analysis"

# 6. Generate report
echo ""
echo -e "${CYAN}╔══════════════════════════════════════════════════╗${NC}"
echo -e "${CYAN}║                  SCAN REPORT                     ║${NC}"
echo -e "${CYAN}╚══════════════════════════════════════════════════╝${NC}"
echo ""

# Tampilkan ringkasan
echo -e "${GREEN}📊 HASIL SCAN:${NC}"
echo -e "Domain: $DOMAIN"
echo -e "Waktu: $(date)"
echo ""

# Hitung subdomain
if [ -f "$SCAN_DIR/subdomains.txt" ]; then
    SUBS_COUNT=$(grep -c "Found:" $SCAN_DIR/subdomains.txt 2>/dev/null || echo "0")
    echo -e "Subdomains ditemukan: $SUBS_COUNT"
fi

# Info CDN
if [ -f "$SCAN_DIR/cdn_isp.txt" ]; then
    CDN=$(grep "CDN:" $SCAN_DIR/cdn_isp.txt | cut -d: -f2 | head -1)
    ISP=$(grep "ISP:" $SCAN_DIR/cdn_isp.txt | cut -d: -f2 | head -1)
    echo -e "CDN: $CDN"
    echo -e "ISP: $ISP"
fi

# Info port terbuka
if [ -f "$SCAN_DIR/ports.txt" ]; then
    OPEN_PORTS=$(grep -c "open" $SCAN_DIR/ports.txt 2>/dev/null || echo "0")
    echo -e "Port terbuka: $OPEN_PORTS"
fi

echo ""
echo -e "${GREEN}📁 FILE HASIL:${NC}"
ls -la $SCAN_DIR/

echo ""
echo -e "${YELLOW}[+] Scan selesai! Hasil disimpan di:${NC}"
echo -e "    $SCAN_DIR"
echo ""
echo -e "${YELLOW}[+] Untuk melihat hasil lengkap:${NC}"
echo -e "    cat $SCAN_DIR/*.txt"
echo ""