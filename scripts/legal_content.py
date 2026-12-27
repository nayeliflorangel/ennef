# -*- coding: utf-8 -*-
"""Contenido de las páginas legales (ES/EN).
Marcado mínimo: párrafos separados por línea en blanco; líneas que empiezan con "- " forman una lista;
**negrita**; [texto](url); {email} = enlace al correo comercial; [[nota]] = dato PENDIENTE de confirmar (se resalta).
Todo dato no confirmado se marca con [[...]]. No inventes datos: pregúntale al responsable del negocio."""

C = {}

# ───────────────────────── PRIVACY ─────────────────────────
C['privacy'] = {
'es': dict(
 title='Política de privacidad | Ennef', desc='Cómo ENNEF recopila, usa, comparte y protege los datos personales de visitantes y clientes, y cómo ejercer tus derechos.',
 h1='Política de privacidad',
 intro='Esta política explica qué datos personales trata ENNEF cuando visitas ennefrd.com, nos escribes o contratas nuestros servicios, para qué los usamos y cómo puedes ejercer tus derechos.',
 sections=[
 ('responsable', 'Quién es el responsable', '''ENNEF es una empresa de desarrollo tecnológico ubicada en República Dominicana que presta servicios a clientes nacionales e internacionales, incluidos clientes en Estados Unidos.

- **Responsable del tratamiento:** ENNEF. [[razón social, RNC y domicilio legal pendientes de confirmar]]
- **Correo de contacto para asuntos de privacidad:** {email}
- **Dirección postal comercial:** [[dirección pendiente de configurar]]'''),
 ('datos', 'Datos que recopilamos', '''Recopilamos solo los datos necesarios para responder y prestar nuestros servicios:

- **Formularios de contacto y cotización:** nombre, nombre del negocio, correo electrónico, servicio de interés y el mensaje que escribas.
- **Mensajes directos:** lo que nos envíes por correo, WhatsApp o Instagram, incluido tu número de teléfono o usuario cuando nos escribes por esos canales.
- **Datos de proyectos:** información comercial, contenido (textos, imágenes, logotipos) y accesos que nos entregues para desarrollar tu proyecto. Eres responsable de entregarnos solo lo necesario.
- **Pagos:** los pagos se procesan mediante PayPal. Recibimos la confirmación de la operación (por ejemplo, nombre del pagador, correo, monto e identificador de la transacción). No recibimos ni almacenamos el número de tu tarjeta.
- **Datos técnicos y de uso:** si aceptas las cookies, Google Analytics y Google AdSense pueden recopilar datos como páginas vistas, tipo de dispositivo y navegador, dirección IP y un identificador pseudónimo (ver la sección de cookies).
- **Solicitudes de exclusión:** si usas la página de [cancelar suscripción](/legal/cancelar-suscripcion/), guardamos tu correo, la fecha de la solicitud, el idioma y un identificador técnico irreversible (hash) de la conexión, usado únicamente para frenar abusos. No guardamos tu dirección IP en claro.'''),
 ('finalidades', 'Para qué usamos tus datos', '''- Responder tus consultas y preparar cotizaciones y propuestas.
- Ejecutar el contrato de servicios, comunicarnos contigo sobre el proyecto, facturar y cobrar.
- Enviar comunicaciones comerciales a quienes las solicitaron o con quienes existe una relación comercial, siempre con la opción de darse de baja.
- Operar, proteger y mejorar el sitio, y entender qué contenido es útil (analítica, solo con tu consentimiento).
- Cumplir obligaciones legales y atender reclamaciones.

Las bases que usamos son, según el caso: tu consentimiento, la ejecución de un contrato o de medidas previas a él, nuestro interés legítimo en operar y proteger el negocio, y el cumplimiento de obligaciones legales. [[revisión legal: confirmar bases aplicables según la Ley 172-13 y otras normas]]'''),
 ('formularios', 'Formularios de contacto', '''Cuando envías el formulario de cotización, tus datos se transmiten a nuestro servidor y se reenvían por correo electrónico a {email}, mediante el proveedor de envío Resend. Usamos esos datos únicamente para responderte y gestionar tu solicitud. El envío del formulario no te suscribe a ninguna lista de correo comercial.'''),
 ('comerciales', 'Comunicaciones comerciales', '''Solo enviamos correos comerciales a personas que los han solicitado o con quienes mantenemos una relación comercial. [[confirmar con ENNEF la política exacta de envío: p. ej., solo a quienes lo soliciten expresamente]]

Cada mensaje comercial incluye una forma clara de darte de baja y nuestra dirección postal. Atendemos las bajas en un máximo de **10 días hábiles**; el mecanismo de baja permanece operativo al menos **30 días** después de cada envío. No vendemos ni transferimos las direcciones de quienes se dieron de baja y no las usamos en campañas futuras. Puedes darte de baja en cualquier momento en la página de [cancelar suscripción](/legal/cancelar-suscripcion/) o escribiendo a {email}. Podremos seguir enviando mensajes transaccionales (por ejemplo, sobre un proyecto en curso o una factura).'''),
 ('cookies', 'Cookies y analítica', '''Este sitio usa las siguientes herramientas de terceros:

- **Google Analytics** (a través de Google Tag Manager/gtag): mide visitas y uso general del sitio.
- **Google AdSense:** servicio de publicidad de Google; puede usar cookies para mostrar anuncios.
- **Google Fonts:** las tipografías se cargan desde servidores de Google, lo que implica que tu navegador envía tu dirección IP a Google al visitar el sitio.

Analítica y publicidad están **desactivadas por defecto** (Google Consent Mode) y solo se activan si aceptas en el aviso de cookies. Guardamos tu decisión en el almacenamiento local de tu navegador (clave `ennef-consent`). Puedes cambiarla en cualquier momento con el enlace «Cookies» del pie de página. Más información sobre cómo Google trata los datos en las políticas de Google.'''),
 ('proveedores', 'Proveedores de servicios', '''Para operar usamos proveedores externos que pueden tratar datos en nuestro nombre o por cuenta propia:

- **GitHub (GitHub Pages):** alojamiento del sitio web.
- **Vercel:** ejecución de la función que recibe el formulario de cotización y el de cancelación de suscripción.
- **Resend:** envío y recepción de correo electrónico del dominio ennefrd.com.
- **Google:** analítica, publicidad y tipografías (ver sección anterior).
- **PayPal:** procesamiento de pagos.
- **Supabase:** almacenamiento de la lista de exclusión de comunicaciones comerciales, una vez activado el sistema. [[confirmar proveedor y región del proyecto una vez configurado]]
- **WhatsApp e Instagram (Meta):** cuando nos contactas por esos canales.

[[confirmar si se usan otros proveedores: servicio de correo corporativo, facturación, CRM, etc.]]'''),
 ('transferencias', 'Transferencias internacionales', '''ENNEF opera desde República Dominicana, pero varios de los proveedores anteriores tratan datos en Estados Unidos u otros países. Al usar el sitio o contratarnos, tus datos pueden transferirse y tratarse fuera de tu país de residencia. Seleccionamos proveedores reconocidos y nos apoyamos en las garantías contractuales y de seguridad que ellos ofrecen. [[revisión legal: confirmar los requisitos de transferencia internacional aplicables, incluida la Ley 172-13]]'''),
 ('conservacion', 'Conservación y eliminación', '''Conservamos los datos solo el tiempo necesario para las finalidades descritas:

- Solicitudes de cotización y mensajes: [[plazo pendiente de definir, p. ej. 24 meses]].
- Datos de proyectos y de facturación: durante la relación comercial y el período exigido por la ley. [[plazo pendiente de confirmar con un contador o asesor]]
- Lista de exclusión: mientras enviemos comunicaciones comerciales, para poder respetar tu decisión.
- Registros técnicos para frenar abusos: se eliminan automáticamente en un máximo de 24 horas.

Cuando ya no sean necesarios, eliminamos o anonimizamos los datos.'''),
 ('derechos', 'Tus derechos', '''Según la legislación aplicable, puedes tener derecho a **acceder** a tus datos, **rectificarlos o actualizarlos**, solicitar su **cancelación o supresión**, y **oponerte** al tratamiento o **retirar tu consentimiento**. En República Dominicana estos derechos se reconocen en la Ley 172-13 sobre Protección Integral de los Datos Personales. Si resides en otro lugar (por ejemplo, ciertos estados de EE. UU., el Espacio Económico Europeo o el Reino Unido), la normativa local puede reconocerte derechos adicionales. [[revisión legal: confirmar qué normativas son aplicables a ENNEF]]

No afirmamos cumplir con normativas extranjeras de privacidad que no hayamos verificado como aplicables a nuestra actividad.'''),
 ('seguridad', 'Medidas de seguridad', '''Aplicamos medidas razonables para proteger los datos:

- El sitio y las funciones que reciben formularios se sirven por conexión cifrada (HTTPS).
- Las funciones que reciben formularios validan los datos en el servidor y solo aceptan solicitudes del sitio ennefrd.com.
- La lista de exclusión no es accesible públicamente: está protegida con seguridad a nivel de fila y solo el servidor, con credenciales privadas, puede escribir o leer en ella.
- Limitamos el acceso a los datos a las personas que lo necesitan.

Ningún sistema es completamente seguro. Si detectamos una brecha que te afecte, te lo informaremos según lo exija la ley.'''),
 ('solicitudes', 'Cómo ejercer tus derechos', '''Escribe a {email} con el asunto «Solicitud de privacidad» e indica qué quieres hacer (acceder, corregir, eliminar, oponerte). Podemos pedirte información para verificar tu identidad. Responderemos en un plazo de [[plazo pendiente de confirmar según la normativa aplicable]]. Para darte de baja de comunicaciones comerciales usa la página de [cancelar suscripción](/legal/cancelar-suscripcion/).'''),
 ('menores', 'Menores de edad', '''Nuestros servicios están dirigidos a empresas y personas adultas. No recopilamos intencionalmente datos de menores de 13 años. Si crees que un menor nos envió datos, escríbenos y los eliminaremos.'''),
 ('cambios', 'Cambios a esta política', '''Podemos actualizar esta política. Publicaremos la versión vigente en esta página con su fecha de actualización. Si el cambio es importante, lo destacaremos en el sitio.'''),
 ('contacto', 'Contacto', '''ENNEF · República Dominicana · {email}

Dirección postal: [[dirección pendiente de configurar]]'''),
 ]),
'en': dict(
 title='Privacy Policy | Ennef', desc='How ENNEF collects, uses, shares and protects the personal data of visitors and clients, and how to exercise your rights.',
 h1='Privacy Policy',
 intro='This policy explains what personal data ENNEF handles when you visit ennefrd.com, contact us or hire our services, what we use it for, and how you can exercise your rights.',
 sections=[
 ('controller', 'Who is responsible', '''ENNEF is a technology development company based in the Dominican Republic that serves domestic and international clients, including clients in the United States.

- **Data controller:** ENNEF. [[legal name, tax ID (RNC) and registered address to be confirmed]]
- **Privacy contact email:** {email}
- **Business postal address:** [[address pending configuration]]'''),
 ('data', 'Data we collect', '''We collect only the data needed to respond to you and deliver our services:

- **Contact and quote forms:** name, business name, email address, service of interest and the message you write.
- **Direct messages:** what you send us by email, WhatsApp or Instagram, including your phone number or username when you contact us through those channels.
- **Project data:** business information, content (text, images, logos) and access credentials you provide so we can build your project. You are responsible for giving us only what is necessary.
- **Payments:** payments are processed through PayPal. We receive confirmation of the transaction (for example, payer name, email, amount and transaction ID). We do not receive or store your card number.
- **Technical and usage data:** if you accept cookies, Google Analytics and Google AdSense may collect data such as page views, device and browser type, IP address and a pseudonymous identifier (see the cookies section).
- **Unsubscribe requests:** if you use the [unsubscribe page](/en/legal/unsubscribe/), we store your email address, the request date, the language and an irreversible technical identifier (hash) of the connection, used only to curb abuse. We do not store your IP address in clear text.'''),
 ('purposes', 'What we use your data for', '''- Answer your inquiries and prepare quotes and proposals.
- Perform the services contract, communicate with you about the project, invoice and collect payment.
- Send commercial communications to people who requested them or with whom we have a business relationship, always with an option to unsubscribe.
- Operate, secure and improve the site, and understand which content is useful (analytics, only with your consent).
- Comply with legal obligations and handle claims.

The bases we rely on are, as applicable: your consent, performance of a contract or pre-contract steps, our legitimate interest in operating and protecting the business, and compliance with legal obligations. [[legal review: confirm applicable bases under Law 172-13 and other rules]]'''),
 ('forms', 'Contact forms', '''When you submit the quote form, your data is sent to our server and forwarded by email to {email} using the email provider Resend. We use that data only to reply to you and handle your request. Submitting the form does not subscribe you to any commercial mailing list.'''),
 ('commercial', 'Commercial communications', '''We only send commercial emails to people who requested them or with whom we have a business relationship. [[confirm ENNEF's exact sending policy, e.g., only to people who expressly ask]]

Every commercial message includes a clear way to unsubscribe and our postal address. We process opt-outs within **10 business days**, and the unsubscribe mechanism stays operational for at least **30 days** after each send. We do not sell or transfer the addresses of people who opted out and we do not use them in future campaigns. You can unsubscribe at any time on the [unsubscribe page](/en/legal/unsubscribe/) or by writing to {email}. We may still send transactional messages (for example, about an ongoing project or an invoice).'''),
 ('cookies', 'Cookies and analytics', '''This site uses the following third-party tools:

- **Google Analytics** (through Google Tag Manager/gtag): measures visits and general use of the site.
- **Google AdSense:** Google's advertising service; it may use cookies to show ads.
- **Google Fonts:** typefaces load from Google servers, which means your browser sends your IP address to Google when you visit the site.

Analytics and advertising are **off by default** (Google Consent Mode) and are only enabled if you accept in the cookie notice. We store your choice in your browser's local storage (key `ennef-consent`). You can change it at any time with the “Cookies” link in the footer. See Google's policies for how Google handles data.'''),
 ('providers', 'Service providers', '''To operate we use third-party providers that may process data on our behalf or on their own account:

- **GitHub (GitHub Pages):** website hosting.
- **Vercel:** runs the function that receives the quote form and the unsubscribe form.
- **Resend:** sending and receiving email for the ennefrd.com domain.
- **Google:** analytics, advertising and fonts (see the previous section).
- **PayPal:** payment processing.
- **Supabase:** storage of the commercial-email suppression list, once the system is activated. [[confirm provider and project region once configured]]
- **WhatsApp and Instagram (Meta):** when you contact us through those channels.

[[confirm whether other providers are used: corporate email service, invoicing, CRM, etc.]]'''),
 ('transfers', 'International data transfers', '''ENNEF operates from the Dominican Republic, but several of the providers above process data in the United States or other countries. By using the site or hiring us, your data may be transferred to and processed outside your country of residence. We choose established providers and rely on the contractual and security safeguards they offer. [[legal review: confirm applicable international transfer requirements, including Law 172-13]]'''),
 ('retention', 'Retention and deletion', '''We keep data only as long as needed for the purposes described:

- Quote requests and messages: [[period to be defined, e.g., 24 months]].
- Project and billing data: for the duration of the business relationship and the period required by law. [[period to be confirmed with an accountant or advisor]]
- Suppression list: for as long as we send commercial communications, so we can honor your choice.
- Technical records used to curb abuse: deleted automatically within 24 hours.

When data is no longer needed, we delete or anonymize it.'''),
 ('rights', 'Your rights', '''Depending on applicable law, you may have the right to **access** your data, **correct or update** it, request its **deletion**, **object** to processing or **withdraw consent**. In the Dominican Republic these rights are recognized in Law 172-13 on Comprehensive Protection of Personal Data. If you live elsewhere (for example, certain U.S. states, the European Economic Area or the United Kingdom), local law may give you additional rights. [[legal review: confirm which laws apply to ENNEF]]

We do not claim compliance with foreign privacy laws that we have not verified as applicable to our activity.'''),
 ('security', 'Security measures', '''We apply reasonable measures to protect data:

- The site and the functions that receive forms are served over encrypted connections (HTTPS).
- Form functions validate data on the server and only accept requests from ennefrd.com.
- The suppression list is not publicly accessible: it is protected with row-level security and only the server, using private credentials, can write to or read from it.
- We limit access to data to people who need it.

No system is completely secure. If we detect a breach affecting you, we will tell you as required by law.'''),
 ('requests', 'How to exercise your rights', '''Write to {email} with the subject “Privacy request” and tell us what you want to do (access, correct, delete, object). We may ask for information to verify your identity. We will respond within [[period to be confirmed according to applicable law]]. To unsubscribe from commercial communications use the [unsubscribe page](/en/legal/unsubscribe/).'''),
 ('children', 'Children', '''Our services are aimed at businesses and adults. We do not knowingly collect data from children under 13. If you believe a child sent us data, write to us and we will delete it.'''),
 ('changes', 'Changes to this policy', '''We may update this policy. We will publish the current version on this page with its update date. If a change is significant, we will highlight it on the site.'''),
 ('contact', 'Contact', '''ENNEF · Dominican Republic · {email}

Postal address: [[address pending configuration]]'''),
 ]),
}

