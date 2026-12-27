# Activar el sistema de exclusión (cancelar suscripción)

El formulario de `/legal/cancelar-suscripcion/` y `/en/legal/unsubscribe/` envía el correo a `POST https://ennefrd-cotizaciones.vercel.app/api/unsubscribe`
(`cotizaciones/api/unsubscribe.js`). La función guarda la solicitud en Supabase y **solo responde `ok: true` cuando quedó registrada**.
Mientras falte alguna de las configuraciones de abajo, responde 503 y la página muestra un error (nunca una falsa confirmación).

## Lo que hace falta (nada de esto está configurado todavía)

1. **Un proyecto de Supabase para el sitio.** Los proyectos existentes en la cuenta (Ennef Noir, Ennef Nails, App) son de otros productos; este sitio no usa Supabase hoy.
   Recomendación: crear un proyecto propio (o decidir conscientemente reutilizar uno) para no mezclar datos.
2. **Aplicar la migración** `supabase/migrations/20261227000000_email_suppressions.sql` (SQL Editor de Supabase o `supabase db push`).
   Crea `email_suppressions` y `unsubscribe_rate_limits` con RLS activado **sin políticas** (ni `anon` ni `authenticated` pueden leer o escribir), más las funciones
   `request_unsubscribe`, `is_suppressed` y `add_business_days`, ejecutables solo por `service_role`.
3. **Variables de entorno en el proyecto de Vercel `ennefrd-cotizaciones`** (Settings → Environment Variables):
   - `SUPABASE_URL` — URL del proyecto.
   - `SUPABASE_SERVICE_ROLE_KEY` — clave `service_role` (secreta; solo en Vercel, jamás en el navegador ni en el repositorio).
   - `UNSUBSCRIBE_HASH_SALT` — cadena larga y aleatoria (p. ej. `openssl rand -hex 32`). Sirve para guardar un hash de la conexión, no la IP.
   Después, redeploy del proyecto.
4. **Probar de punta a punta** en producción con un correo propio: enviar el formulario, comprobar la confirmación y que la fila aparezca en `email_suppressions`.

## Procedimiento operativo (CAN-SPAM)

- **Antes de cada envío comercial**, excluir a quien esté en la lista:
  ```sql
  select email from public.email_suppressions;           -- lista completa (rol service_role / panel de Supabase)
  select public.is_suppressed('persona@ejemplo.com');    -- consulta individual
  ```
  Importa esa lista a la herramienta de envío (p. ej. suprimidos de Resend) o filtra con ella tu audiencia.
- **Plazo:** procesar cada solicitud en un máximo de **10 días hábiles**. Pendientes y vencimientos:
  ```sql
  select email, requested_at, due_by from public.email_suppressions where status = 'pending' order by due_by;
  update public.email_suppressions set status = 'processed', processed_at = now() where email = 'persona@ejemplo.com';
  ```
  `due_by` cuenta solo lunes a viernes (no considera feriados dominicanos ni estadounidenses; es una cota conservadora).
- **Disponibilidad:** mantener la página y la API operativas al menos **30 días** después de cada comunicación comercial.
- **Nunca** reutilizar ni transferir direcciones excluidas. La lista se conserva mientras se envíen comunicaciones comerciales.
- **Cada correo comercial** debe incluir: enlace a la página de exclusión (puede prefijar el correo: `/legal/cancelar-suscripcion/?email=persona@ejemplo.com`),
  la dirección postal comercial válida, remitente y asunto no engañosos, e indicar que es publicidad.
- Para campañas masivas conviene agregar el encabezado `List-Unsubscribe` / One-Click (RFC 8058); requiere un endpoint adicional y no está implementado.

## Pruebas

- API: `node --test cotizaciones/test/unsubscribe.test.js` (9 pruebas con la base de datos simulada).
- SQL: la migración se probó en PostgreSQL 16 local con roles equivalentes a Supabase: duplicados, límite de 5 solicitudes/hora por origen, correo inválido, denegación a `anon`/`authenticated` y acceso de `service_role`.
