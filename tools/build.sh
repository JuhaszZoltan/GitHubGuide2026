#!/bin/sh
# Az útmutató .md fájljának összeállítása és a PDF elkészítése.
# használat: sh tools/build.sh
set -e
cd "$(dirname "$0")/.."
python3 tools/assemble.py
sh tools/pdf/build_collection.sh github-guide.md \
  "Git és GitHub lépésről lépésre" "A fióktól a beadott repóig és a csoportmunkáig" "Git és GitHub lépésről lépésre"
echo "kész: github-guide.pdf"