# ───────────────────────── TERMS ─────────────────────────
C['terms'] = {
'es': dict(
 title='Términos y condiciones | Ennef', desc='Condiciones de contratación de los servicios de desarrollo web, sistemas y automatización de ENNEF, incluida la oferta de página web básica en US$90.',
 h1='Términos y condiciones',
 intro='Estos términos regulan la contratación de servicios de ENNEF. Al aceptar una cotización o pagar un servicio, aceptas estas condiciones, junto con la política de reembolsos y el descargo de responsabilidad.',
 sections=[
 ('servicios', 'Descripción y alcance de los servicios', '''ENNEF presta servicios de desarrollo de páginas web, sistemas empresariales, aplicaciones web, automatizaciones y productos digitales. El alcance concreto de cada proyecto es el descrito en la cotización o propuesta aceptada por el cliente. Lo que no esté descrito en ella no forma parte del servicio. Ver también el [descargo de responsabilidad](/legal/descargo-de-responsabilidad/).'''),
 ('cotizaciones', 'Cotizaciones y aceptación', '''Las cotizaciones indican alcance, precio y plazo estimado, y tienen la vigencia que en ellas se indique. [[vigencia estándar de cotizaciones pendiente de definir]] El proyecto se considera aceptado cuando el cliente lo confirma por escrito (correo o mensaje) o realiza el pago acordado. Las condiciones particulares de la oferta de US$90 se describen en el [Anexo A](#anexo-a).'''),
 ('pagos', 'Condiciones de pago', '''- Los precios se expresan en la moneda indicada en la cotización (pesos dominicanos, RD$, o dólares estadounidenses, US$).
- Los pagos a clientes internacionales se realizan mediante PayPal, salvo que se acuerde otro medio por escrito.
- Para proyectos personalizados, el calendario de pagos (anticipo, hitos y saldo) se fija en la cotización. [[estructura de pagos estándar pendiente de definir]]
- Los precios no incluyen impuestos, comisiones del medio de pago ni costos de terceros, salvo indicación expresa. [[confirmar tratamiento de impuestos y comisiones de PayPal]]
- El retraso injustificado en los pagos puede suspender el trabajo y la entrega hasta regularizarlo.'''),
 ('cliente', 'Responsabilidades del cliente', '''- Entregar a tiempo la información, el contenido y las aprobaciones necesarias.
- Contar con los derechos de uso de los textos, imágenes, marcas y demás materiales que nos suministre.
- Adquirir, registrar y administrar con sus propias cuentas el dominio, el hosting, el correo corporativo y demás suscripciones de terceros.
- Revisar y aprobar los entregables dentro de plazos razonables.
- Cumplir las leyes aplicables a su negocio y al uso del producto entregado.'''),
 ('ennef', 'Responsabilidades de ENNEF', '''- Ejecutar el trabajo descrito en la cotización con diligencia profesional.
- Mantener informado al cliente del avance y comunicar con anticipación cualquier cambio relevante.
- Entregar los resultados conforme al alcance aceptado y, tras el pago correspondiente, el código fuente indicado en la sección de entrega.'''),
 ('plazos', 'Plazos de entrega', '''Los plazos se acuerdan individualmente en cada cotización y dependen de que el cliente entregue a tiempo la información y las aprobaciones. Los retrasos atribuibles al cliente o a proveedores externos amplían el plazo en forma proporcional.'''),
 ('revisiones', 'Revisiones y modificaciones', '''Cada cotización indica cuántas rondas de revisión incluye. Una ronda es un conjunto consolidado de comentarios sobre lo ya entregado. Los cambios que modifiquen el alcance original o agreguen funcionalidades se cotizan por separado y requieren aceptación antes de comenzar.'''),
 ('terceros', 'Componentes y servicios de terceros', '''Los proyectos pueden incluir librerías, fuentes, plantillas, imágenes u otros componentes de terceros, que conservan sus propias licencias y condiciones. El cliente debe respetarlas. ENNEF no es responsable por cambios, interrupciones o precios de proveedores externos (dominio, hosting, correo, pasarelas de pago, etc.).'''),
 ('propiedad', 'Propiedad intelectual', '''Una vez recibido el pago total del servicio, el cliente obtiene los derechos de uso sobre los entregables creados específicamente para él (diseño y código). [[decisión pendiente: cesión de la titularidad o licencia perpetua de uso; confirmar con ENNEF y asesor legal]] ENNEF conserva la titularidad de sus herramientas, plantillas, librerías y conocimientos previos o de uso general, y de los componentes de terceros, que siguen sus licencias. ENNEF puede reutilizar conocimientos generales y componentes no confidenciales en otros proyectos.'''),
 ('codigo', 'Entrega del código fuente', '''ENNEF entrega el código fuente correspondiente al alcance contratado después de confirmar el pago. La entrega no incluye la publicación, configuración de servidores ni el mantenimiento, que se cotizan por separado salvo que se incluyan expresamente por escrito.'''),
 ('confidencialidad', 'Confidencialidad', '''Cada parte mantendrá confidencial la información no pública de la otra que reciba para el proyecto y la usará solo para ese fin. Esta obligación no aplica a información que sea pública, que ya se conociera legítimamente o que deba divulgarse por ley o por orden de autoridad competente. [[plazo de vigencia de la confidencialidad pendiente de definir]]'''),
 ('cancelacion', 'Cancelación de proyectos', '''El cliente puede cancelar un proyecto en cualquier momento mediante aviso escrito. ENNEF puede cancelar por incumplimiento grave del cliente (por ejemplo, falta de pago o de información esenciales) tras un aviso razonable. Los reembolsos y cobros por el trabajo realizado se determinan según la [política de reembolsos](/legal/politica-de-reembolsos/).'''),
 ('responsabilidad', 'Limitación de responsabilidad', '''En la medida permitida por la ley, ENNEF no responde por daños indirectos, lucro cesante, pérdida de ventas, tráfico, datos o reputación, y su responsabilidad total frente al cliente por un proyecto se limita al monto efectivamente pagado por ese proyecto. Esta limitación no excluye la responsabilidad por dolo, fraude, negligencia grave ni aquella que no pueda excluirse legalmente, y no afecta los derechos irrenunciables de los consumidores. [[revisión legal: confirmar el alcance de la limitación]]'''),
 ('disputas', 'Resolución de disputas', '''Las partes intentarán resolver cualquier controversia de buena fe, primero escribiendo a {email}. Si no se resuelve en un plazo razonable, podrá acudirse a [[mecanismo y foro pendientes de definir: tribunales de Santo Domingo, mediación o arbitraje]]. Si usas PayPal, conservas el derecho de abrir una disputa conforme a sus reglas; ver la [política de reembolsos](/legal/politica-de-reembolsos/).'''),
 ('ley', 'Legislación aplicable', '''Estos términos se rigen por las leyes de la República Dominicana, incluida la Ley 126-02 sobre Comercio Electrónico, Documentos y Firmas Digitales en lo relativo a la validez de la contratación por medios electrónicos, **sin perjuicio de los derechos obligatorios que la ley de tu país de residencia te reconozca como consumidor**. [[revisión legal: confirmar ley aplicable y jurisdicción para clientes internacionales]]'''),
 ('cambios', 'Cambios a estos términos', '''Podemos actualizar estos términos. Los cambios no afectan los proyectos ya aceptados, que se rigen por la versión vigente al aceptarlos.'''),
 ('contacto', 'Contacto', '''{email} · Dirección postal: [[dirección pendiente de configurar]]'''),
 ('anexo-a', 'Anexo A — Oferta de página web básica en US$90 (clientes en EE. UU.)', '''Esta oferta es un **servicio de desarrollo web de pago único**. No es una suscripción y no se renueva.

- **Precio:** US$90, pago único por una página web básica. [[definir el alcance exacto de «página web básica»: número de secciones, idiomas, formulario, etc.]]
- **Sin adelanto:** no se solicita ningún pago antes de ver el diseño.
- **Vista previa:** el cliente recibe una vista previa del diseño.
- **Aprobación y pago:** una vez aprobada la vista previa, ENNEF solicita el pago mediante PayPal.
- **Entrega:** el código fuente se entrega después de confirmar el pago.
- **Revisiones:** incluye una (1) ronda de revisiones.
- **No incluido:** dominio, hosting, correo corporativo y suscripciones de terceros, que el cliente contrata y administra con sus propias cuentas.
- **No incluido:** publicación y mantenimiento, que se cotizan por separado.
- **Funcionalidades adicionales:** se cotizan por separado antes de realizarse.

Rigen además estos términos, la [política de reembolsos](/legal/politica-de-reembolsos/) y el [descargo de responsabilidad](/legal/descargo-de-responsabilidad/).'''),
 ]),
'en': dict(
 title='Terms of Service | Ennef', desc='Terms for ENNEF web development, systems and automation services, including the US$90 basic website offer.',
 h1='Terms of Service',
 intro='These terms govern the hiring of ENNEF services. By accepting a quote or paying for a service, you accept these terms, together with the refund policy and the service disclaimer.',
 sections=[
 ('services', 'Description and scope of services', '''ENNEF provides web development, business systems, web applications, automation and digital products. The specific scope of each project is the one described in the quote or proposal accepted by the client. Anything not described there is not part of the service. See also the [service disclaimer](/en/legal/service-disclaimer/).'''),
 ('quotes', 'Quotes and acceptance', '''Quotes state scope, price and estimated timeline, and are valid for the period stated in them. [[standard quote validity to be defined]] A project is accepted when the client confirms it in writing (email or message) or makes the agreed payment. The specific terms of the US$90 offer are described in [Annex A](#annex-a).'''),
 ('payment', 'Payment terms', '''- Prices are stated in the currency shown in the quote (Dominican pesos, RD$, or U.S. dollars, US$).
- Payments from international clients are made through PayPal unless another method is agreed in writing.
- For custom projects, the payment schedule (deposit, milestones and balance) is set in the quote. [[standard payment structure to be defined]]
- Prices do not include taxes, payment-method fees or third-party costs unless expressly stated. [[confirm treatment of taxes and PayPal fees]]
- Unjustified late payment may suspend work and delivery until resolved.'''),
 ('client', 'Client responsibilities', '''- Provide the information, content and approvals needed on time.
- Hold the rights to use the text, images, trademarks and other materials the client provides.
- Purchase, register and manage, under their own accounts, the domain, hosting, corporate email and other third-party subscriptions.
- Review and approve deliverables within reasonable timeframes.
- Comply with the laws applicable to their business and to the use of the delivered product.'''),
 ('ennef', 'ENNEF responsibilities', '''- Perform the work described in the quote with professional diligence.
- Keep the client informed of progress and give advance notice of any relevant change.
- Deliver results according to the accepted scope and, after the corresponding payment, the source code described in the delivery section.'''),
 ('timelines', 'Delivery timelines', '''Timelines are agreed individually in each quote and depend on the client providing information and approvals on time. Delays attributable to the client or to external providers extend the timeline proportionally.'''),
 ('revisions', 'Revisions and changes', '''Each quote states how many revision rounds it includes. A round is one consolidated set of feedback on what has already been delivered. Changes that alter the original scope or add features are quoted separately and need acceptance before work begins.'''),
 ('third-party', 'Third-party components and services', '''Projects may include libraries, fonts, templates, images or other third-party components, which keep their own licenses and terms. The client must respect them. ENNEF is not responsible for changes, outages or pricing of external providers (domain, hosting, email, payment gateways, etc.).'''),
 ('ip', 'Intellectual property', '''Once full payment for the service is received, the client obtains the rights to use the deliverables created specifically for them (design and code). [[pending decision: assignment of ownership or perpetual license of use; confirm with ENNEF and a legal advisor]] ENNEF retains ownership of its tools, templates, libraries and prior or general-purpose know-how, and of third-party components, which follow their own licenses. ENNEF may reuse general knowledge and non-confidential components in other projects.'''),
 ('source-code', 'Source code delivery', '''ENNEF delivers the source code corresponding to the contracted scope after payment is confirmed. Delivery does not include publishing, server configuration or maintenance, which are quoted separately unless expressly included in writing.'''),
 ('confidentiality', 'Confidentiality', '''Each party will keep the other's non-public information received for the project confidential and use it only for that purpose. This obligation does not apply to information that is public, was already lawfully known, or must be disclosed by law or by order of a competent authority. [[confidentiality term to be defined]]'''),
 ('cancellation', 'Project cancellation', '''The client may cancel a project at any time with written notice. ENNEF may cancel for the client's serious breach (for example, non-payment or failure to provide essential information) after reasonable notice. Refunds and charges for work performed are determined under the [refund policy](/en/legal/refund-policy/).'''),
 ('liability', 'Limitation of liability', '''To the extent permitted by law, ENNEF is not liable for indirect damages, lost profits, or loss of sales, traffic, data or reputation, and its total liability to the client for a project is limited to the amount actually paid for that project. This limitation does not exclude liability for willful misconduct, fraud or gross negligence, or any liability that cannot be excluded by law, and does not affect consumers' non-waivable rights. [[legal review: confirm the scope of the limitation]]'''),
 ('disputes', 'Dispute resolution', '''The parties will try to resolve any dispute in good faith, first by writing to {email}. If it is not resolved within a reasonable time, the parties may turn to [[mechanism and forum to be defined: courts of Santo Domingo, mediation or arbitration]]. If you pay through PayPal, you keep the right to open a dispute under its rules; see the [refund policy](/en/legal/refund-policy/).'''),
 ('law', 'Governing law', '''These terms are governed by the laws of the Dominican Republic, including Law 126-02 on Electronic Commerce, Digital Documents and Signatures regarding the validity of contracting by electronic means, **without prejudice to the mandatory rights that the law of your country of residence grants you as a consumer**. [[legal review: confirm governing law and jurisdiction for international clients]]'''),
 ('changes', 'Changes to these terms', '''We may update these terms. Changes do not affect projects already accepted, which are governed by the version in force when accepted.'''),
 ('contact', 'Contact', '''{email} · Postal address: [[address pending configuration]]'''),
 ('annex-a', 'Annex A — US$90 basic website offer (U.S. clients)', '''This offer is a **one-time web development service**. It is not a subscription and does not renew.

- **Price:** US$90, a single payment for one basic web page. [[define the exact scope of “basic web page”: number of sections, languages, contact form, etc.]]
- **No advance payment:** no payment is requested before you see the design.
- **Preview:** the client receives a design preview.
- **Approval and payment:** once the preview is approved, ENNEF requests payment through PayPal.
- **Delivery:** the source code is delivered after payment is confirmed.
- **Revisions:** one (1) round of revisions is included.
- **Not included:** domain, hosting, corporate email and third-party subscriptions, which the client buys and manages under their own accounts.
- **Not included:** publishing and maintenance, which are quoted separately.
- **Additional features:** quoted separately before any work is done.

These terms, the [refund policy](/en/legal/refund-policy/) and the [service disclaimer](/en/legal/service-disclaimer/) also apply.'''),
 ]),
}

