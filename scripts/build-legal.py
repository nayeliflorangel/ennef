#!/usr/bin/env python3
"""Genera las páginas legales (ES en /legal/, EN en /en/legal/). Uso: python3 scripts/build-legal.py"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitelib import *
from legal_content import C

UNSUB_API = 'https://ennefrd-cotizaciones.vercel.app/api/unsubscribe'
PEND = {'es': 'PENDIENTE', 'en': 'PENDING'}
UI = {
 'es': {'legal': 'Legal', 'updated': 'Última actualización', 'toc': 'Contenido', 'skip': 'Saltar al contenido', 'home': '/', 'homet': 'Inicio', 'other': 'English', 'otherlang': 'en', 'locale': 'es_DO', 'alt': 'en_US'},
 'en': {'legal': 'Legal', 'updated': 'Last updated', 'toc': 'Contents', 'skip': 'Skip to content', 'home': '/en/', 'homet': 'Home', 'other': 'Español', 'otherlang': 'es', 'locale': 'en_US', 'alt': 'es_DO'},
}
UNSUB_UI = {
 'es': {'label': 'Correo electrónico', 'btn': 'Cancelar suscripción', 'sending': 'Enviando…', 'ok_h': 'Solicitud registrada', 'ok_p': 'Registramos tu solicitud. Dejarás de recibir comunicaciones comerciales de ENNEF; la procesamos en un máximo de 10 días hábiles.',
        'invalid': 'Escribe un correo electrónico válido.', 'limit': 'Hay demasiadas solicitudes en este momento. Inténtalo de nuevo más tarde o escribe a ' + EMAIL + '.',
        'fail': 'No pudimos registrar tu solicitud. Inténtalo de nuevo más tarde o escribe a ' + EMAIL + ' con el asunto «Cancelar suscripción».', 'nojs': 'Esta página necesita JavaScript. Si no puedes usarlo, escribe a ' + EMAIL + ' con el asunto «Cancelar suscripción».', 'hp': 'Sitio web'},
 'en': {'label': 'Email address', 'btn': 'Unsubscribe', 'sending': 'Sending…', 'ok_h': 'Request recorded', 'ok_p': 'We recorded your request. You will stop receiving commercial communications from ENNEF; we process it within 10 business days.',
        'invalid': 'Enter a valid email address.', 'limit': 'There are too many requests right now. Please try again later or write to ' + EMAIL + '.',
        'fail': 'We could not record your request. Please try again later or write to ' + EMAIL + ' with the subject “Unsubscribe”.', 'nojs': 'This page needs JavaScript. If you cannot use it, write to ' + EMAIL + ' with the subject “Unsubscribe”.', 'hp': 'Website'},
}
e = html.escape

def inline(t, lang):
    t = e(t, quote=False)
    t = re.sub(r'\[\[(.+?)\]\]', lambda m: f'<mark class="pending">[{PEND[lang]}: {m.group(1)}]</mark>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'`(.+?)`', r'<code>\1</code>', t)
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', t)
    t = t.replace('{email}', f'<a href="mailto:{EMAIL}">{EMAIL}</a>')
    return t

def body(text, lang):
    out = []
    for block in text.strip().split('\n\n'):
        lines = block.split('\n')
        if all(l.startswith('- ') for l in lines):
            out.append('<ul>' + ''.join(f'<li>{inline(l[2:], lang)}</li>' for l in lines) + '</ul>')
        else:
            out.append('<p>' + inline(block.replace('\n', ' '), lang) + '</p>')
    return '\n'.join(out)

def unsub_form(lang):
    u = UNSUB_UI[lang]
    js = '''(function(){
  var API=%s,form=document.getElementById('unsub-form'),status=document.getElementById('unsub-status'),done=document.getElementById('unsub-done');
  var T=%s;
  try{var q=new URLSearchParams(location.search).get('email');if(q)form.email.value=q.slice(0,254);}catch(e){}
  form.addEventListener('submit',function(ev){
    ev.preventDefault();
    var email=form.email.value.trim();
    if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email)||email.length>254){status.textContent=T.invalid;status.className='err';form.email.focus();return;}
    var btn=form.querySelector('button');btn.disabled=true;status.className='';status.textContent=T.sending;
    fetch(API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({email:email,website:form.website.value,lang:document.documentElement.lang})})
      .then(function(r){return r.json().catch(function(){return {};}).then(function(j){return {status:r.status,ok:r.ok&&j.ok===true};});})
      .then(function(r){
        if(r.ok){form.hidden=true;status.textContent='';done.hidden=false;done.focus();return;}
        status.className='err';status.textContent=r.status===400?T.invalid:(r.status===429?T.limit:T.fail);btn.disabled=false;
      })
      .catch(function(){status.className='err';status.textContent=T.fail;btn.disabled=false;});
  });
})();''' % (json.dumps(UNSUB_API), json.dumps({k: u[k] for k in ('invalid', 'limit', 'fail', 'sending')}, ensure_ascii=False))
    return f'''<form id="unsub-form" class="unsub" novalidate>
  <label for="unsub-email">{u['label']}</label>
  <input id="unsub-email" name="email" type="email" autocomplete="email" inputmode="email" required maxlength="254">
  <div class="hp" aria-hidden="true"><label>{u['hp']}<input name="website" type="text" tabindex="-1" autocomplete="off"></label></div>
  <button type="submit">{u['btn']}</button>
  <p id="unsub-status" role="status" aria-live="polite"></p>
</form>
<div id="unsub-done" class="unsub-done" tabindex="-1" hidden><h2>{u['ok_h']}</h2><p>{u['ok_p']}</p></div>
<noscript><p class="err">{u['nojs']}</p></noscript>
<script>{js}</script>'''

def render(key, lang):
    c = C[key][lang]; u = UI[lang]; i = idx(lang)
    other = 'en' if lang == 'es' else 'es'
    url = SITE + LEGAL[key][i]; es_url = SITE + LEGAL[key][0]; en_url = SITE + LEGAL[key][1]
    noindex = key == 'unsub'
    toc = ''.join(f'<li><a href="#{sid}">{e(h)}</a></li>' for sid, h, _ in c['sections'])
    secs = ''
    for n, (sid, h, text) in enumerate(c['sections'], 1):
        label = h if sid.startswith(('anexo', 'annex')) else f'{n}. {h}'
        secs += f'<section id="{sid}"><h2>{e(label)}</h2>\n{body(text, lang)}</section>\n'
    form = unsub_form(lang) if key == 'unsub' else ''
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": c['h1'], "url": url, "inLanguage": lang, "dateModified": date_iso(),
          "isPartOf": {"@type": "WebSite", "name": "Ennef", "url": SITE + "/"}}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
          {"@type": "ListItem", "position": 1, "name": "Ennef", "item": SITE + u['home']}, {"@type": "ListItem", "position": 2, "name": c['h1'], "item": url}]}
    robots = '<meta name="robots" content="noindex,follow">\n  ' if noindex else ''
    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="theme-color" content="#16072b">
  <title>{e(c['title'])}</title>
  <meta name="description" content="{e(c['desc'])}">
  {robots}<link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="es" href="{es_url}">
  <link rel="alternate" hreflang="en" href="{en_url}">
  <link rel="alternate" hreflang="x-default" href="{es_url}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{e(c['title'])}">
  <meta property="og:description" content="{e(c['desc'])}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}/ennef-thumbnail-web.jpg">
  <meta property="og:locale" content="{u['locale']}">
  <meta property="og:locale:alternate" content="{u['alt']}">
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(bc, ensure_ascii=False)}</script>
  <script src="/consent.js"></script>
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-Z92DLK2X8Y"></script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-Z92DLK2X8Y');</script>
  <link rel="icon" type="image/png" href="/favicon.png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  <link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/legal.css">
  <link rel="stylesheet" href="/footer.css">
</head>
<body>
  <a class="skip" href="#contenido">{u['skip']}</a>
  <header class="lh"><div class="lw lbar"><a class="brand" href="{u['home']}" aria-label="Ennef, {u['homet'].lower()}">ennef<span>.</span></a>
    <nav aria-label="{u['legal']}"><a href="{u['home']}">{u['homet']}</a><a class="lang" href="{LEGAL[key][0 if other == 'es' else 1]}" hreflang="{other}" lang="{other}">{u['other']}</a></nav></div></header>
  <div class="lhero"><div class="lw"><p class="eyebrow">{u['legal']}</p><h1>{e(c['h1'])}</h1>
    <p class="meta">{u['updated']}: <time datetime="{date_iso()}">{date_text(lang)}</time></p><p class="intro">{e(c['intro'])}</p></div></div>
  <div class="lw lgrid">
    <nav class="toc" aria-label="{u['toc']}"><h2>{u['toc']}</h2><ol>{toc}</ol></nav>
    <main id="contenido" class="prose">
{form}
{secs}    </main>
  </div>
  {footer_html(lang, LEGAL[key][0], LEGAL[key][1])}
</body>
</html>
'''

REDIRECTS = [('privacidad.html', '/legal/politica-de-privacidad/', 'es', 'Política de privacidad', 'La política de privacidad se movió'),
             ('en/privacy.html', '/en/legal/privacy-policy/', 'en', 'Privacy Policy', 'The privacy policy has moved')]

def write_redirects():
    for rel, target, lang, title, msg in REDIRECTS:
        s = f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><title>{title} | Ennef</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{target}">
<meta http-equiv="refresh" content="0; url={target}">
</head><body><p>{msg}: <a href="{target}">{SITE}{target}</a></p><script>location.replace("{target}"+location.hash)</script></body></html>
'''
        open(os.path.join(ROOT, rel), 'w', encoding='utf-8').write(s)
        print('redirección', rel, '->', target)

def main():
    for key in C:
        for lang in ('es', 'en'):
            path = os.path.join(ROOT, LEGAL[key][idx(lang)].strip('/'), 'index.html')
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path, 'w', encoding='utf-8').write(render(key, lang))
            print('escrito', os.path.relpath(path, ROOT))
    write_redirects()

if __name__ == '__main__':
    main()
