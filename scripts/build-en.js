#!/usr/bin/env node
/* Genera en/index.html (versión estática en inglés) a partir de index.html.
   Requiere Playwright. Uso: node scripts/build-en.js  (desde la raíz del repositorio) */
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const TITLE = 'Ennef — Websites, Software & Automation for Businesses in the Dominican Republic';
const DESC = 'Ennef builds websites, custom software and automations for businesses in the Dominican Republic. Local team in Santo Domingo, prices in DOP.';

function swap(s, from, to) {
  const n = s.split(from).length - 1;
  if (n !== 1) throw new Error(`Se esperaba 1 coincidencia de: ${from} (hay ${n})`);
  return s.replace(from, to);
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.route(/^https?:/, r => r.abort());
  await page.goto('file://' + path.join(ROOT, 'index.html'), { waitUntil: 'domcontentloaded' });
  await page.evaluate(() => setLang('en'));
  let s = '<!DOCTYPE html>\n' + await page.evaluate(() => document.documentElement.outerHTML);
  await browser.close();

  s = swap(s, '<link rel="canonical" href="https://ennefrd.com/">', '<link rel="canonical" href="https://ennefrd.com/en/">');
  s = swap(s, '<meta property="og:locale" content="es_DO">', '<meta property="og:locale" content="en_US">');
  s = swap(s, '<meta property="og:locale:alternate" content="en_US">', '<meta property="og:locale:alternate" content="es_DO">');
  s = swap(s, '<meta property="og:url" content="https://ennefrd.com/">', '<meta property="og:url" content="https://ennefrd.com/en/">');
  s = swap(s, '<meta property="og:title" content="Ennef — Tecnología para hacer crecer tu negocio">', `<meta property="og:title" content="${TITLE}">`);
  s = swap(s, '<meta name="twitter:title" content="Ennef — Tecnología para hacer crecer tu negocio">', `<meta name="twitter:title" content="${TITLE}">`);
  const esDesc = 'Páginas web, sistemas y automatizaciones para negocios en República Dominicana.';
  s = swap(s, `<meta property="og:description" content="${esDesc}">`, `<meta property="og:description" content="${DESC}">`);
  s = swap(s, `<meta name="twitter:description" content="${esDesc}">`, `<meta name="twitter:description" content="${DESC}">`);
  s = swap(s, `"description":"${esDesc}"`, '"description":"Websites, custom software and automations for businesses in the Dominican Republic."');
  s = swap(s, "let lang = 'es';", "let lang = 'en';");
  // rutas absolutas para que funcione desde /en/
  s = s.replace(/(src|href)="(?!https?:|mailto:|#|\/|data:)([^"]+)"/g, (m, a, b) => `${a}="/${b}"`);
  // enlaces internos a la versión en inglés
  s = swap(s, 'href="/privacidad.html"', 'href="/en/privacy.html"');
  s = swap(s, 'href="/servicios/diseno-web-santo-domingo/"', 'href="/en/services/web-design-dominican-republic/"');
  s = swap(s, 'href="/servicios/automatizacion-whatsapp/"', 'href="/en/services/whatsapp-automation/"');
  s = swap(s, 'href="/servicios/sistemas-a-la-medida/"', 'href="/en/services/custom-software/"');

  fs.mkdirSync(path.join(ROOT, 'en'), { recursive: true });
  fs.writeFileSync(path.join(ROOT, 'en', 'index.html'), s);
  console.log('escrito en/index.html');
})();