# ───────────────────────── REFUND ─────────────────────────
C['refund'] = {
'es': dict(
 title='Política de reembolsos | Ennef', desc='Cuándo y cómo se reembolsan los pagos por servicios de ENNEF, según el estado del proyecto, y cómo funcionan las disputas por PayPal.',
 h1='Política de reembolsos',
 intro='Esta política explica cómo tratamos los reembolsos según la etapa del proyecto. No limita los derechos que la ley aplicable te reconozca como consumidor.',
 sections=[
 ('principios', 'Principios generales', '''- Evaluamos cada caso de forma individual y de buena fe.
- Reembolsamos en proporción al trabajo no realizado o no conforme con lo acordado.
- Esta política no excluye ni limita los derechos irrenunciables que la ley de tu país pueda reconocerte.
- Los reembolsos se hacen por el mismo medio de pago utilizado (normalmente PayPal). El tiempo en que el dinero aparece depende de PayPal o de tu banco.'''),
 ('no-iniciados', 'Proyectos todavía no iniciados', '''Si cancelas antes de que ENNEF haya comenzado a trabajar, reembolsamos el **100 %** de lo pagado, menos los costos de terceros ya incurridos a tu solicitud (si los hubiera, te los detallaremos). En la oferta de US$90 no se paga antes de ver la vista previa; si hubo un pago por error antes de esa etapa, se reembolsa completo.'''),
 ('desarrollo', 'Proyectos en desarrollo', '''Si cancelas con el proyecto en marcha, reembolsamos la parte correspondiente al trabajo **aún no realizado**, calculada según el avance del proyecto, y te enviamos un resumen de lo realizado. Los costos de terceros ya incurridos no son reembolsables. [[criterio de cálculo (por hitos o proporcional) pendiente de confirmar]]'''),
 ('aprobados', 'Diseños aprobados por el cliente', '''Cuando apruebas un diseño o vista previa, el trabajo de diseño se considera realizado. En ese caso el reembolso se limita al trabajo posterior a la aprobación que no se haya ejecutado, sin perjuicio de que, si el resultado final no coincide con el diseño aprobado, aplique lo previsto para incumplimiento del alcance.'''),
 ('completados', 'Proyectos completados', '''Una vez entregado el proyecto conforme al alcance acordado, no hay reembolso por simple cambio de opinión. Sí corregimos sin costo los defectos o incumplimientos del alcance que nos informes dentro de [[plazo de garantía pendiente de definir, p. ej. 14 días]] desde la entrega.'''),
 ('incumplimiento', 'Incumplimiento del alcance acordado', '''Si lo entregado no cumple lo acordado por escrito, primero lo corregimos en un plazo razonable. Si no es posible corregirlo o no lo hacemos en ese plazo, reembolsamos la parte del precio que corresponda a lo no entregado o no conforme.'''),
 ('duplicados', 'Pagos duplicados', '''Si pagaste dos veces lo mismo, reembolsamos el pago duplicado completo, en un plazo de [[plazo pendiente de definir, p. ej. 5 días hábiles]] desde que lo confirmemos.'''),
 ('cancelaciones', 'Cancelaciones', '''La cancelación se rige por los [términos y condiciones](/legal/terminos-y-condiciones/) y por las reglas anteriores según la etapa del proyecto.'''),
 ('paypal', 'Disputas mediante PayPal', '''Te pedimos que nos escribas primero a {email}: la mayoría de los problemas se resuelven más rápido así. Esto **no limita tu derecho** a abrir una disputa o reclamación con PayPal ni con el emisor de tu tarjeta. PayPal establece sus propios plazos y requisitos, que puedes consultar en sus condiciones vigentes. Si se abre una disputa, responderemos con la documentación del servicio: cotización o vista previa, aprobación del cliente, confirmación de pago y entrega. [[revisión legal: confirmar el tratamiento de servicios intangibles bajo las condiciones vigentes de PayPal]]'''),
 ('como', 'Cómo solicitar un reembolso', '''Escribe a {email} con el asunto «Reembolso», indica el identificador de la transacción de PayPal, el motivo y, si aplica, qué parte del servicio no se cumplió. Respondemos en un plazo de [[plazo pendiente de definir, p. ej. 5 días hábiles]].'''),
 ]),
'en': dict(
 title='Refund Policy | Ennef', desc='When and how payments for ENNEF services are refunded, depending on project stage, and how PayPal disputes work.',
 h1='Refund Policy',
 intro='This policy explains how we handle refunds depending on the project stage. It does not limit the rights that applicable law gives you as a consumer.',
 sections=[
 ('principles', 'General principles', '''- We assess each case individually and in good faith.
- We refund in proportion to the work not performed or not conforming to what was agreed.
- This policy does not exclude or limit the non-waivable rights your local law may give you.
- Refunds go back through the same payment method used (usually PayPal). How long the money takes to appear depends on PayPal or your bank.'''),
 ('not-started', 'Projects not yet started', '''If you cancel before ENNEF has started work, we refund **100%** of what you paid, minus any third-party costs already incurred at your request (if any, we will itemize them). In the US$90 offer nothing is paid before you see the preview; if a payment was made by mistake before that stage, it is refunded in full.'''),
 ('in-progress', 'Projects in development', '''If you cancel while the project is under way, we refund the portion corresponding to work **not yet performed**, calculated from project progress, and we send you a summary of what was done. Third-party costs already incurred are not refundable. [[calculation method (by milestone or pro rata) to be confirmed]]'''),
 ('approved', 'Designs approved by the client', '''Once you approve a design or preview, the design work is considered performed. In that case the refund is limited to post-approval work that has not been carried out, without prejudice to the provisions for scope non-compliance if the final result does not match the approved design.'''),
 ('completed', 'Completed projects', '''Once the project is delivered according to the agreed scope, there is no refund for a mere change of mind. We do fix, at no cost, defects or scope non-compliance you report within [[warranty period to be defined, e.g., 14 days]] of delivery.'''),
 ('scope', 'Failure to meet the agreed scope', '''If what was delivered does not meet what was agreed in writing, we first correct it within a reasonable time. If it cannot be corrected, or we do not do so within that time, we refund the part of the price corresponding to what was not delivered or not conforming.'''),
 ('duplicates', 'Duplicate payments', '''If you paid twice for the same thing, we refund the full duplicate payment within [[period to be defined, e.g., 5 business days]] of confirming it.'''),
 ('cancellations', 'Cancellations', '''Cancellation is governed by the [terms of service](/en/legal/terms-of-service/) and by the rules above according to the project stage.'''),
 ('paypal', 'Disputes through PayPal', '''We ask that you write to us first at {email}: most problems get solved faster that way. This **does not limit your right** to open a dispute or claim with PayPal or with your card issuer. PayPal sets its own deadlines and requirements, which you can find in its current terms. If a dispute is opened, we will respond with the service documentation: quote or preview, client approval, payment confirmation and delivery. [[legal review: confirm treatment of intangible services under PayPal's current terms]]'''),
 ('how', 'How to request a refund', '''Write to {email} with the subject “Refund”, include the PayPal transaction ID, the reason and, if applicable, which part of the service was not fulfilled. We reply within [[period to be defined, e.g., 5 business days]].'''),
 ]),
}

