// The logbook: an optional, signed-in record of which articles have been read.
//
// Every page is a static file served from dist/ by the ASSETS binding; this Worker runs
// first only for /api/* (wrangler.jsonc run_worker_first). Cloudflare Access sits in front of
// /api/* and does the signing in (a one-time code by email), so no password or session code
// lives here. Access hands each request a signed JWT, Cf-Access-Jwt-Assertion; it is verified
// below against the team's public keys anyway, so a request that somehow bypasses Access gets
// a 401 rather than someone else's logbook.
//
//   GET    /api/login?next=/x/   after Access has signed you in, back to the page you were on
//   GET    /api/progress         { email, read: { "/electronics/dc_motors/": "2026-12-23T…Z", … } }
//   PUT    /api/progress?path=…  mark a page read
//   DELETE /api/progress?path=…  unmark it
//   DELETE /api/progress?all=1   erase this reader's whole log (the privacy notice's self-service delete)
//   GET    /api/progress?download=1   the same JSON as a file, for keeping a copy
//   GET    /api/audio/<section>/<slug>.mp3   an article's narration, signed-in readers only; honours
//                                            Range, which iPhones need to play and seek
//
// Storage: D1, one row per (email, path); worker/schema.sql. Narration: the private R2 bucket
// flux-audio (binding AUDIO), uploaded by audio/ in this repo; it has no public URL.

const PATH_RE = /^\/[a-z0-9_-]+\/(?:[a-z0-9_-]+\/)+$/;   // a page's pathname: /section/slug/ or /section/tools/slug/
const MAX_PATH = 200;

const json = (body, status = 200) =>
  new Response(JSON.stringify(body), {
    status,
    headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
  });

const b64url = (s) => {
  const bin = atob(s.replace(/-/g, '+').replace(/_/g, '/').padEnd(Math.ceil(s.length / 4) * 4, '='));
  return Uint8Array.from(bin, (c) => c.charCodeAt(0));
};
const decodePart = (s) => JSON.parse(new TextDecoder().decode(b64url(s)));

let certCache = { team: null, keys: null, at: 0 };
async function accessKeys(team) {
  const now = Date.now();
  if (certCache.team === team && certCache.keys && now - certCache.at < 3600_000) return certCache.keys;
  const res = await fetch(`https://${team}/cdn-cgi/access/certs`);
  if (!res.ok) throw new Error(`certs: ${res.status}`);
  const { keys } = await res.json();
  certCache = { team, keys, at: now };
  return keys;
}

// Verify an Access JWT: RS256, signed by one of the team's keys, for this application (aud),
// from this team (iss), and in date. Returns the email, or null.
export async function verifyAccess(token, env, now = Date.now() / 1000) {
  if (!token || !env.ACCESS_TEAM || !env.ACCESS_AUD) return null;
  const parts = token.split('.');
  if (parts.length !== 3) return null;
  let header, claims;
  try { header = decodePart(parts[0]); claims = decodePart(parts[1]); } catch { return null; }
  if (header.alg !== 'RS256') return null;
  const jwk = (await accessKeys(env.ACCESS_TEAM)).find((k) => k.kid === header.kid);
  if (!jwk) { certCache.keys = null; return null; }   // keys rotate: refetch next time
  const key = await crypto.subtle.importKey('jwk', jwk, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['verify']);
  const ok = await crypto.subtle.verify('RSASSA-PKCS1-v1_5', key, b64url(parts[2]),
    new TextEncoder().encode(`${parts[0]}.${parts[1]}`));
  if (!ok) return null;
  const aud = Array.isArray(claims.aud) ? claims.aud : [claims.aud];
  if (!aud.includes(env.ACCESS_AUD)) return null;
  if (claims.iss !== `https://${env.ACCESS_TEAM}`) return null;
  if (typeof claims.exp !== 'number' || claims.exp < now) return null;
  if (typeof claims.nbf === 'number' && claims.nbf > now + 60) return null;
  return typeof claims.email === 'string' && claims.email ? claims.email.toLowerCase() : null;
}

// Same-origin only for writes: Access's cookie rides along on any request to this host,
// so a write must come from this site's own pages.
const sameOrigin = (request, url) => {
  const origin = request.headers.get('origin');
  return origin === null ? request.headers.get('sec-fetch-site') === 'same-origin' : origin === url.origin;
};

