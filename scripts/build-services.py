#!/usr/bin/env python3
"""Genera las páginas de servicio (ES en /servicios/, EN en /en/services/).
Uso: python3 scripts/build-services.py   (desde la raíz del repositorio)"""
import json, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://ennefrd.com'
WA = 'https://wa.me/18297471943'

PAGES = [
 {
  'key': 'web', 'es_slug': '/servicios/diseno-web-santo-domingo/', 'en_slug': '/en/services/web-design-dominican-republic/',
  'es': {
   'title': 'Diseño web en Santo Domingo y República Dominicana | Ennef',
   'desc': 'Páginas web, landing pages, tiendas online y portafolios para negocios en República Dominicana. Desde RD$10,000. Cotización en menos de 24 horas.',
   'h1': 'Diseño web para negocios en República Dominicana',
   'intro': 'Creamos landing pages, páginas empresariales, tiendas online y portafolios que se ven profesionales en celular y computadora, y que te ayudan a recibir clientes.',
   'inc_h': 'Qué incluye',
   'inc': ['Diseño personalizado, no plantillas genéricas', 'Adaptada a celulares y tabletas', 'Formulario de contacto o botón de WhatsApp', 'Dominio y hosting en la web empresarial', 'SEO inicial para que te encuentren en Google', 'Tiendas online y paneles administrativos', 'Mantenimiento web mensual'],
   'price_h': 'Precios de referencia',
   'prices': [('Landing page', 'Desde RD$10,000'), ('Web empresarial', 'Desde RD$20,000'), ('Portafolio profesional', 'RD$12,000+'), ('Tienda online', 'RD$35,000+'), ('Panel administrativo', 'RD$20,000+'), ('Mantenimiento web', 'RD$3,000/mes')],
   'price_note': 'Cada proyecto se ajusta a su alcance. Estos precios te ayudan a empezar con una idea clara.',
   'work_h': 'Proyectos reales',
   'work': [('Elegance Lovers', 'Dominio, diseño, desarrollo y publicación de un catálogo de productos personalizados con contacto por WhatsApp.', 'https://elegancelovers.com.do/'), ('Fuimono RD', 'Reestructuración de fuimonord.com para facilitar la búsqueda de eventos y planes en República Dominicana, con mantenimiento y mejora continua.', 'https://fuimonord.com/')],
   'work_link': 'Ver sitio web',
   'faq': [('¿Cuánto cuesta una página web?', 'Una landing page empieza desde RD$10,000 y una web empresarial desde RD$20,000. El precio final depende del alcance y te lo damos por escrito en la propuesta.'),
           ('¿Cuánto tarda en estar lista?', 'Recibes la propuesta con alcance, tiempo y precio en 1 a 2 días. La construcción toma de 1 a 4 semanas, con revisiones por etapa.'),
           ('¿Incluye dominio y hosting?', 'La web empresarial incluye dominio y hosting. Nos encargamos de la configuración y la publicación.'),
           ('¿Dan mantenimiento después de publicar?', 'Sí. El mantenimiento web cuesta RD$3,000 al mes y cubre mejoras y soporte técnico.')],
  },
  'en': {
   'title': 'Web Design in the Dominican Republic | Ennef',
   'desc': 'Websites, landing pages, online stores and portfolios for businesses in the Dominican Republic. From RD$10,000. Quote within 24 hours.',
   'h1': 'Web design for businesses in the Dominican Republic',
   'intro': 'We build landing pages, business websites, online stores and portfolios that look professional on phones and computers and help you win customers.',
   'inc_h': 'What’s included',
   'inc': ['Custom design, not generic templates', 'Mobile and tablet friendly', 'Contact form or WhatsApp button', 'Domain and hosting with the business website', 'Initial SEO so people can find you on Google', 'Online stores and admin panels', 'Monthly website maintenance'],
   'price_h': 'Reference pricing',
   'prices': [('Landing page', 'From RD$10,000'), ('Business website', 'From RD$20,000'), ('Professional portfolio', 'RD$12,000+'), ('Online store', 'RD$35,000+'), ('Admin panel', 'RD$20,000+'), ('Website maintenance', 'RD$3,000/month')],
   'price_note': 'Every project is priced to its scope. These figures help you start with a clear idea. Prices are in Dominican pesos (DOP).',
   'work_h': 'Real projects',
   'work': [('Elegance Lovers', 'Domain, design, development and launch of a custom products catalog with WhatsApp contact for quotes.', 'https://elegancelovers.com.do/'), ('Fuimono RD', 'Restructuring of fuimonord.com to make it easier to find events and plans in the Dominican Republic, with ongoing maintenance and improvements.', 'https://fuimonord.com/')],
   'work_link': 'Visit website',
   'faq': [('How much does a website cost?', 'A landing page starts from RD$10,000 and a business website from RD$20,000. The final price depends on scope and comes in writing with your proposal.'),
           ('How long does it take?', 'You get a proposal with scope, timeline and price within 1 to 2 days. Building takes 1 to 4 weeks, with reviews at each stage.'),
           ('Are domain and hosting included?', 'The business website includes domain and hosting. We handle the setup and launch.'),
           ('Do you offer maintenance after launch?', 'Yes. Website maintenance is RD$3,000 per month and covers improvements and technical support.')],
  },
 },
 {
  'key': 'auto', 'es_slug': '/servicios/automatizacion-whatsapp/', 'en_slug': '/en/services/whatsapp-automation/',
  'es': {
   'title': 'Automatización de WhatsApp, Instagram y reservas | Ennef',
   'desc': 'Automatizamos WhatsApp, Instagram, reservas, correos y formularios para negocios en República Dominicana. Desde RD$7,000.',
   'h1': 'Automatización de WhatsApp, Instagram y reservas',
   'intro': 'Conectamos WhatsApp, Instagram, correos, reservas y formularios a tu flujo de trabajo para que respondas más rápido y pierdas menos tiempo en tareas repetitivas.',
   'inc_h': 'Qué automatizamos',
   'inc': ['Respuestas y consultas por WhatsApp', 'Mensajes e interacciones de Instagram', 'Reservas y citas online', 'Sistema de turnos', 'Correos y formularios conectados a tu flujo'],
   'price_h': 'Precios de referencia',
   'prices': [('WhatsApp', 'RD$8,000+'), ('Instagram', 'RD$7,000+'), ('Reservas', 'RD$10,000+'), ('Sistema de turnos', 'RD$9,000+')],
   'price_note': 'Cada proyecto se ajusta a su alcance. Estos precios te ayudan a empezar con una idea clara.',
   'work_h': 'Caso real',
   'work': [('Bot de WhatsApp para Fuimono RD', 'Un bot para que la comunidad consulte qué hay para hoy: al elegir una categoría en WhatsApp, recibe los eventos del día con su horario, lugar y enlace a la agenda.', 'https://fuimonord.com/')],
   'work_link': 'Ver sitio web',
   'faq': [('¿Cuánto cuesta automatizar WhatsApp?', 'Desde RD$8,000. El precio final depende de lo que quieras automatizar y te lo damos en la propuesta.'),
           ('¿Qué puedo automatizar además de WhatsApp?', 'Instagram, reservas, sistema de turnos, correos y formularios conectados a tu flujo de trabajo.'),
           ('¿Cuánto tarda?', 'Recibes la propuesta en 1 a 2 días y construimos de 1 a 4 semanas según el alcance, con revisiones por etapa.')],
  },
  'en': {
   'title': 'WhatsApp, Instagram & Booking Automation | Ennef',
   'desc': 'We automate WhatsApp, Instagram, bookings, email and forms for businesses in the Dominican Republic. From RD$7,000.',
   'h1': 'WhatsApp, Instagram and booking automation',
   'intro': 'We connect WhatsApp, Instagram, email, bookings and forms to your workflow so you reply faster and spend less time on repetitive tasks.',
   'inc_h': 'What we automate',
   'inc': ['WhatsApp replies and inquiries', 'Instagram messages and interactions', 'Online bookings and appointments', 'Queue management system', 'Email and forms connected to your workflow'],
   'price_h': 'Reference pricing',
   'prices': [('WhatsApp', 'RD$8,000+'), ('Instagram', 'RD$7,000+'), ('Bookings', 'RD$10,000+'), ('Queue system', 'RD$9,000+')],
   'price_note': 'Every project is priced to its scope. These figures help you start with a clear idea. Prices are in Dominican pesos (DOP).',
   'work_h': 'Real case',
   'work': [('WhatsApp bot for Fuimono RD', 'A bot that lets the community check what’s on today: pick a category on WhatsApp and get the day’s events with time, place and a link to the agenda.', 'https://fuimonord.com/')],
   'work_link': 'Visit website',
   'faq': [('How much does WhatsApp automation cost?', 'From RD$8,000. The final price depends on what you want to automate and comes with your proposal.'),
           ('What else can be automated besides WhatsApp?', 'Instagram, bookings, queue systems, email and forms connected to your workflow.'),
           ('How long does it take?', 'You get a proposal in 1 to 2 days and we build in 1 to 4 weeks depending on scope, with reviews at each stage.')],
  },
 },
 {
  'key': 'sys', 'es_slug': '/servicios/sistemas-a-la-medida/', 'en_slug': '/en/services/custom-software/',
  'es': {
   'title': 'Sistemas a la medida: inventario, POS, CRM y paneles | Ennef',
   'desc': 'Sistemas de inventario, punto de venta, CRM, reservas y paneles administrativos a la medida para negocios en República Dominicana.',
   'h1': 'Sistemas a la medida para tu negocio',
   'intro': 'Creamos paneles, automatizaciones y herramientas basadas en el flujo real de tu negocio: inventario, POS, citas, turnos, clientes, reservas y herramientas internas.',
   'inc_h': 'Qué incluye',
   'inc': ['Flujo a tu medida', 'Panel administrativo', 'Reportes personalizados', 'Capacitación y soporte', 'Acceso desde celular, tablet o computadora'],
   'price_h': 'Precios de referencia',
   'prices': [('Sistema personalizado', 'Cotización'), ('Panel administrativo', 'RD$20,000+')],
   'price_note': 'Cada sistema se cotiza según su alcance. Cuéntanos tu operación y te enviamos una propuesta clara.',
   'work_h': 'Sistemas que hemos creado',
   'work': [('Ennef Stock', 'Inventario y punto de venta con caja, recibos, cobros, ventas, clientes, gastos e historial. Stock en tiempo real, alertas de inventario bajo, reportes y multiusuario.', ''), ('CoreCRM', 'Panel comercial con clientes, leads, facturas, cobros pendientes, automatizaciones y métricas de conversión.', ''), ('CondoCore', 'Sistema para complejos residenciales con unidades, reservas, cargos, tareas, ocupación y balance por cobrar.', ''), ('Panel de pedidos y despacho', 'Dashboard para controlar pedidos, bodegas, cuentas por cobrar, facturas y rutas de entrega desde una sola vista.', '')],
   'work_link': '',
   'faq': [('¿Cuánto cuesta un sistema personalizado?', 'Se cotiza según el alcance. Un panel administrativo empieza desde RD$20,000. Te damos alcance, tiempo y precio por escrito.'),
           ('¿Puedo usarlo desde el celular?', 'Sí. Nuestras herramientas funcionan desde celular, tablet o computadora.'),
           ('¿Incluyen capacitación?', 'Sí. Entregamos, capacitamos a tu equipo y seguimos disponibles para soporte.')],
  },
  'en': {
   'title': 'Custom Software: Inventory, POS, CRM & Admin Panels | Ennef',
   'desc': 'Custom inventory, point-of-sale, CRM, booking and admin systems for businesses in the Dominican Republic.',
   'h1': 'Custom software for your business',
   'intro': 'We build dashboards, automations and tools around how your business really works: inventory, POS, appointments, queues, customers, bookings and internal tools.',
   'inc_h': 'What’s included',
   'inc': ['A workflow tailored to you', 'Admin panel', 'Custom reports', 'Training and support', 'Works on phone, tablet or computer'],
   'price_h': 'Reference pricing',
   'prices': [('Custom system', 'Quote'), ('Admin panel', 'RD$20,000+')],
   'price_note': 'Each system is quoted to its scope. Tell us about your operation and we’ll send a clear proposal. Prices are in Dominican pesos (DOP).',
   'work_h': 'Systems we’ve built',
   'work': [('Ennef Stock', 'Inventory and point of sale with cash register, receipts, payments, sales, customers, expenses and history. Real-time stock, low-stock alerts, reports and multi-user access.', ''), ('CoreCRM', 'Sales panel with customers, leads, invoices, pending payments, automations and conversion metrics.', ''), ('CondoCore', 'System for residential complexes with units, bookings, charges, tasks, occupancy and balance due.', ''), ('Orders and dispatch panel', 'Dashboard to manage orders, warehouses, accounts receivable, invoices and delivery routes in one view.', '')],
   'work_link': '',
   'faq': [('How much does custom software cost?', 'It is quoted to scope. An admin panel starts from RD$20,000. You get scope, timeline and price in writing.'),
           ('Can I use it from my phone?', 'Yes. Our tools work on phone, tablet or computer.'),
           ('Is training included?', 'Yes. We deliver, train your team and stay available for support.')],
  },
 },
]