# ───────────────────────── DISCLAIMER ─────────────────────────
C['disclaimer'] = {
'es': dict(
 title='Descargo de responsabilidad | Ennef', desc='Qué incluyen y qué no incluyen los servicios de desarrollo de ENNEF: dominio, hosting, correo, código fuente, soporte y resultados.',
 h1='Descargo de responsabilidad',
 intro='Aquí explicamos con claridad qué incluyen nuestros servicios de desarrollo y qué queda fuera, para que no haya sorpresas.',
 sections=[
 ('precios', 'Qué incluyen los precios', '''Los precios de desarrollo **no incluyen** dominios, hosting, correo corporativo ni suscripciones de terceros, salvo acuerdo escrito.'''),
 ('cuentas', 'Servicios en tus propias cuentas', '''El cliente debe adquirir, registrar y administrar el dominio, el hosting, el correo corporativo y demás servicios externos **bajo sus propias cuentas**. Así conserva el control y la titularidad de esos servicios.'''),
 ('codigo', 'Código fuente', '''ENNEF suministra el código fuente correspondiente al alcance contratado **después de recibir el pago**.'''),
 ('adicionales', 'Servicios que se cotizan por separado', '''La configuración, publicación, mantenimiento y soporte continuo se cotizan por separado, salvo que estén expresamente incluidos por escrito. Las nuevas funcionalidades fuera del alcance original requieren una cotización adicional.'''),
 ('resultados', 'Sin garantía de resultados comerciales', '''ENNEF no garantiza ventas, tráfico, conversiones ni posiciones específicas en motores de búsqueda. Estos resultados dependen de factores que están fuera de nuestro control.'''),
 ('contenido', 'Contenido del cliente', '''El cliente es responsable de contar con los derechos de uso del contenido que suministra (textos, imágenes, marcas, etc.).'''),
 ('licencias', 'Componentes de terceros', '''Los componentes de terceros conservan sus respectivas licencias.'''),
 ('proveedores', 'Proveedores externos', '''ENNEF no se hace responsable de interrupciones atribuibles a proveedores externos (hosting, dominio, correo, pasarelas de pago, plataformas), sin excluir las responsabilidades que la ley establezca como obligatorias.'''),
 ('oferta', 'Oferta de US$90', '''La oferta de página web básica en US$90 es un servicio de desarrollo de pago único, no una suscripción. Sus condiciones completas están en el [Anexo A de los términos y condiciones](/legal/terminos-y-condiciones/#anexo-a).'''),
 ('contacto', 'Preguntas', '''Si algo no está claro antes de contratar, escríbenos a {email}.'''),
 ]),
'en': dict(
 title='Service Disclaimer | Ennef', desc='What ENNEF development services do and do not include: domain, hosting, email, source code, support and results.',
 h1='Service Disclaimer',
 intro='Here we explain clearly what our development services include and what is left out, so there are no surprises.',
 sections=[
 ('pricing', 'What prices include', '''Development prices **do not include** domains, hosting, corporate email or third-party subscriptions, unless agreed in writing.'''),
 ('accounts', 'Services under your own accounts', '''The client must buy, register and manage the domain, hosting, corporate email and other external services **under their own accounts**. That way you keep control and ownership of those services.'''),
 ('code', 'Source code', '''ENNEF provides the source code corresponding to the contracted scope **after receiving payment**.'''),
 ('extras', 'Services quoted separately', '''Setup, publishing, maintenance and ongoing support are quoted separately unless expressly included in writing. New features outside the original scope require an additional quote.'''),
 ('results', 'No guarantee of business results', '''ENNEF does not guarantee sales, traffic, conversions or specific search engine rankings. These results depend on factors outside our control.'''),
 ('content', 'Client content', '''The client is responsible for holding the rights to use the content they provide (text, images, trademarks, etc.).'''),
 ('licenses', 'Third-party components', '''Third-party components keep their respective licenses.'''),
 ('providers', 'External providers', '''ENNEF is not responsible for interruptions attributable to external providers (hosting, domain, email, payment gateways, platforms), without excluding liabilities that the law makes mandatory.'''),
 ('offer', 'US$90 offer', '''The US$90 basic website offer is a one-time development service, not a subscription. Its full terms are in [Annex A of the terms of service](/en/legal/terms-of-service/#annex-a).'''),
 ('contact', 'Questions', '''If anything is unclear before hiring, write to us at {email}.'''),
 ]),
}

