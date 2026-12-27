#!/usr/bin/env bash
# Regenera todas las páginas generadas. Orden importante: el pie va después de build-en.
set -euo pipefail
cd "$(dirname "$0")/.."
node scripts/build-en.js
python3 scripts/build-footer.py
python3 scripts/build-services.py
python3 scripts/build-legal.py
python3 scripts/build-sitemap.py
