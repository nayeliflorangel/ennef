// POST /api/unsubscribe  { email }  -> { ok: true } solo cuando la solicitud quedó registrada en la base de datos.
// Requiere las variables de entorno SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY y UNSUBSCRIBE_HASH_SALT (ver docs/UNSUBSCRIBE-SETUP.md).
const crypto = require('crypto');

const ALLOWED_ORIGINS = ['https://ennefrd.com', 'https://www.ennefrd.com'];
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

module.exports = async function unsubscribe(req, res) {
  const origin = req.headers.origin;
  if (!ALLOWED_ORIGINS.includes(origin)) return res.status(403).end();
  res.setHeader('Access-Control-Allow-Origin', origin);
  res.setHeader('Vary', 'Origin');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type');
  res.setHeader('Access-Control-Allow-Methods', 'POST, OPTIONS');
  res.setHeader('Cache-Control', 'no-store');
  if (req.method === 'OPTIONS') return res.status(204).end();
  if (req.method !== 'POST') return res.status(405).end();

  const body = req.body && typeof req.body === 'object' ? req.body : {};
  if (typeof body.website === 'string' && body.website !== '') return res.status(400).json({ ok: false, error: 'invalid' }); // honeypot
  const email = typeof body.email === 'string' ? body.email.trim().toLowerCase() : '';
  if (!email || email.length > 254 || !EMAIL_RE.test(email)) return res.status(400).json({ ok: false, error: 'invalid' });
  const language = body.lang === 'en' ? 'en' : 'es';

  const { SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY, UNSUBSCRIBE_HASH_SALT } = process.env;
  if (!SUPABASE_URL || !SUPABASE_SERVICE_ROLE_KEY || !UNSUBSCRIBE_HASH_SALT) {
    return res.status(503).json({ ok: false, error: 'unavailable' });
  }

  // No guardamos la IP: solo un hash con sal para limitar abusos.
  const forwarded = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim();
  const ip = forwarded || (req.socket && req.socket.remoteAddress) || '';
  const ipHash = crypto.createHash('sha256').update(UNSUBSCRIBE_HASH_SALT + '|' + ip).digest('hex');

  try {
    const response = await fetch(SUPABASE_URL.replace(/\/$/, '') + '/rest/v1/rpc/request_unsubscribe', {
      method: 'POST',
      headers: {
        apikey: SUPABASE_SERVICE_ROLE_KEY,
        Authorization: 'Bearer ' + SUPABASE_SERVICE_ROLE_KEY,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ p_email: email, p_ip_hash: ipHash, p_source: 'web', p_language: language })
    });
    if (!response.ok) return res.status(502).json({ ok: false, error: 'upstream' });
    const result = await response.json();
    const status = result && result.status;
    if (status === 'created' || status === 'exists') return res.status(200).json({ ok: true });
    if (status === 'rate_limited') return res.status(429).json({ ok: false, error: 'rate_limited' });
    if (status === 'invalid') return res.status(400).json({ ok: false, error: 'invalid' });
    return res.status(502).json({ ok: false, error: 'upstream' });
  } catch {
    return res.status(502).json({ ok: false, error: 'upstream' });
  }
};
