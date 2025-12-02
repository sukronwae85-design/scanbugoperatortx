#!/bin/bash

# Update Script for Bug Hunter

BLUE='\033[0;34m'
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${BLUE}"
echo "╔══════════════════════════════════════════════════╗"
echo "║               BUG HUNTER UPDATE                  ║"
echo "╚══════════════════════════════════════════════════╝"
echo -e "${NC}"

echo -e "${YELLOW}[+] Checking for updates...${NC}"

# Navigate to tools directory
cd ~/scanbug

# Backup old version
echo -e "${BLUE}[1] Backing up current version...${NC}"
if [ -d "backup" ]; then
    rm -rf backup
fi
mkdir -p backup
cp -r * backup/ 2>/dev/null
echo -e "${GREEN}[✓] Backup created${NC}"

# Update from GitHub
echo -e "${BLUE}[2] Updating from GitHub...${NC}"
git pull origin main

if [ $? -eq 0 ]; then
    echo -e "${GREEN}[✓] Update successful${NC}"
    
    # Update permissions
    chmod +x *.sh
    chmod +x modules/*.py
    
    # Update dependencies
    echo -e "${BLUE}[3] Updating dependencies...${NC}"
    pip install -r requirements.txt 2>/dev/null || echo -e "${YELLOW}[!] No requirements.txt found${NC}"
    
    echo -e "${GREEN}"
    echo "╔══════════════════════════════════════════════════╗"
    echo "║          UPDATE COMPLETED SUCCESSFULLY!         ║"
    echo "╚══════════════════════════════════════════════════╝"
    echo -e "${NC}"
    
    echo -e "${YELLOW}[+] New features:${NC}"
    echo -e "${GREEN}• Updated modules${NC}"
    echo -e "${GREEN}• Bug fixes${NC}"
    echo -e "${GREEN}• Performance improvements${NC}"
    
    echo -e "${YELLOW}[+] Restart Termux or run:${NC}"
    echo -e "    source ~/.bashrc"
    
else
    echo -e "${RED}[!] Update failed${NC}"
    echo -e "${YELLOW}[+] Restoring from backup...${NC}"
    cp -r backup/* ./
    echo -e "${GREEN}[✓] Restored from backup${NC}"
fi

# Clean up
rm -rf backup

echo ""