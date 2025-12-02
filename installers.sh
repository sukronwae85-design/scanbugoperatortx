#!/bin/bash
# installer.sh - BISA INSTAL TANPA GIT CONFIG

echo "╔══════════════════════════════════════════════════╗"
echo "║        BUG HUNTER - AUTO INSTALLER              ║"
echo "╚══════════════════════════════════════════════════╝"

# Method 1: Download via curl (PASTI BISA)
download_files() {
    echo "[+] Downloading files..."
    
    # Buat directory
    mkdir -p ~/bug_hunter
    cd ~/bug_hunter
    
    # Download semua file satu per satu
    BASE_URL="https://raw.githubusercontent.com/sukronwae85-design/scanbugoperatortx/main"
    
    # Download main scripts
    curl -s -o installer.sh "$BASE_URL/installer.sh"
    curl -s -o menu.sh "$BASE_URL/menu.sh"
    curl -s -o bugscan.sh "$BASE_URL/bugscan.sh"
    
    # Buat modules directory
    mkdir -p modules
    
    # Download modules
    curl -s -o modules/scanner.py "$BASE_URL/modules/scanner.py"
    curl -s -o modules/subdomain_scanner.py "$BASE_URL/modules/subdomain_scanner.py"
    # ... dan seterusnya
    
    chmod +x *.sh
    chmod +x modules/*.py
    
    echo "[✓] Files downloaded successfully!"
}

# Method 2: Clone tanpa auth (jika repo public)
clone_public() {
    echo "[+] Cloning from GitHub..."
    
    # Clone tanpa auth khusus
    git clone --depth 1 https://github.com/sukronwae85-design/scanbugoperatortx.git ~/bug_hunter_temp
    
    # Pindahkan files
    cp -r ~/bug_hunter_temp/* ~/bug_hunter/ 2>/dev/null
    rm -rf ~/bug_hunter_temp
    
    echo "[✓] Cloned successfully!"
}

# Install dependencies
install_deps() {
    echo "[+] Installing dependencies..."
    
    pkg update -y
    pkg install -y python python3 git curl wget
    
    pip install requests beautifulsoup4
    pip install dnspython colorama
    
    echo "[✓] Dependencies installed!"
}

# Main install
main() {
    echo ""
    echo "Select installation method:"
    echo "[1] Download files only (Recommended)"
    echo "[2] Clone from GitHub"
    echo "[3] Exit"
    echo ""
    read -p "Choose [1-3]: " choice
    
    case $choice in
        1) download_files ;;
        2) clone_public ;;
        3) exit 0 ;;
        *) echo "Invalid choice!" ;;
    esac
    
    install_deps
    
    echo ""
    echo "🎉 INSTALLATION COMPLETE!"
    echo "Run: cd ~/bug_hunter && ./menu.sh"
}

main