// Tests for the logbook Worker: node --test worker/   (no dependencies: Node's test runner and Web Crypto)
import { test } from 'node:test';
import assert from 'node:assert/strict';
import worker, { verifyAccess } from './index.js';

const TEAM = 'example.cloudflareaccess.com';
const AUD = 'aud-tag-123';
const ORIGIN = 'https://fluxandfilament.io';

const enc = (o) => Buffer.from(JSON.stringify(o)).toString('base64url');
const { publicKey, privateKey } = await crypto.subtle.generateKey(
  { name: 'RSASSA-PKCS1-v1_5', modulusLength: 2048, publicExponent: new Uint8Array([1, 0, 1]), hash: 'SHA-256' }, true, ['sign', 'verify']);
const other = await crypto.subtle.generateKey(
  { name: 'RSASSA-PKCS1-v1_5', modulusLength: 2048, publicExponent: new Uint8Array([1, 0, 1]), hash: 'SHA-256' }, true, ['sign', 'verify']);
const jwk = { ...(await crypto.subtle.exportKey('jwk', publicKey)), kid: 'k1' };

globalThis.fetch = async (url) => {
  assert.equal(String(url), `https://${TEAM}/cdn-cgi/access/certs`);
  return new Response(JSON.stringify({ keys: [jwk] }));
};

async function token(claims = {}, { key = privateKey, kid = 'k1', alg = 'RS256' } = {}) {
  const now = Math.floor(Date.now() / 1000);
  const head = enc({ alg, kid });
  const body = enc({ aud: [AUD], iss: `https://${TEAM}`, email: 'Reader@Example.com', exp: now + 600, iat: now, ...claims });
  const sig = await crypto.subtle.sign('RSASSA-PKCS1-v1_5', key, new TextEncoder().encode(`${head}.${body}`));
  return `${head}.${body}.${Buffer.from(sig).toString('base64url')}`;
}

// D1 stand-in: just the three statements the Worker runs
function fakeDB() {
  const rows = new Map();
  return {
    rows,
    prepare(sql) {
      return {
        bind(...a) {
          return {
            async all() {
              assert.match(sql, /^SELECT/);
              return { results: [...rows.values()].filter((r) => r.email === a[0]).sort((x, y) => x.path.localeCompare(y.path)) };
            },
            async run() {
              if (sql.startsWith('INSERT')) { const k = `${a[0]} ${a[1]}`; if (!rows.has(k)) rows.set(k, { email: a[0], path: a[1], read_at: a[2] }); }
              else if (sql.startsWith('DELETE') && a.length === 1) { for (const [k, r] of rows) if (r.email === a[0]) rows.delete(k); }
              else if (sql.startsWith('DELETE')) rows.delete(`${a[0]} ${a[1]}`);
              else assert.fail(sql);
            },
          };
        },
      };
    },
  };
}
const PAGES = new Set(['/electronics/dc_motors/', '/electronics/tools/multimeter/']);
const env = () => ({
  ACCESS_TEAM: TEAM, ACCESS_AUD: AUD, DB: fakeDB(),
  ASSETS: { fetch: async (req) => new Response(PAGES.has(new URL(req.url).pathname) ? 'page' : 'missing', { status: PAGES.has(new URL(req.url).pathname) ? 200 : 404 }) },
});
const call = (e, path, { method = 'GET', jwt, origin = ORIGIN } = {}) => {
  const headers = {};
  if (jwt) headers['cf-access-jwt-assertion'] = jwt;
  if (origin) headers.origin = origin;
  return worker.fetch(new Request(`${ORIGIN}${path}`, { method, headers }), e);
};

test('a valid token gives the lower-cased email', async () => {
  assert.equal(await verifyAccess(await token(), env()), 'reader@example.com');
});

test('tokens that must be refused', async () => {
  const e = env();
  const now = Math.floor(Date.now() / 1000);
  assert.equal(await verifyAccess(await token({ aud: ['someone-else'] }), e), null, 'wrong audience');
  assert.equal(await verifyAccess(await token({ iss: 'https://evil.cloudflareaccess.com' }), e), null, 'wrong issuer');
  assert.equal(await verifyAccess(await token({ exp: now - 10 }), e), null, 'expired');
  assert.equal(await verifyAccess(await token({ nbf: now + 3600 }), e), null, 'not yet valid');
  assert.equal(await verifyAccess(await token({}, { key: other.privateKey }), e), null, 'signed by another key');
  assert.equal(await verifyAccess(await token({}, { kid: 'nope' }), e), null, 'unknown key id');
  assert.equal(await verifyAccess(await token({}, { alg: 'none' }), e), null, 'alg none');
  assert.equal(await verifyAccess(await token({ email: '' }), e), null, 'no email');
  assert.equal(await verifyAccess('not.a.jwt', e), null, 'garbage');
  assert.equal(await verifyAccess(undefined, e), null, 'missing');
  assert.equal(await verifyAccess(await token(), { ...e, ACCESS_AUD: '' }), null, 'unconfigured');
  const t = await token();
  const [h, b] = t.split('.');
  const forged = `${h}.${enc({ ...JSON.parse(Buffer.from(b, 'base64url')), email: 'admin@example.com' })}.${t.split('.')[2]}`;
  assert.equal(await verifyAccess(forged, e), null, 'claims changed after signing');
});