# ───────────────────────── UNSUBSCRIBE (texto de la página; el formulario lo añade el generador) ─────────────────────────
C['unsub'] = {
'es': dict(
 title='Cancelar suscripción | Ennef', desc='Solicita dejar de recibir comunicaciones comerciales de ENNEF. Solo necesitamos tu correo electrónico.',
 h1='Cancelar suscripción',
 intro='Escribe tu correo para dejar de recibir comunicaciones comerciales de ENNEF. No necesitas iniciar sesión, no tiene costo y no pedimos otros datos.',
 sections=[
 ('como', 'Cómo funciona', '''- Solo pedimos tu dirección de correo electrónico.
- Verás una confirmación únicamente cuando tu solicitud haya quedado registrada.
- Procesamos las solicitudes en un máximo de **10 días hábiles**. Mientras tanto, es posible que recibas algún mensaje que ya estuviera programado.
- Este mecanismo permanece disponible al menos 30 días después de cada comunicación comercial.
- No usaremos tu dirección en futuras campañas ni la venderemos o transferiremos.
- Podremos seguir enviándote mensajes transaccionales (por ejemplo, sobre un proyecto en curso o una factura).'''),
 ('alternativa', 'Alternativa por correo', '''También puedes escribir a {email} con el asunto «Cancelar suscripción» desde la dirección que quieres excluir.'''),
 ('datos', 'Qué guardamos', '''Guardamos tu correo, la fecha de la solicitud, el idioma y un identificador técnico irreversible de la conexión para frenar abusos. Ver la [política de privacidad](/legal/politica-de-privacidad/).'''),
 ]),
'en': dict(
 title='Unsubscribe | Ennef', desc='Ask to stop receiving commercial emails from ENNEF. We only need your email address.',
 h1='Unsubscribe',
 intro='Enter your email address to stop receiving commercial communications from ENNEF. No login is needed, it is free and we do not ask for any other information.',
 sections=[
 ('how', 'How it works', '''- We only ask for your email address.
- You will see a confirmation only when your request has been recorded.
- We process requests within **10 business days**. In the meantime you may still receive a message that was already scheduled.
- This mechanism stays available for at least 30 days after each commercial communication.
- We will not use your address in future campaigns, nor sell or transfer it.
- We may still send you transactional messages (for example, about an ongoing project or an invoice).'''),
 ('alternative', 'Alternative by email', '''You can also write to {email} with the subject “Unsubscribe” from the address you want excluded.'''),
 ('data', 'What we store', '''We store your email address, the request date, the language and an irreversible technical identifier of the connection to curb abuse. See the [privacy policy](/en/legal/privacy-policy/).'''),
 ]),
}
