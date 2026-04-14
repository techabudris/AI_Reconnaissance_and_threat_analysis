#!/bin/bash
# recon.sh - Synchronized for Master Control

TARGET=$1
OUTPUT_DIR=$2  # Receive directory from Python

# If for some reason Python doesn't pass a path, fallback to a default
if [ -z "$OUTPUT_DIR" ]; then
    OUTPUT_DIR="result/$TARGET"
fi

mkdir -p "$OUTPUT_DIR"
echo "[+] Cleaning previous results in $OUTPUT_DIR..."
rm -f "$OUTPUT_DIR"/*.txt

echo "[+] Starting Recon on $TARGET..."

# 1. Nmap Service Detection
echo "[*] Running Nmap..."
nmap -sV --script vulners -p 21,22,23,25,53,80,111,139,445,513,514,2049,2121,3306,5432,5900,6000,8009 -oN "$OUTPUT_DIR/nmap.txt" "$TARGET"

# 2. Nikto Web Scan (Force Port 80)
echo "[*] Running Nikto..."
nikto -h "http://$TARGET" -output "$OUTPUT_DIR/nikto.txt"

# 3. HTTP Header Grabbing
echo "[*] Grabbing Banners..."
curl -s -I "http://$TARGET" > "$OUTPUT_DIR/headers.txt"

echo "[+] Recon Complete! All data saved in $OUTPUT_DIR"