test('the API refuses requests without a valid token', async () => {
  const e = env();
  assert.equal((await call(e, '/api/progress')).status, 401);
  assert.equal((await call(e, '/api/progress', { jwt: await token({ aud: ['x'] }) })).status, 401);
  assert.equal((await call(e, '/api/progress?path=/electronics/dc_motors/', { method: 'PUT' })).status, 401);
});

test('mark, list and unmark', async () => {
  const e = env();
  const jwt = await token();
  let r = await call(e, '/api/progress?path=/electronics/dc_motors/', { method: 'PUT', jwt });
  assert.equal(r.status, 200);
  r = await call(e, '/api/progress?path=/electronics/tools/multimeter/', { method: 'PUT', jwt });
  assert.equal(r.status, 200);
  const first = (await (await call(e, '/api/progress', { jwt })).json()).read['/electronics/dc_motors/'];
  await call(e, '/api/progress?path=/electronics/dc_motors/', { method: 'PUT', jwt });   // marking twice keeps the first date
  const body = await (await call(e, '/api/progress', { jwt })).json();
  assert.equal(body.email, 'reader@example.com');
  assert.deepEqual(Object.keys(body.read), ['/electronics/dc_motors/', '/electronics/tools/multimeter/']);
  assert.equal(body.read['/electronics/dc_motors/'], first);
  r = await call(e, '/api/progress?path=/electronics/dc_motors/', { method: 'DELETE', jwt });
  assert.equal(r.status, 200);
  assert.deepEqual(Object.keys((await (await call(e, '/api/progress', { jwt })).json()).read), ['/electronics/tools/multimeter/']);
});

test("one reader can't see another's logbook", async () => {
  const e = env();
  await call(e, '/api/progress?path=/electronics/dc_motors/', { method: 'PUT', jwt: await token() });
  const body = await (await call(e, '/api/progress', { jwt: await token({ email: 'other@example.com' }) })).json();
  assert.deepEqual(body.read, {});
});

test('writes are checked: origin, path shape, real pages, method', async () => {
  const e = env();
  const jwt = await token();
  assert.equal((await call(e, '/api/progress?path=/electronics/dc_motors/', { method: 'PUT', jwt, origin: 'https://evil.example' })).status, 403);
  assert.equal((await call(e, '/api/progress?path=/electronics/dc_motors/', { method: 'PUT', jwt, origin: null })).status, 403);
  for (const p of ['', '/', '/electronics', '/electronics/dc_motors', '//evil.example/x/', '/Electronics/X/', '/a/b/../c/', `/a/${'x'.repeat(300)}/`])
    assert.equal((await call(e, `/api/progress?path=${encodeURIComponent(p)}`, { method: 'PUT', jwt })).status, 400, p);
  assert.equal((await call(e, '/api/progress?path=/electronics/not_a_page/', { method: 'PUT', jwt })).status, 404);
  assert.equal((await call(e, '/api/progress', { method: 'POST', jwt })).status, 405);
  assert.equal((await call(e, '/api/elsewhere', { jwt })).status, 404);
  assert.equal(e.DB.rows.size, 0);
});

test('login returns to the page, and only to this site', async () => {
  const e = env();
  const jwt = await token();
  const loc = async (next) => (await call(e, `/api/login?next=${encodeURIComponent(next)}`, { jwt })).headers.get('location');
  assert.equal(await loc('/electronics/dc_motors/'), `${ORIGIN}/electronics/dc_motors/`);
  assert.equal(await loc('//evil.example/'), `${ORIGIN}/`);
  assert.equal(await loc('https://evil.example/'), `${ORIGIN}/`);
  assert.equal(await loc('/\\evil.example'), `${ORIGIN}/`);
});

