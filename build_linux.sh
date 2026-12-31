#!/bin/sh
# build_linux.sh - builds Atari 2600 Disassembler as a single program on Linux: dist/NeHe-Atari2600-Disassembler
# Needs Python 3.11+ with venv (Debian/Ubuntu: sudo apt install python3-venv).
# Tested on Ubuntu only; the Windows build is build_windows.bat.
set -e
cd "$(dirname "$0")"
# missing system packages are installed with apt (Ubuntu, Debian, Mint); sudo asks for your password
if command -v apt-get >/dev/null 2>&1; then
    need=""
    "${PYTHON:-python3}" -c "import ensurepip" 2>/dev/null || need="$need python3-venv"
    command -v objdump >/dev/null 2>&1 || need="$need binutils"
    if [ -n "$need" ]; then
        echo "Installing:$need"
        sudo apt-get install -y $need || echo "Could not install. Run: sudo apt update && sudo apt install$need"
    fi
fi
PY=.venv-unix/bin/python
# a half-made environment (no pip) is rebuilt
"$PY" -m pip --version >/dev/null 2>&1 || { rm -rf .venv-unix; "${PYTHON:-python3}" -m venv .venv-unix; }
"$PY" -m pip install --quiet --upgrade pip
"$PY" -m pip install --quiet pyinstaller
"$PY" -m PyInstaller --noconfirm --clean "NeHe-Atari2600-Disassembler.spec"
echo "Built: dist/NeHe-Atari2600-Disassembler"
