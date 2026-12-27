#!/usr/bin/env python3
"""Genera sitemap.xml con las alternativas hreflang. Las páginas noindex y las redirecciones no se incluyen."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitelib import ROOT, SITE, LEGAL, date_iso

pairs = [('/', '/en/'),
         ('/servicios/diseno-web-santo-domingo/', '/en/services/web-design-dominican-republic/'),
         ('/servicios/automatizacion-whatsapp/', '/en/services/whatsapp-automation/'),
         ('/servicios/sistemas-a-la-medida/', '/en/services/custom-software/')]
pairs += [LEGAL[k] for k in ('privacy', 'terms', 'refund', 'disclaimer')]  # 'unsub' es noindex
out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for es, en in pairs:
    for u in (es, en):
        out += ['  <url>', f'    <loc>{SITE}{u}</loc>',
                f'    <xhtml:link rel="alternate" hreflang="es" href="{SITE}{es}"/>',
                f'    <xhtml:link rel="alternate" hreflang="en" href="{SITE}{en}"/>',
                f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{es}"/>', '  </url>']
out.append('</urlset>')
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('\n'.join(out) + '\n')
print('sitemap.xml:', len(pairs) * 2, 'URLs')