async function api(request, env, url) {
  const email = await verifyAccess(request.headers.get('cf-access-jwt-assertion'), env);
  if (!email) return json({ error: 'not signed in' }, 401);

  if (url.pathname === '/api/login') {
    const next = url.searchParams.get('next') || '/';
    const safe = next.startsWith('/') && !next.startsWith('//') && !next.includes('\\') ? next : '/';
    return new Response(null, { status: 302, headers: { location: new URL(safe, url.origin).href, 'cache-control': 'no-store' } });
  }

  if (url.pathname.startsWith('/api/audio/')) return audio(request, env, url);
  if (url.pathname !== '/api/progress') return json({ error: 'not found' }, 404);

  if (request.method === 'GET') {
    const { results } = await env.DB.prepare('SELECT path, read_at FROM progress WHERE email = ?1 ORDER BY path').bind(email).all();
    const res = json({ email, read: Object.fromEntries(results.map((r) => [r.path, r.read_at])) });
    if (url.searchParams.get('download') === '1') res.headers.set('content-disposition', 'attachment; filename="flux-and-filament-reading-log.json"');
    return res;
  }

  if (request.method !== 'PUT' && request.method !== 'DELETE') return json({ error: 'method not allowed' }, 405);
  if (!sameOrigin(request, url)) return json({ error: 'cross-origin write refused' }, 403);
  if (request.method === 'DELETE' && url.searchParams.get('all') === '1') {
    await env.DB.prepare('DELETE FROM progress WHERE email = ?1').bind(email).run();
    return json({ erased: true });
  }
  const path = url.searchParams.get('path') || '';
  if (path.length > MAX_PATH || !PATH_RE.test(path)) return json({ error: 'bad path' }, 400);
  // only pages that exist: the built site has an index.html for every real page
  const page = await env.ASSETS.fetch(new Request(new URL(path, url.origin)));
  if (!page.ok) return json({ error: 'no such page' }, 404);

  if (request.method === 'PUT') {
    const at = new Date().toISOString();
    await env.DB.prepare('INSERT INTO progress (email, path, read_at) VALUES (?1, ?2, ?3) ON CONFLICT (email, path) DO NOTHING')
      .bind(email, path, at).run();
    return json({ path, read: true });
  }
  await env.DB.prepare('DELETE FROM progress WHERE email = ?1 AND path = ?2').bind(email, path).run();
  return json({ path, read: false });
}

// An article's narration from R2. Range requests get 206 and the slice; R2 parses the header.
const AUDIO_RE = /^\/api\/audio\/([a-z0-9_-]+\/(?:[a-z0-9_-]+\/)*[a-z0-9_-]+\.mp3)$/;
async function audio(request, env, url) {
  if (request.method !== 'GET' && request.method !== 'HEAD') return json({ error: 'method not allowed' }, 405);
  const m = AUDIO_RE.exec(url.pathname);
  if (!m || !env.AUDIO) return json({ error: 'not found' }, 404);
  const ranged = request.headers.has('range');
  let obj;
  try { obj = await env.AUDIO.get(m[1], ranged ? { range: request.headers } : {}); }
  catch { return new Response(null, { status: 416, headers: { 'cache-control': 'no-store' } }); }   // unsatisfiable range
  if (!obj) return json({ error: 'not found' }, 404);
  const headers = new Headers({
    'content-type': 'audio/mpeg',
    'accept-ranges': 'bytes',
    'cache-control': 'private, max-age=3600',   // this reader's browser only: never a shared cache
    etag: obj.httpEtag,
  });
  let status = 200, length = obj.size;
  if (ranged && obj.range) {
    const offset = obj.range.offset ?? (obj.range.suffix !== undefined ? obj.size - obj.range.suffix : 0);
    length = obj.range.length ?? (obj.range.suffix ?? obj.size - offset);
    headers.set('content-range', `bytes ${offset}-${offset + length - 1}/${obj.size}`);
    status = 206;
  }
  headers.set('content-length', String(length));
  return new Response(request.method === 'HEAD' ? null : obj.body, { status, headers });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname.startsWith('/api/')) {
      try { return await api(request, env, url); }
      catch (e) { return json({ error: 'server error' }, 500); }
    }
    return env.ASSETS.fetch(request);
  },
};
