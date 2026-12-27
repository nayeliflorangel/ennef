#!/usr/bin/env python3
"""Inyecta el pie de página compartido en index.html (ES) y en/index.html (EN)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitelib import ROOT, footer_html, FOOTER_RE

for rel, lang in (('index.html', 'es'), ('en/index.html', 'en')):
    path = os.path.join(ROOT, rel)
    s = open(path, encoding='utf-8').read()
    if not FOOTER_RE.search(s):
        raise SystemExit(f'{rel}: no se encontró el bloque <!--footer:start-->')
    s = FOOTER_RE.sub(lambda m: footer_html(lang, '/', '/en/'), s, count=1)
    open(path, 'w', encoding='utf-8').write(s)
    print('pie actualizado:', rel)