test('a reader can download and erase their own log, and only theirs', async () => {
  const e = env();
  const me = await token(), them = await token({ email: 'other@example.com' });
  await call(e, '/api/progress?path=/electronics/dc_motors/', { method: 'PUT', jwt: me });
  await call(e, '/api/progress?path=/electronics/tools/multimeter/', { method: 'PUT', jwt: me });
  await call(e, '/api/progress?path=/electronics/dc_motors/', { method: 'PUT', jwt: them });
  const dl = await call(e, '/api/progress?download=1', { jwt: me });
  assert.match(dl.headers.get('content-disposition'), /attachment/);
  assert.equal(Object.keys((await dl.json()).read).length, 2);
  assert.equal((await call(e, '/api/progress?all=1', { method: 'DELETE', jwt: me, origin: 'https://evil.example' })).status, 403);
  assert.equal((await call(e, '/api/progress?all=1', { method: 'DELETE', jwt: me })).status, 200);
  assert.deepEqual((await (await call(e, '/api/progress', { jwt: me })).json()).read, {});
  assert.deepEqual(Object.keys((await (await call(e, '/api/progress', { jwt: them })).json()).read), ['/electronics/dc_motors/']);
});

test('everything else is the static site', async () => {
  const e = env();
  const r = await call(e, '/electronics/dc_motors/');
  assert.equal(await r.text(), 'page');
});

// R2 stand-in: get(key, { range: Headers }) parsing bytes=a-b, a- and -n the way R2 reports them
function fakeR2(files) {
  return {
    async get(key, opts = {}) {
      const data = files[key];
      if (!data) return null;
      const size = data.length;
      let range;
      const h = opts.range?.get?.('range');
      if (h) {
        const m = /^bytes=(\d*)-(\d*)$/.exec(h);
        if (!m || (m[1] && +m[1] >= size)) throw new Error('unsatisfiable');
        if (m[1] === '') range = { suffix: +m[2] };
        else range = m[2] === '' ? { offset: +m[1] } : { offset: +m[1], length: Math.min(+m[2], size - 1) - +m[1] + 1 };
      }
      const off = range ? (range.suffix !== undefined ? size - range.suffix : range.offset) : 0;
      const len = range ? (range.length ?? (range.suffix ?? size - off)) : size;
      return { size, range, httpEtag: '"e1"', body: new Blob([data.slice(off, off + len)]).stream() };
    },
  };
}
const MP3 = new Uint8Array(Array.from({ length: 100 }, (_, i) => i));
const audioEnv = () => ({ ...env(), AUDIO: fakeR2({ 'radio/feedlines.mp3': MP3 }) });
const get = async (e, path, headers = {}) => worker.fetch(new Request(`${ORIGIN}${path}`, { headers }), e);

test('audio is for signed-in readers only', async () => {
  const r = await get(audioEnv(), '/api/audio/radio/feedlines.mp3');
  assert.equal(r.status, 401);
});

test('audio: the whole file, and ranges for seeking', async () => {
  const e = audioEnv();
  const jwt = { 'cf-access-jwt-assertion': await token() };
  let r = await get(e, '/api/audio/radio/feedlines.mp3', jwt);
  assert.equal(r.status, 200);
  assert.equal(r.headers.get('content-type'), 'audio/mpeg');
  assert.equal(r.headers.get('accept-ranges'), 'bytes');
  assert.match(r.headers.get('cache-control'), /^private/);
  assert.equal((await r.arrayBuffer()).byteLength, 100);
  for (const [h, cr, n, first] of [['bytes=0-1', 'bytes 0-1/100', 2, 0], ['bytes=90-', 'bytes 90-99/100', 10, 90],
    ['bytes=-5', 'bytes 95-99/100', 5, 95], ['bytes=10-500', 'bytes 10-99/100', 90, 10]]) {
    r = await get(e, '/api/audio/radio/feedlines.mp3', { ...jwt, range: h });
    assert.equal(r.status, 206, h);
    assert.equal(r.headers.get('content-range'), cr, h);
    assert.equal(r.headers.get('content-length'), String(n), h);
    const b = new Uint8Array(await r.arrayBuffer());
    assert.equal(b.length, n, h);
    assert.equal(b[0], first, h);
  }
  r = await get(e, '/api/audio/radio/feedlines.mp3', { ...jwt, range: 'bytes=500-' });
  assert.equal(r.status, 416);
});

test('audio: missing files, bad paths and writes are refused', async () => {
  const e = audioEnv();
  const jwt = await token();
  for (const p of ['/api/audio/radio/nothing.mp3', '/api/audio/radio/../secret.mp3', '/api/audio/radio/feedlines.wav', '/api/audio/feedlines']) {
    const r = await get(e, p, { 'cf-access-jwt-assertion': jwt });
    assert.equal(r.status, 404, p);
  }
  const r = await call(e, '/api/audio/radio/feedlines.mp3', { method: 'PUT', jwt });
  assert.equal(r.status, 405);
  const none = await get({ ...env() }, '/api/audio/radio/feedlines.mp3', { 'cf-access-jwt-assertion': jwt });
  assert.equal(none.status, 404);
});