STEPS = {
 'es': ('Cómo trabajamos', [('Conversamos', 'Día 1', 'Entendemos el problema, la meta y las prioridades.'), ('Proponemos', '1–2 días', 'Recibes alcance, tiempo y precio de forma clara.'), ('Construimos', 'Semana 1–4', 'Diseñamos y desarrollamos con revisiones por etapa.'), ('Lanzamos', 'Acompañamiento', 'Entregamos, capacitamos y seguimos disponibles.')]),
 'en': ('How we work', [('We talk', 'Day 1', 'We understand the problem, the goal and the priorities.'), ('We propose', '1–2 days', 'You get scope, timeline and price, clearly.'), ('We build', 'Week 1–4', 'We design and develop with reviews at each stage.'), ('We launch', 'Support', 'We deliver, train you and stay available.')]),
}
UI = {
 'es': {'lang': 'es', 'home': '/', 'contact': '/#contacto', 'cta': 'Cotizar proyecto', 'cta2': 'Escríbenos por WhatsApp', 'cta_h': '¿Hablamos de tu proyecto?', 'cta_p': 'Cuéntanos qué necesitas y te respondemos con una propuesta clara en menos de 24 horas.',
        'priv': '/privacidad.html', 'privt': 'Privacidad', 'cook': 'Cookies', 'srv': 'Servicios', 'back': 'Inicio', 'foot': '© 2026 Ennef · Santo Domingo, RD', 'locale': 'es_DO', 'alt': 'en_US', 'faq': 'Preguntas frecuentes', 'other': 'EN', 'otherlabel': 'English version', 'loc': 'DO'},
 'en': {'lang': 'en', 'home': '/en/', 'contact': '/en/#contacto', 'cta': 'Get a quote', 'cta2': 'Message us on WhatsApp', 'cta_h': 'Let’s talk about your project', 'cta_p': 'Tell us what you need and we’ll reply with a clear proposal within 24 hours.',
        'priv': '/en/privacy.html', 'privt': 'Privacy', 'cook': 'Cookies', 'srv': 'Services', 'back': 'Home', 'foot': '© 2026 Ennef · Santo Domingo, DR', 'locale': 'en_US', 'alt': 'es_DO', 'faq': 'Frequently asked questions', 'other': 'ES', 'otherlabel': 'Versión en español', 'loc': 'DO'},
}
e = html.escape

