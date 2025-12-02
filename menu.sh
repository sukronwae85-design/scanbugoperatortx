#!/bin/bash

# ============================================
# BUG HUNTER TERMUX - MENU INTERAKTIF
# ============================================

# Warna
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
WHITE='\033[1;37m'
BG_BLUE='\033[44m'
BG_RED='\033[41m'
NC='\033[0m'

# Variabel
SCAN_DIR="$HOME/scan_results"
TOOLS_DIR="$HOME/scanbug"

# Animasi
animate_text() {
    text=$1
    for (( i=0; i<${#text}; i++ )); do
        echo -n "${text:$i:1}"
        sleep 0.02
    done
    echo ""
}

# Banner
show_banner() {
    clear
    echo -e "${PURPLE}"
    echo "╔══════════════════════════════════════════════════════════════════╗"
    echo "║                                                                  ║"
    echo "║  ██████╗ ██╗   ██╗ ██████╗     ██╗  ██╗██╗   ██╗███╗   ██╗████████╗  ║"
    echo "║  ██╔══██╗██║   ██║██╔════╝     ██║ ██╔╝██║   ██║████╗  ██║╚══██╔══╝  ║"
    echo "║  ██████╔╝██║   ██║██║  ███╗    █████╔╝ ██║   ██║██╔██╗ ██║   ██║     ║"
    echo "║  ██╔══██╗██║   ██║██║   ██║    ██╔═██╗ ██║   ██║██║╚██╗██║   ██║     ║"
    echo "║  ██████╔╝╚██████╔╝╚██████╔╝    ██║  ██╗╚██████╔╝██║ ╚████║   ██║     ║"
    echo "║  ╚═════╝  ╚═════╝  ╚═════╝     ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝   ╚═╝     ║"
    echo "║                                                                  ║"
    echo "║                B U G   H U N T E R   T E R M U X                  ║"
    echo "║                          M A I N   M E N U                        ║"
    echo "║                                                                  ║"
    echo "╚══════════════════════════════════════════════════════════════════╝"
    echo -e "${NC}"
    
    echo -e "${CYAN}╔══════════════════════════════════════════════════════════╗${NC}"
    echo -e "${CYAN}║            Tools by: sukronwae85-design                  ║${NC}"
    echo -e "${CYAN}║            GitHub: scanbugoperatortx                     ║${NC}"
    echo -e "${CYAN}╚══════════════════════════════════════════════════════════╝${NC}"
    echo ""
}

# Menu utama
show_menu() {
    echo -e "${GREEN}╔══════════════════════════════════════════════════════════╗${NC}"
    echo -e "${GREEN}║                     MENU UTAMA                           ║${NC}"
    echo -e "${GREEN}╚══════════════════════════════════════════════════════════╝${NC}"
    echo ""
    echo -e "${YELLOW}[1]${NC} ${WHITE}🔍 Scan Target Website${NC}"
    echo -e "${YELLOW}[2]${NC} ${WHITE}🌐 Subdomain Scanner${NC}"
    echo -e "${YELLOW}[3]${NC} ${WHITE}🛡️  CDN & ISP Detector${NC}"
    echo -e "${YELLOW}[4]${NC} ${WHITE}📡 WHOIS Lookup${NC}"
    echo -e "${YELLOW}[5]${NC} ${WHITE}🚪 Port Scanner${NC}"
    echo -e "${YELLOW}[6]${NC} ${WHITE}📊 HTTP Header Analyzer${NC}"
    echo -e "${YELLOW}[7]${NC} ${WHITE}⚡ Vulnerability Scanner${NC}"
    echo -e "${YELLOW}[8]${NC} ${WHITE}🎯 Payload Tester${NC}"
    echo -e "${YELLOW}[9]${NC} ${WHITE}📁 Lihat Hasil Scan${NC}"
    echo -e "${YELLOW}[10]${NC} ${WHITE}⚙️  Pengaturan${NC}"
    echo -e "${YELLOW}[11]${NC} ${WHITE}ℹ️  Informasi Tools${NC}"
    echo -e "${YELLOW}[0]${NC} ${WHITE}🚪 Keluar${NC}"
    echo ""
    echo -e "${CYAN}════════════════════════════════════════════════════════════${NC}"
    echo -ne "${GREEN}Pilih menu [0-11]: ${NC}"
}

# Fungsi scan target
scan_target() {
    clear
    echo -e "${BLUE}╔══════════════════════════════════════════════════════════╗${NC}"
    echo -e "${BLUE}║                     SCAN TARGET                           ║${NC}"
    echo -e "${BLUE}╚══════════════════════════════════════════════════════════╝${NC}"
    echo ""
    echo -e "${YELLOW}Contoh:${NC} example.com"
    echo -ne "${GREEN}Masukkan domain target: ${NC}"
    read target
    
    if [ -z "$target" ]; then
        echo -e "${RED}[!] Target tidak boleh kosong!${NC}"
        sleep 2
        return
    fi
    
    echo -e "${CYAN}[+] Memulai scan untuk: $target${NC}"
    echo ""
    
    # Eksekusi scan
    $TOOLS_DIR/modules/scanner.py "$target"
    
    echo ""
    echo -e "${GREEN}[✓] Scan selesai!${NC}"
    echo -e "${YELLOW}[*] Hasil disimpan di: $SCAN_DIR/${NC}"
    echo ""
    read -p "Tekan Enter untuk kembali..."
}

# Fungsi subdomain scanner
subdomain_scan() {
    clear
    echo -e "${BLUE}╔══════════════════════════════════════════════════════════╗${NC}"
    echo -e "${BLUE}║                 SUBDOMAIN SCANNER                        ║${NC}"
    echo -e "${BLUE}╚══════════════════════════════════════════════════════════╝${NC}"
    echo ""
    echo -e "${YELLOW}Contoh:${NC} example.com"
    echo -ne "${GREEN}Masukkan domain: ${NC}"
    read domain
    
    if [ -z "$domain" ]; then
        echo -e "${RED}[!] Domain tidak boleh kosong!${NC}"
        sleep 2
        return
    fi
    
    echo ""
    echo -e "${CYAN}[+] Mencari subdomain untuk: $domain${NC}"
    echo ""
    
    # Jalankan subdomain scanner
    python3 $TOOLS_DIR/modules/subdomain_scanner.py "$domain"
    
    echo ""
    read -p "Tekan Enter untuk kembali..."
}

# Fungsi CDN & ISP detector
cdn_isp_detector() {
    clear
    echo -e "${BLUE}╔══════════════════════════════════════════════════════════╗${NC}"
    echo -e "${BLUE}║                 CDN & ISP DETECTOR                       ║${NC}"
    echo -e "${BLUE}╚══════════════════════════════════════════════════════════╝${NC}"
    echo ""
    echo -e "${YELLOW}Contoh:${NC} example.com atau IP Address"
    echo -ne "${GREEN}Masukkan target: ${NC}"
    read target
    
    if [ -z "$target" ]; then
        echo -e "${RED}[!] Target tidak boleh kosong!${NC}"
        sleep 2
        return
    fi
    
    echo ""
    echo -e "${CYAN}[+] Mendeteksi CDN & ISP untuk: $target${NC}"
    echo ""
    
    # Jalankan detector
    python3 $TOOLS_DIR/modules/cdn_isp_detector.py "$target"
    
    echo ""
    read -p "Tekan Enter untuk kembali..."
}

# Fungsi WHOIS lookup
whois_lookup() {
    clear
    echo -e "${BLUE}╔══════════════════════════════════════════════════════════╗${NC}"
    echo -e "${BLUE}║                     WHOIS LOOKUP                         ║${NC}"
    echo -e "${BLUE}╚══════════════════════════════════════════════════════════╝${NC}"
    echo ""
    echo -e "${YELLOW}Contoh:${NC} example.com atau IP Address"
    echo -ne "${GREEN}Masukkan target: ${NC}"
    read target
    
    if [ -z "$target" ]; then
        echo -e "${RED}[!] Target tidak boleh kosong!${NC}"
        sleep 2
        return
    fi
    
    echo ""
    echo -e "${CYAN}[+] Melakukan WHOIS lookup untuk: $target${NC}"
    echo ""
    
    # Jalankan WHOIS
    python3 $TOOLS_DIR/modules/whois_lookup.py "$target"
    
    echo ""
    read -p "Tekan Enter untuk kembali..."
}

# Fungsi port scanner
port_scanner() {
    clear
    echo -e "${BLUE}╔══════════════════════════════════════════════════════════╗${NC}"
    echo -e "${BLUE}║                     PORT SCANNER                         ║${NC}"
    echo -e "${BLUE}╚══════════════════════════════════════════════════════════╝${NC}"
    echo ""
    echo -e "${YELLOW}Contoh:${NC} example.com atau IP Address"
    echo -ne "${GREEN}Masukkan target: ${NC}"
    read target
    
    if [ -z "$target" ]; then
        echo -e "${RED}[!] Target tidak boleh kosong!${NC}"
        sleep 2
        return
    fi
    
    echo ""
    echo -ne "${GREEN}Masukkan port (kosongkan untuk default 1-1000): ${NC}"
    read ports
    
    if [ -z "$ports" ]; then
        ports="1-1000"
    fi
    
    echo ""
    echo -e "${CYAN}[+] Scanning port $ports di: $target${NC}"
    echo ""
    
    # Jalankan port scanner
    python3 $TOOLS_DIR/modules/port_scanner.py "$target" "$ports"
    
    echo ""
    read -p "Tekan Enter untuk kembali..."
}

# Fungsi HTTP header analyzer
http_analyzer() {
    clear
    echo -e "${BLUE}╔══════════════════════════════════════════════════════════╗${NC}"
    echo -e "${BLUE}║                 HTTP HEADER ANALYZER                     ║${NC}"
    echo -e "${BLUE}╚══════════════════════════════════════════════════════════╝${NC}"
    echo ""
    echo -e "${YELLOW}Contoh:${NC} https://example.com"
    echo -ne "${GREEN}Masukkan URL: ${NC}"
    read url
    
    if [ -z "$url" ]; then
        echo -e "${RED}[!] URL tidak boleh kosong!${NC}"
        sleep 2
        return
    fi
    
    echo ""
    echo -e "${CYAN}[+] Menganalisis HTTP header untuk: $url${NC}"
    echo ""
    
    # Jalankan analyzer
    python3 $TOOLS_DIR/modules/http_analyzer.py "$url"
    
    echo ""
    read -p "Tekan Enter untuk kembali..."
}

# Fungsi vulnerability scanner
vuln_scanner() {
    clear
    echo -e "${BLUE}╔══════════════════════════════════════════════════════════╗${NC}"
    echo -e "${BLUE}║                 VULNERABILITY SCANNER                    ║${NC}"
    echo -e "${BLUE}╚══════════════════════════════════════════════════════════╝${NC}"
    echo ""
    echo -e "${YELLOW}Contoh:${NC} https://example.com"
    echo -ne "${GREEN}Masukkan URL target: ${NC}"
    read url
    
    if [ -z "$url" ]; then
        echo -e "${RED}[!] URL tidak boleh kosong!${NC}"
        sleep 2
        return
    fi
    
    echo ""
    echo -e "${CYAN}[+] Scanning vulnerability untuk: $url${NC}"
    echo ""
    
    # Jalankan vulnerability scanner
    python3 $TOOLS_DIR/modules/vuln_scanner.py "$url"
    
    echo ""
    read -p "Tekan Enter untuk kembali..."
}

# Fungsi payload tester
payload_tester() {
    clear
    echo -e "${BLUE}╔══════════════════════════════════════════════════════════╗${NC}"
    echo -e "${BLUE}║                     PAYLOAD TESTER                       ║${NC}"
    echo -e "${BLUE}╚══════════════════════════════════════════════════════════╝${NC}"
    echo ""
    echo -e "${YELLOW}Contoh:${NC} https://example.com/search?q="
    echo -ne "${GREEN}Masukkan URL dengan parameter: ${NC}"
    read url
    
    if [ -z "$url" ]; then
        echo -e "${RED}[!] URL tidak boleh kosong!${NC}"
        sleep 2
        return
    fi
    
    echo ""
    echo -e "${CYAN}[+] Menguji payload pada: $url${NC}"
    echo ""
    
    # Jalankan payload tester
    python3 $TOOLS_DIR/modules/payload_tester.py "$url"
    
    echo ""
    read -p "Tekan Enter untuk kembali..."
}

# Fungsi lihat hasil scan
view_results() {
    clear
    echo -e "${BLUE}╔══════════════════════════════════════════════════════════╗${NC}"
    echo -e "${BLUE}║                     HASIL SCAN                           ║${NC}"
    echo -e "${BLUE}╚══════════════════════════════════════════════════════════╝${NC}"
    echo ""
    
    if [ ! -d "$SCAN_DIR" ] || [ -z "$(ls -A $SCAN_DIR 2>/dev/null)" ]; then
        echo -e "${YELLOW}[!] Belum ada hasil scan${NC}"
        echo ""
        read -p "Tekan Enter untuk kembali..."
        return
    fi
    
    echo -e "${CYAN}Daftar hasil scan:${NC}"
    echo ""
    
    # Tampilkan file hasil scan
    ls -la $SCAN_DIR/ | grep -v "^total"
    
    echo ""
    echo -e "${YELLOW}[1]${NC} Lihat file"
    echo -e "${YELLOW}[2]${NC} Hapus file"
    echo -e "${YELLOW}[3]${NC} Hapus semua"
    echo -e "${YELLOW}[0]${NC} Kembali"
    echo ""
    echo -ne "${GREEN}Pilih: ${NC}"
    read choice
    
    case $choice in
        1)
            echo ""
            echo -ne "${GREEN}Masukkan nama file: ${NC}"
            read filename
            if [ -f "$SCAN_DIR/$filename" ]; then
                echo ""
                cat "$SCAN_DIR/$filename"
            else
                echo -e "${RED}[!] File tidak ditemukan${NC}"
            fi
            ;;
        2)
            echo ""
            echo -ne "${GREEN}Masukkan nama file: ${NC}"
            read filename
            if [ -f "$SCAN_DIR/$filename" ]; then
                rm "$SCAN_DIR/$filename"
                echo -e "${GREEN}[✓] File dihapus${NC}"
            else
                echo -e "${RED}[!] File tidak ditemukan${NC}"
            fi
            ;;
        3)
            echo ""
            echo -ne "${GREEN}Yakin hapus semua? (y/n): ${NC}"
            read confirm
            if [ "$confirm" = "y" ]; then
                rm -rf $SCAN_DIR/*
                echo -e "${GREEN}[✓] Semua file dihapus${NC}"
            fi
            ;;
    esac
    
    echo ""
    read -p "Tekan Enter untuk kembali..."
}

# Fungsi pengaturan
settings() {
    clear
    echo -e "${BLUE}╔══════════════════════════════════════════════════════════╗${NC}"
    echo -e "${BLUE}║                     PENGATURAN                           ║${NC}"
    echo -e "${BLUE}╚══════════════════════════════════════════════════════════╝${NC}"
    echo ""
    
    echo -e "${YELLOW}[1]${NC} Update tools"
    echo -e "${YELLOW}[2]${NC} Cek versi"
    echo -e "${YELLOW}[3]${NC} Test koneksi"
    echo -e "${YELLOW}[4]${NC} Reset pengaturan"
    echo -e "${YELLOW}[0]${NC} Kembali"
    echo ""
    echo -ne "${GREEN}Pilih: ${NC}"
    read choice
    
    case $choice in
        1)
            echo ""
            echo -e "${CYAN}[+] Memperbarui tools...${NC}"
            cd $TOOLS_DIR
            git pull
            echo -e "${GREEN}[✓] Update selesai${NC}"
            ;;
        2)
            echo ""
            echo -e "${CYAN}Versi Bug Hunter:${NC}"
            cat $TOOLS_DIR/config.json | grep version
            echo ""
            echo -e "${CYAN}Directory tools:${NC}"
            echo "Tools: $TOOLS_DIR"
            echo "Results: $SCAN_DIR"
            ;;
        3)
            echo ""
            echo -e "${CYAN}[+] Menguji koneksi...${NC}"
            ping -c 3 google.com
            ;;
        4)
            echo ""
            echo -ne "${GREEN}Yakin reset pengaturan? (y/n): ${NC}"
            read confirm
            if [ "$confirm" = "y" ]; then
                rm -rf $SCAN_DIR
                mkdir -p $SCAN_DIR
                echo -e "${GREEN}[✓] Pengaturan direset${NC}"
            fi
            ;;
    esac
    
    echo ""
    read -p "Tekan Enter untuk kembali..."
}

# Fungsi informasi tools
show_info() {
    clear
    echo -e "${BLUE}╔══════════════════════════════════════════════════════════╗${NC}"
    echo -e "${BLUE}║                     INFORMASI TOOLS                      ║${NC}"
    echo -e "${BLUE}╚══════════════════════════════════════════════════════════╝${NC}"
    echo ""
    
    echo -e "${CYAN}🐞 BUG HUNTER TERMUX${NC}"
    echo -e "${WHITE}Tools lengkap untuk bug hunting di Termux${NC}"
    echo ""
    echo -e "${GREEN}📋 FITUR:${NC}"
    echo -e "  • Subdomain Scanner"
    echo -e "  • CDN & ISP Detector"
    echo -e "  • WHOIS Lookup"
    echo -e "  • Port Scanner"
    echo -e "  • HTTP Header Analyzer"
    echo -e "  • Vulnerability Scanner"
    echo -e "  • Payload Testing"
    echo ""
    echo -e "${GREEN}👤 AUTHOR:${NC}"
    echo -e "  • sukronwae85"
    echo ""
    echo -e "${GREEN}🌐 GITHUB:${NC}"
    echo -e "  • https://github.com/sukronwae85-design/scanbugoperatortx"
    echo ""
    echo -e "${GREEN}📞 SUPPORT:${NC}"
    echo -e "  • Buat issue di GitHub"
    echo -e "  • Email: sukronwae85@example.com"
    echo ""
    echo -e "${YELLOW}⚠️  DISCLAIMER:${NC}"
    echo -e "  • Hanya untuk testing legal"
    echo -e "  • Jangan digunakan untuk ilegal"
    echo -e "  • Gunakan dengan bijak"
    
    echo ""
    read -p "Tekan Enter untuk kembali..."
}

# Main loop
while true; do
    show_banner
    show_menu
    read choice
    
    case $choice in
        1) scan_target ;;
        2) subdomain_scan ;;
        3) cdn_isp_detector ;;
        4) whois_lookup ;;
        5) port_scanner ;;
        6) http_analyzer ;;
        7) vuln_scanner ;;
        8) payload_tester ;;
        9) view_results ;;
        10) settings ;;
        11) show_info ;;
        0)
            clear
            echo -e "${GREEN}Terima kasih telah menggunakan Bug Hunter! 👋${NC}"
            echo ""
            exit 0
            ;;
        *)
            echo -e "${RED}[!] Pilihan tidak valid!${NC}"
            sleep 2
            ;;
    esac
done