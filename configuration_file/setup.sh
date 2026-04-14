#!/bin/bash
# setup.sh - Professional Environment Configuration for AI Recon Suite

# 1. Update and Install System Dependencies
echo "[*] Updating system package lists..."
sudo apt update -y

echo "[*] Installing Python 3 core, pip, and security tools..."
sudo apt install -y python3 python3-pip python3-venv \
                    curl nmap nikto \
                    python3-joblib python3-sklearn python3-pandas \
                    python3-rich python3-plyer

# 2. Install Specialized AI & Reporting Libraries
echo "[*] Installing AI & Intel libraries via Python 3 pip..."

# Function to install via pip3 with the correct flags for Kali/Debian
install_py_libs() {
    # Try installing with --break-system-packages (Standard for 2026 Kali)
    python3 -m pip install nvdlib fpdf2 --break-system-packages 2>/dev/null || \
    # Fallback to --user if the above is not supported
    python3 -m pip install nvdlib fpdf2 --user || \
    # Last resort: generic install
    python3 -m pip install nvdlib fpdf2
}

install_py_libs

# 3. Permissions and Directory Structure
echo "[*] Setting execution permissions for scripts..."
chmod +x recon.sh
chmod +x master_control.py
chmod +x train_model.py

echo "[*] Initializing local results directory..."
mkdir -p result

# 4. Final Verification Block
echo "------------------------------------------------"
echo "[+] Setup Complete! Verifying Environment..."

# Test if the Python 3 environment can actually load the libraries
python3 -c "
import nvdlib
import fpdf
import rich
import joblib
print('✅ SUCCESS: All Python 3 modules are correctly mapped and ready.')
" 2>/dev/null

if [ $? -ne 0 ]; then
    echo "❌ ERROR: Some modules failed to load. Please check the logs above."
else
    echo "🚀 Suite is ready for target analysis."
fi
echo "------------------------------------------------"
