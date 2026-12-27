"""Constantes y piezas compartidas (pie de página, rutas legales) para los generadores del sitio."""
import re, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://ennefrd.com'
EMAIL = 'ventas@ennefrd.com'
WA = 'https://wa.me/18297471943'
# Fecha real de la última actualización de los textos legales. Cámbiala cuando se modifique el contenido.
LEGAL_UPDATED = (2026, 12, 27)
MONTHS = {'es': ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'],
          'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']}
POSTAL = {'es': '[PENDIENTE: dirección postal comercial]', 'en': '[PENDING: business postal address]'}

# Rutas de las páginas legales (es, en)
LEGAL = {
    'privacy':    ('/legal/politica-de-privacidad/',      '/en/legal/privacy-policy/'),
    'terms':      ('/legal/terminos-y-condiciones/',      '/en/legal/terms-of-service/'),
    'refund':     ('/legal/politica-de-reembolsos/',      '/en/legal/refund-policy/'),
    'disclaimer': ('/legal/descargo-de-responsabilidad/', '/en/legal/service-disclaimer/'),
    'unsub':      ('/legal/cancelar-suscripcion/',        '/en/legal/unsubscribe/'),
}
LEGAL_NAMES = {
    'es': {'privacy': 'Política de privacidad', 'terms': 'Términos y condiciones', 'refund': 'Política de reembolsos', 'disclaimer': 'Descargo de responsabilidad', 'unsub': 'Cancelar suscripción'},
    'en': {'privacy': 'Privacy Policy', 'terms': 'Terms of Service', 'refund': 'Refund Policy', 'disclaimer': 'Service Disclaimer', 'unsub': 'Unsubscribe'},
}
SERVICE_PAGES = {
    'es': [('/servicios/diseno-web-santo-domingo/', 'Diseño web'), ('/servicios/automatizacion-whatsapp/', 'Automatización'), ('/servicios/sistemas-a-la-medida/', 'Sistemas a la medida')],
    'en': [('/en/services/web-design-dominican-republic/', 'Web design'), ('/en/services/whatsapp-automation/', 'Automation'), ('/en/services/custom-software/', 'Custom software')],
}

def idx(lang): return 0 if lang == 'es' else 1

def date_text(lang):
    y, m, d = LEGAL_UPDATED
    return f'{d} de {MONTHS["es"][m-1]} de {y}' if lang == 'es' else f'{MONTHS["en"][m-1]} {d}, {y}'

def date_iso():
    return '%04d-%02d-%02d' % LEGAL_UPDATED

FOOT_T = {
    'es': {'home': '/', 'aria': 'Pie de página', 'logo': 'Ennef, inicio', 'loc': 'República Dominicana', 'intl': 'Servicios para clientes en todo el mundo.',
           'addr': 'Dirección postal', 'company': 'Empresa', 'legal': 'Legal', 'lang': 'Idioma', 'cookies': 'Cookies', 'rights': 'Todos los derechos reservados.',
           'about': 'Sobre nosotros', 'services': 'Servicios', 'portfolio': 'Portafolio', 'contact': 'Contacto', 'prefix': '/'},
    'en': {'home': '/en/', 'aria': 'Site footer', 'logo': 'Ennef, home', 'loc': 'Dominican Republic', 'intl': 'Serving clients internationally.',
           'addr': 'Postal address', 'company': 'Company', 'legal': 'Legal', 'lang': 'Language', 'cookies': 'Cookies', 'rights': 'All rights reserved.',
           'about': 'About Us', 'services': 'Services', 'portfolio': 'Portfolio', 'contact': 'Contact', 'prefix': '/en/'},
}

def footer_html(lang, es_url='/', en_url='/en/'):
    t = FOOT_T[lang]; p = t['prefix']; i = idx(lang)
    svc = ''.join(f'<li><a href="{u}">{n}</a></li>' for u, n in SERVICE_PAGES[lang])
    legal = ''.join(f'<li><a href="{LEGAL[k][i]}">{LEGAL_NAMES[lang][k]}</a></li>' for k in ('privacy', 'terms', 'refund', 'disclaimer', 'unsub'))
    cur_es = ' aria-current="true"' if lang == 'es' else ''
    cur_en = ' aria-current="true"' if lang == 'en' else ''
    return f'''<!--footer:start-->
  <footer class="sf" aria-label="{t['aria']}">
    <div class="sf-wrap">
      <div class="sf-grid">
        <div class="sf-brand">
          <a class="sf-logo" href="{t['home']}" aria-label="{t['logo']}">ennef<span>.</span></a>
          <address>
            <a href="mailto:{EMAIL}">{EMAIL}</a>
            <span>{t['loc']}</span>
            <span>{t['intl']}</span>
            <span>{t['addr']}: <mark class="sf-pending">{POSTAL[lang]}</mark></span>
          </address>
        </div>
        <nav class="sf-col" aria-labelledby="sf-company">
          <h2 id="sf-company">{t['company']}</h2>
          <ul>
            <li><a href="{p}#nosotros">{t['about']}</a></li>
            <li><a href="{p}#servicios">{t['services']}</a>
              <ul>{svc}</ul></li>
            <li><a href="{p}#portafolio">{t['portfolio']}</a></li>
            <li><a href="{p}#contacto">{t['contact']}</a></li>
          </ul>
        </nav>
        <nav class="sf-col" aria-labelledby="sf-legal">
          <h2 id="sf-legal">{t['legal']}</h2>
          <ul>{legal}</ul>
        </nav>
      </div>
      <div class="sf-bar">
        <p>© <span data-year>{LEGAL_UPDATED[0]}</span> ENNEF. {t['rights']} <a href="#" data-cookie-settings>{t['cookies']}</a></p>
        <nav aria-label="{t['lang']}" class="sf-lang"><a href="{es_url}" lang="es" hreflang="es"{cur_es}>Español</a><a href="{en_url}" lang="en" hreflang="en"{cur_en}>English</a></nav>
      </div>
    </div>
    <script>document.querySelectorAll('[data-year]').forEach(function(e){{e.textContent=new Date().getFullYear()}})</script>
  </footer>
  <!--footer:end-->'''

FOOTER_RE = re.compile(r'<!--footer:start-->.*?<!--footer:end-->', re.S)
