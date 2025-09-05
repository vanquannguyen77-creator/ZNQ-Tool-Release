#!/data/data/com.termux/files/usr/bin/bash
set -e

termux-setup-storage || true
pkg update -y
pkg install -y python git curl wget

DL="$HOME/storage/downloads"
mkdir -p "$DL"

RAW="https://raw.githubusercontent.com/vanquannguyen77-creator/ZNQ-Tool-Release/main"
LOADER="ZNQ-Loader.py"

echo "[i] Tải loader: $RAW/loader/$LOADER"
curl -fL "$RAW/loader/$LOADER" -o "$DL/$LOADER"

echo "[i] Tải requirements: $RAW/app/requirements.txt"
curl -fL "$RAW/app/requirements.txt" -o "$DL/znq_requirements.txt"

# KHÔNG nâng cấp pip trên Termux
python -m pip install -r "$DL/znq_requirements.txt"

echo
echo "[✓] Cài xong. Chạy lệnh sau:"
echo 'su -c "cd /sdcard/Download && export PATH=$PATH:/data/data/com.termux/files/usr/bin && export TERM=xterm-256color && python ./'"$LOADER"'"'
