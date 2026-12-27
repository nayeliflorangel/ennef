# Revisión legal pendiente

Los textos de `/legal/` (ES) y `/en/legal/` (EN) son borradores redactados para revisión; **no son asesoría legal**. Todo dato sin confirmar está marcado en las páginas
con el resaltado `[PENDIENTE: …]` / `[PENDING: …]`. Para encontrarlos: `grep -rn "PENDIENTE\|PENDING" legal en/legal index.html en/index.html`.
Textos fuente: `scripts/legal_content.py`; regenerar con `bash scripts/build-all.sh`. Fecha de actualización: `LEGAL_UPDATED` en `scripts/sitelib.py` (actualizar al publicar).

## Datos del negocio que solo ENNEF puede dar
1. Razón social, RNC / registro comercial y domicilio legal.
2. **Dirección postal comercial válida** (obligatoria en todo correo comercial; CAN-SPAM). Aparece como marcador en el pie de todas las páginas y en la política de privacidad.
3. Proveedores realmente usados además de los listados (correo corporativo, facturación, CRM, etc.).
4. Quién usa Supabase y en qué región, una vez creado el proyecto.

## Decisiones de negocio
5. Alcance exacto de la «página web básica» de US$90 (secciones, idiomas, formulario, etc.).
6. Propiedad intelectual: ¿cesión de titularidad al cliente o licencia perpetua de uso?
7. Estructura de pagos de proyectos personalizados (anticipo/hitos/saldo), vigencia de cotizaciones, impuestos y comisiones de PayPal.
8. Plazos: garantía tras la entrega, respuesta a reembolsos, reembolso de pagos duplicados, cálculo del reembolso en proyectos en desarrollo (por hitos o proporcional).
9. Política de envío de correos comerciales (¿solo a quien lo pida expresamente?).
10. Plazos de conservación de datos (solicitudes, proyectos, facturación).

## Puntos que debe revisar un profesional jurídico
11. **Ley 172-13** (protección de datos, RD): bases de tratamiento, plazos de respuesta a derechos, requisitos de transferencia internacional y obligaciones de registro/aviso, si las hubiera.
    *No se pudo leer el texto oficial desde este entorno; la política cita la ley solo en términos generales (derechos de acceso, rectificación y cancelación), sin números de artículo.*
12. **Ley 126-02** (comercio electrónico, documentos y firmas digitales): se cita como respaldo de la contratación electrónica; verificar su aplicación y si existen obligaciones de información al consumidor (p. ej. Ley 358-05, no citada).
13. **EE. UU.:** si alguna ley estatal de privacidad aplica a ENNEF (umbrales de ingresos/volumen de datos) y si alguna obligación específica corresponde a vender a consumidores estadounidenses. El texto **no** afirma cumplir CCPA/GDPR/ADA ni otras normas.
14. Ley aplicable, jurisdicción y mecanismo de disputas frente a clientes internacionales, respetando derechos de consumidor irrenunciables.
15. Alcance de la limitación de responsabilidad y de la cláusula de confidencialidad.
16. Tratamiento de servicios intangibles/digitales bajo las condiciones vigentes de PayPal (ver abajo) y redacción de la sección de disputas.
17. Si la publicidad de AdSense a visitantes del EEE/Reino Unido exige un CMP certificado (el aviso actual no lo es).

## Fuentes consultadas (verificadas el 27/12/2026 mediante búsqueda; no se leyeron los textos completos salvo indicación)
- FTC, *CAN-SPAM Act: A Compliance Guide for Business* — https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business
  Confirmado: bajas en máximo 10 días hábiles; el mecanismo debe funcionar al menos 30 días tras el envío; no se puede cobrar ni pedir más datos que el correo, ni exigir más de una página web/respuesta;
  dirección postal válida obligatoria; prohibido vender o transferir direcciones de quienes se dieron de baja. La guía menciona sanciones por correo infractor (la cifra se ajusta por inflación; verificar la vigente).
- Ley 126-02, *sobre Comercio Electrónico, Documentos y Firmas Digitales* — título confirmado en copias de DGII/INDOTEL/WIPO; la fecha de promulgación varía entre fuentes (verificar en la Gaceta Oficial).
- Ley 172-13, *protección integral de los datos personales* — confirmada su existencia y que reconoce acceso, rectificación y cancelación, solo por fuentes secundarias (no se pudo abrir el texto oficial). Hay proyectos de reforma; verificar el texto vigente.
- PayPal — páginas de ayuda/legales (disputas, plazos de 180 días para ciertos casos, derechos de contracargo con tarjeta). La cobertura de bienes y servicios intangibles es **ambigua** entre las páginas consultadas; la política de reembolsos no afirma elegibilidad.
  https://www.paypal.com/us/legalhub/paypal/useragreement-full · https://www.paypal.com/us/legalhub/paypal/buyer-protection
