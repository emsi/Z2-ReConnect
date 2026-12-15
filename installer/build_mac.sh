#!/bin/sh
# Build dist/Z2-ReConnect-Installer.app for macOS (run on a Mac with Python 3.9+).
# The djay mapping is a separate package (make_release.py).
set -e
cd "$(dirname "$0")"
python3 -m pip install --quiet pyinstaller pyusb libusb-package
DATA=""
for f in *.z2patch *.z2p51 intro.frames; do DATA="$DATA --add-data $PWD/$f:."; done
python3 -m PyInstaller --windowed --name Z2-ReConnect-Installer $DATA --collect-all libusb_package \
  --distpath dist --workpath /tmp/z2build --specpath /tmp/z2build z2_installer.py
echo "Built dist/Z2-ReConnect-Installer.app"