def footer_links(lang):
    out = []
    names = {'es': {'web': 'Diseño web', 'auto': 'Automatización', 'sys': 'Sistemas'}, 'en': {'web': 'Web design', 'auto': 'Automation', 'sys': 'Systems'}}[lang]
    for p in PAGES:
        out.append(f'<a href="{p[lang + "_slug"]}">{names[p["key"]]}</a>')
    return ''.join(out)

def render(p, lang):
    c, u = p[lang], UI[lang]
    other = 'en' if lang == 'es' else 'es'
    url = SITE + p[lang + '_slug']
    es_url, en_url = SITE + p['es_slug'], SITE + p['en_slug']
    steps_h, steps = STEPS[lang]
    ld_service = {"@context": "https://schema.org", "@type": "Service", "name": c['h1'], "description": c['desc'], "url": url,
                  "provider": {"@type": "ProfessionalService", "name": "Ennef", "url": SITE + "/"}, "areaServed": "DO", "inLanguage": lang}
    ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c['faq']]}
    ld_bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Ennef", "item": SITE + u['home']},
        {"@type": "ListItem", "position": 2, "name": c['h1'], "item": url}]}
    inc = ''.join(f'<li>{e(x)}</li>' for x in c['inc'])
    prices = ''.join(f'<div class="price"><span>{e(a)}</span><b>{e(b)}</b></div>' for a, b in c['prices'])
    work = ''
    for name, desc, link in c['work']:
        l = f'<a class="more" href="{link}" rel="noopener" target="_blank">{e(c["work_link"])} →</a>' if link else ''
        work += f'<article class="card"><h3>{e(name)}</h3><p>{e(desc)}</p>{l}</article>'
    st = ''.join(f'<li><b>{e(a)}</b><em>{e(b)}</em><span>{e(d)}</span></li>' for a, b, d in steps)
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in c['faq'])
    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="theme-color" content="#ffffff">
  <title>{e(c['title'])}</title>
  <meta name="description" content="{e(c['desc'])}">
  <link rel="canonical" href="{url}">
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
  <meta name="twitter:card" content="summary_large_image">
  <script type="application/ld+json">{json.dumps(ld_service, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(ld_faq, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(ld_bc, ensure_ascii=False)}</script>
  <script src="/consent.js"></script>
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-Z92DLK2X8Y"></script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-Z92DLK2X8Y');</script>
  <link rel="icon" type="image/png" href="/favicon.png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  <link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/service.css">
</head>
<body>
  <header class="top"><div class="wrap bar"><a class="brand" href="{u['home']}">ennef<span>.</span></a>
    <nav aria-label="{u['srv']}"><a href="{u['home']}">{u['back']}</a><a class="lang" href="{p[other + '_slug']}" hreflang="{other}" lang="{other}" title="{u['otherlabel']}">{u['other']}</a><a class="btn" href="{u['contact']}">{u['cta']}</a></nav></div></header>
  <main>
    <section class="hero"><div class="wrap"><p class="eyebrow">{u['srv']}</p><h1>{e(c['h1'])}</h1><p class="lead">{e(c['intro'])}</p>
      <div class="actions"><a class="btn" href="{u['contact']}">{u['cta']}</a><a class="btn ghost" href="{WA}" rel="noopener">{u['cta2']}</a></div></div></section>
    <section><div class="wrap"><h2>{e(c['inc_h'])}</h2><ul class="check">{inc}</ul></div></section>
    <section class="soft"><div class="wrap"><h2>{e(c['price_h'])}</h2><div class="prices">{prices}</div><p class="note">{e(c['price_note'])}</p></div></section>
    <section><div class="wrap"><h2>{e(c['work_h'])}</h2><div class="cards">{work}</div></div></section>
    <section class="soft"><div class="wrap"><h2>{e(steps_h)}</h2><ol class="steps">{st}</ol></div></section>
    <section><div class="wrap narrow"><h2>{u['faq']}</h2>{faq}</div></section>
    <section class="cta"><div class="wrap"><h2>{u['cta_h']}</h2><p>{u['cta_p']}</p><div class="actions"><a class="btn light" href="{u['contact']}">{u['cta']}</a><a class="btn ghost-l" href="{WA}" rel="noopener">{u['cta2']}</a></div></div></section>
  </main>
  <footer><div class="wrap foot"><a class="brand" href="{u['home']}">ennef<span>.</span></a><span>{u['foot']}</span>{footer_links(lang)}<a href="{u['priv']}">{u['privt']}</a><a href="#" data-cookie-settings>{u['cook']}</a></div></footer>
</body>
</html>
'''

def main():
    for p in PAGES:
        for lang in ('es', 'en'):
            path = os.path.join(ROOT, p[lang + '_slug'].strip('/'), 'index.html')
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path, 'w', encoding='utf-8').write(render(p, lang))
            print('escrito', path)

if __name__ == '__main__':
    main()
