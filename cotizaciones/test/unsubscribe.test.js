// Ejecutar: node --test cotizaciones/test
const test = require('node:test');
const assert = require('node:assert');
const handler = require('../api/unsubscribe.js');

function call({ method = 'POST', origin = 'https://ennefrd.com', body = {}, headers = {} } = {}) {
  return new Promise(resolve => {
    const res = { headers: {}, statusCode: 0, body: undefined,
      setHeader(k, v) { this.headers[k] = v; }, status(c) { this.statusCode = c; return this; },
      json(b) { this.body = b; resolve(this); return this; }, end() { resolve(this); return this; } };
    handler({ method, headers: { origin, 'x-forwarded-for': '203.0.113.9', ...headers }, body, socket: {} }, res);
  });
}
const ENV = { SUPABASE_URL: 'https://x.supabase.co', SUPABASE_SERVICE_ROLE_KEY: 'k', UNSUBSCRIBE_HASH_SALT: 's' };
const setEnv = on => Object.keys(ENV).forEach(k => on ? (process.env[k] = ENV[k]) : delete process.env[k]);
const mockRpc = status => { global.fetch = async (url, init) => { mockRpc.last = { url, init }; return { ok: true, json: async () => ({ status }) }; }; };

test('rechaza orígenes no permitidos', async () => { assert.equal((await call({ origin: 'https://evil.example' })).statusCode, 403); });
test('OPTIONS responde 204', async () => { assert.equal((await call({ method: 'OPTIONS' })).statusCode, 204); });
test('GET no permitido', async () => { assert.equal((await call({ method: 'GET' })).statusCode, 405); });
test('correo inválido -> 400', async () => { setEnv(true); assert.equal((await call({ body: { email: 'no-es-correo' } })).statusCode, 400); });
test('honeypot -> 400 sin llamar a la base de datos', async () => {
  setEnv(true); let called = false; global.fetch = async () => { called = true; };
  assert.equal((await call({ body: { email: 'a@b.co', website: 'spam' } })).statusCode, 400); assert.equal(called, false);
});
test('sin configuración -> 503 y nunca ok:true', async () => {
  setEnv(false); const r = await call({ body: { email: 'a@b.co' } });
  assert.equal(r.statusCode, 503); assert.notEqual(r.body.ok, true);
});
test('registro nuevo y duplicado -> 200 ok:true; envía correo normalizado y IP con hash', async () => {
  setEnv(true);
  for (const s of ['created', 'exists']) {
    mockRpc(s); const r = await call({ body: { email: '  Persona@Example.COM ', lang: 'en' } });
    assert.equal(r.statusCode, 200); assert.deepEqual(r.body, { ok: true });
    const sent = JSON.parse(mockRpc.last.init.body);
    assert.equal(sent.p_email, 'persona@example.com');
    assert.match(sent.p_ip_hash, /^[0-9a-f]{64}$/); assert.ok(!JSON.stringify(sent).includes('203.0.113.9'));
    assert.ok(mockRpc.last.url.endsWith('/rest/v1/rpc/request_unsubscribe'));
  }
});
test('rate limit -> 429', async () => { setEnv(true); mockRpc('rate_limited'); const r = await call({ body: { email: 'a@b.co' } }); assert.equal(r.statusCode, 429); assert.notEqual(r.body.ok, true); });
test('error de la base de datos -> 502, nunca ok:true', async () => {
  setEnv(true); global.fetch = async () => ({ ok: false, json: async () => ({}) });
  const r = await call({ body: { email: 'a@b.co' } }); assert.equal(r.statusCode, 502); assert.notEqual(r.body.ok, true);
});
