#!/bin/bash

# ============================================
# BUG HUNTER TERMUX - INSTALLER LENGKAP
# Author: sukronwae85
# GitHub: https://github.com/sukronwae85-design/scanbugoperatortx
# ============================================

# Warna
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
WHITE='\033[1;37m'
NC='\033[0m'

# Animasi loading
spinner() {
    local pid=$1
    local delay=0.1
    local spinstr='|/-\'
    while [ "$(ps a | awk '{print $1}' | grep $pid)" ]; do
        local temp=${spinstr#?}
        printf " [%c]  " "$spinstr"
        local spinstr=$temp${spinstr%"$temp"}
        sleep $delay
        printf "\b\b\b\b\b\b"
    done
    printf "    \b\b\b\b"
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
    echo "║            GitHub: sukronwae85-design/scanbugoperatortx          ║"
    echo "║                                                                  ║"
    echo "╚══════════════════════════════════════════════════════════════════╝"
    echo -e "${NC}"
}

# Cek Termux
check_termux() {
    if [ ! -d "/data/data/com.termux" ]; then
        echo -e "${RED}[✗] Script ini hanya untuk Termux!${NC}"
        exit 1
    fi
    echo -e "${GREEN}[✓] Termux terdeteksi${NC}"
}

# Update sistem
update_system() {
    echo -e "${BLUE}[1] Memperbarui sistem...${NC}"
    pkg update -y && pkg upgrade -y 2>/dev/null &
    spinner $!
    echo -e "${GREEN}[✓] Sistem diperbarui${NC}"
}

# Install dependensi
install_dependencies() {
    echo -e "${BLUE}[2] Menginstal dependensi...${NC}"
    
    echo -e "${CYAN}[+] Menginstal paket utama...${NC}"
    pkg install -y python python3 python-pip python3-pip git wget curl nano vim 2>/dev/null &
    spinner $!
    
    echo -e "${CYAN}[+] Menginstal tools jaringan...${NC}"
    pkg install -y nmap whois dnsutils netcat-openbsd openssl 2>/dev/null &
    spinner $!
    
    echo -e "${CYAN}[+] Menginstal paket Python...${NC}"
    pip install requests beautifulsoup4 lxml colorama 2>/dev/null &
    spinner $!
    pip install dnspython ipwhois tldextract 2>/dev/null &
    spinner $!
    
    echo -e "${GREEN}[✓] Dependensi terinstal${NC}"
}

# Clone repository
clone_repo() {
    echo -e "${BLUE}[3] Mengunduh tools Bug Hunter...${NC}"
    
    if [ -d "$HOME/scanbug" ]; then
        echo -e "${YELLOW}[!] Directory sudah ada, memperbarui...${NC}"
        cd $HOME/scanbug
        git pull origin main 2>/dev/null &
        spinner $!
    else
        git clone https://github.com/sukronwae85-design/scanbugoperatortx.git $HOME/scanbug 2>/dev/null &
        spinner $!
    fi
    
    # Beri permission
    chmod +x $HOME/scanbug/*.sh 2>/dev/null
    chmod +x $HOME/scanbug/modules/*.py 2>/dev/null
    
    echo -e "${GREEN}[✓] Tools berhasil diunduh${NC}"
}

# Install tools tambahan
install_extra_tools() {
    echo -e "${BLUE}[4] Menginstal tools tambahan...${NC}"
    
    # Buat directory tools
    mkdir -p $HOME/tools
    
    # Subfinder
    echo -e "${CYAN}[+] Menginstal Subfinder...${NC}"
    if ! command -v subfinder &> /dev/null; then
        cd $HOME/tools
        git clone https://github.com/projectdiscovery/subfinder.git 2>/dev/null &
        spinner $!
        cd subfinder/v2/cmd/subfinder
        go build 2>/dev/null &
        spinner $!
        mv subfinder /data/data/com.termux/files/usr/bin/ 2>/dev/null
    fi
    
    # HTTPX
    echo -e "${CYAN}[+] Menginstal HTTPX...${NC}"
    if ! command -v httpx &> /dev/null; then
        cd $HOME/tools
        git clone https://github.com/projectdiscovery/httpx.git 2>/dev/null &
        spinner $!
        cd httpx/cmd/httpx
        go build 2>/dev/null &
        spinner $!
        mv httpx /data/data/com.termux/files/usr/bin/ 2>/dev/null
    fi
    
    # Nuclei
    echo -e "${CYAN}[+] Menginstal Nuclei...${NC}"
    if ! command -v nuclei &> /dev/null; then
        go install -v github.com/projectdiscovery/nuclei/v2/cmd/nuclei@latest 2>/dev/null &
        spinner $!
    fi
    
    echo -e "${GREEN}[✓] Tools tambahan terinstal${NC}"
}

# Setup environment
setup_environment() {
    echo -e "${BLUE}[5] Menyiapkan environment...${NC}"
    
    # Tambah ke PATH
    echo 'export PATH=$PATH:$HOME/scanbug' >> $HOME/.bashrc
    echo 'export PATH=$PATH:$HOME/tools' >> $HOME/.bashrc
    
    # Buat alias
    echo 'alias bugscan="$HOME/scanbug/bugscan.sh"' >> $HOME/.bashrc
    echo 'alias bugmenu="$HOME/scanbug/menu.sh"' >> $HOME/.bashrc
    echo 'alias update-bug="$HOME/scanbug/update.sh"' >> $HOME/.bashrc
    
    # Buat directory hasil scan
    mkdir -p $HOME/scan_results
    
    # Buat config file
    cat > $HOME/scanbug/config.json << EOF
{
    "version": "2.0",
    "author": "sukronwae85",
    "github": "https://github.com/sukronwae85-design/scanbugoperatortx",
    "tools_installed": true,
    "install_date": "$(date)"
}
EOF
    
    echo -e "${GREEN}[✓] Environment siap${NC}"
}

# Test instalasi
test_installation() {
    echo -e "${BLUE}[6] Menguji instalasi...${NC}"
    
    echo -e "${CYAN}[+] Cek Python:${NC}"
    python3 --version
    
    echo -e "${CYAN}[+] Cek Git:${NC}"
    git --version
    
    echo -e "${CYAN}[+] Cek tools:${NC}"
    if [ -f "$HOME/scanbug/bugscan.sh" ]; then
        echo -e "  ${GREEN}✓ bugscan.sh ditemukan${NC}"
    fi
    
    if [ -f "$HOME/scanbug/menu.sh" ]; then
        echo -e "  ${GREEN}✓ menu.sh ditemukan${NC}"
    fi
    
    echo -e "${GREEN}[✓] Instalasi sukses!${NC}"
}

# Tampilkan menu selesai
show_completion() {
    clear
    show_banner
    
    echo -e "${GREEN}"
    echo "╔══════════════════════════════════════════════════════════╗"
    echo "║         INSTALASI BERHASIL DILAKUKAN! 🎉                ║"
    echo "╚══════════════════════════════════════════════════════════╝"
    echo -e "${NC}"
    
    echo -e "${YELLOW}╔══════════════════════════════════════════════════════════╗${NC}"
    echo -e "${YELLOW}║                    CARA PENGGUNAAN                       ║${NC}"
    echo -e "${YELLOW}╚══════════════════════════════════════════════════════════╝${NC}"
    echo ""
    echo -e "${CYAN}1. Jalankan Menu Utama:${NC}"
    echo -e "   ${WHITE}bugmenu${NC}"
    echo ""
    echo -e "${CYAN}2. Scan Cepat:${NC}"
    echo -e "   ${WHITE}bugscan example.com${NC}"
    echo ""
    echo -e "${CYAN}3. Update Tools:${NC}"
    echo -e "   ${WHITE}update-bug${NC}"
    echo ""
    echo -e "${CYAN}4. Directory Tools:${NC}"
    echo -e "   ${WHITE}cd ~/scanbug${NC}"
    echo ""
    echo -e "${YELLOW}╔══════════════════════════════════════════════════════════╗${NC}"
    echo -e "${YELLOW}║                  FITUR YANG TERSEDIA                     ║${NC}"
    echo -e "${YELLOW}╚══════════════════════════════════════════════════════════╝${NC}"
    echo ""
    echo -e "${GREEN}✓${NC} Subdomain Scanner"
    echo -e "${GREEN}✓${NC} CDN & ISP Detector"
    echo -e "${GREEN}✓${NC} WHOIS Lookup"
    echo -e "${GREEN}✓${NC} Port Scanner"
    echo -e "${GREEN}✓${NC} HTTP Header Check"
    echo -e "${GREEN}✓${NC} Vulnerability Scanner"
    echo -e "${GREEN}✓${NC} Payload Testing"
    echo ""
    echo -e "${PURPLE}Restart Termux atau ketik: ${WHITE}source ~/.bashrc${NC}"
    echo ""
    echo -e "${BLUE}GitHub: https://github.com/sukronwae85-design/scanbugoperatortx${NC}"
}

# Main function
main() {
    show_banner
    echo -e "${YELLOW}[+] Memulai instalasi Bug Hunter Termux...${NC}"
    echo ""
    
    check_termux
    sleep 1
    
    update_system
    sleep 1
    
    install_dependencies
    sleep 1
    
    clone_repo
    sleep 1
    
    install_extra_tools
    sleep 1
    
    setup_environment
    sleep 1
    
    test_installation
    sleep 2
    
    show_completion
}

# Jalankan
main