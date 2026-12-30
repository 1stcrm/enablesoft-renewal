// 시연 신청 접수 — Vercel 서버리스 함수. POST /api/demo
//   폼 입력 → 어시미 “외부 알림” 봇(#39) postback 으로 일감 하나(source landing:demo:<값>)
//   env: ASSIMI_POSTBACK_TOKEN(필수 · Vercel 환경 변수) · ASSIMI_POSTBACK_URL(선택 · 기본은 아래 주소) · ALLOWED_ORIGINS(선택 · 쉼표)
//   + 2026-12-17: 같은 신청을 구글 앱스 스크립트(구글 시트 기록 + 솔라피 카톡·이메일로 대표님 알림)에도 보낸다.
//     env: APPS_SCRIPT_URL(선택 · 기본은 아래 주소, 'off' 면 안 보냄). 둘 중 한 곳만 받아도 신청은 성공으로 본다.
// 🔴 fail-closed: 열쇠가 없거나 이상하면 보내지 않고 실패로 돌려준다.
// 🔴 개인정보(성함·연락처·이메일)는 postback data 에만 싣는다. 로그에는 이유 코드만.
import { randomBytes, createHash, createHmac, timingSafeEqual } from 'node:crypto';

const DEFAULT_URL = 'https://assimi.cofoundary.com/v1/bots/39/postback';
const DEFAULT_APPS_SCRIPT_URL = 'https://script.google.com/macros/s/AKfycbyyiWEqaI3Z4DQgRYALYDYLK2f8yr_CThOLk3g89akmOx0jlgwr7F9MDeShS8yCag_O/exec';
const LOOPBACK = new Set(['localhost', '127.0.0.1', '[::1]']);

function postbackConfig(env) {
  const token = (env.ASSIMI_POSTBACK_TOKEN ?? '').trim();
  if (!token) return { ok: false, reason: 'off' };
  if (!/^[\x21-\x7e]{16,512}$/.test(token)) return { ok: false, reason: 'bad_token' };
  let url;
  try { url = new URL((env.ASSIMI_POSTBACK_URL ?? '').trim() || DEFAULT_URL); } catch { return { ok: false, reason: 'bad_url' }; }
  const httpsOk = url.protocol === 'https:' || (url.protocol === 'http:' && LOOPBACK.has(url.hostname));
  if (!httpsOk || url.username || url.password || url.search || url.hash) return { ok: false, reason: 'bad_url' };
  return { ok: true, cfg: { url, token } };
}

const clip = (v, n) => (typeof v === 'string' ? v.replace(/[\u0000-\u0009\u000B-\u001F\u007F]/g, '').trim().slice(0, n) : '');

// 2026-12-18: /studio/seminar/ 신청서(via:'studio')도 여기로 받는다. 더 받는 칸(등급·서비스·사진·1stCRM 아이디)은 메모 앞에 붙인다.
const isStudio = (b) => b?.via === 'studio';
const label = (b) => (isStudio(b) ? '1stSTUDIO 상담 신청' : '시연 신청');
// 카톡 알림에는 메모가 안 나오므로, 고른 등급 · 서비스를 「신청 내용」에 짧게 붙인다(60자까지)
function wantOf(b) {
  if (!isStudio(b)) return label(b);
  const grade = clip(b.grade, 20), svc = clip(b.svc, 200);
  const picks = [['앤서미', '앤서미'], ['문자', '문자'], ['콘텐츠', '콘텐츠']].filter(([k]) => svc.includes(k)).map(([, v]) => v).join('+');
  return [label(b), grade.startsWith('아직') ? '등급 미정' : grade, picks].filter(Boolean).join(' · ').slice(0, 60);
}
function memoOf(b) {
  const extra = isStudio(b) ? [['관심 등급', b.grade], ['관심 서비스', b.svc], ['사진 사용', b.photo], ['1stCRM 아이디', b.crmId]]
    .map(([k, v]) => [k, clip(v, 200)]).filter(([, v]) => v).map(([k, v]) => `${k}: ${v}`) : [];
  return [...extra, clip(b.memo, 2000)].filter(Boolean).join('\n').slice(0, 2000);
}

// ---- 2026-12-26 자동 신청 막기 (대표님 요청). 화면 쪽 짝: legacy/guard.js
// 진짜 모양의 전화번호만 받는다: 국내 번호, 국번이 0으로 시작하지 않음, 모두 같은 숫자·12345678 아님
export function phoneOk(v) {
  let d = String(v || '').replace(/\D/g, '');
  if (d.startsWith('82')) d = '0' + d.slice(2).replace(/^0/, '');
  if (!/^(010\d{8}|01[16789]\d{7,8}|02\d{7,8}|0[3-6]\d\d{7,8}|0[57]0\d{7,8})$/.test(d)) return false;
  const rest = d.startsWith('02') ? d.slice(2) : d.slice(3);
  return !/^0/.test(rest) && !/^(\d)\1+$/.test(rest) && rest !== '12345678';
}
// 「로봇이 아닙니다」: GET 으로 서명된 문제를 내주고, 브라우저가 푼 답을 POST 때 확인한다.
// 서명 열쇠는 이미 있는 ASSIMI_POSTBACK_TOKEN 에서 만들어 쓴다(새 열쇠 불필요). 열쇠가 없으면 확인을 건너뛴다(진짜 신청을 잃지 않게).
const GUARD_BITS = 14, GUARD_WAIT = 3000, GUARD_LIFE = 2 * 60 * 60 * 1000;
const guardKey = (env) => { const t = (env.ASSIMI_POSTBACK_TOKEN ?? '').trim(); return t ? createHash('sha256').update(`form-guard:${t}`).digest() : null; };
const sign = (key, s) => createHmac('sha256', key).update(s).digest('base64url');
const used = new Map();
function guardCheck(key, t, n, now = Date.now()) {
  const m = /^(\d{13})\.([\w-]{12})\.([\w-]{43})$/.exec(typeof t === 'string' ? t : '');
  if (!m || !Number.isSafeInteger(n) || n < 0) return 'guard_missing';
  if (!timingSafeEqual(Buffer.from(sign(key, `${m[1]}.${m[2]}`)), Buffer.from(m[3]))) return 'guard_bad';
  const age = now - Number(m[1]);
  if (age < GUARD_WAIT) return 'guard_fast';
  if (age > GUARD_LIFE) return 'guard_old';
  if (createHash('sha256').update(`${t}.${n}`).digest().readUInt32BE(0) >>> (32 - GUARD_BITS)) return 'guard_bad';
  for (const [k, at] of used) if (now - at > GUARD_LIFE) used.delete(k);
  if (used.has(m[2])) return 'guard_used';
  used.set(m[2], now);
  return '';
}

// ---- 2026-12-31 가짜 신청 줄이기 (대표님 요청)
// ① 우리 홈페이지 주소로 들어온 신청만 받는다. 버셀이 준 개발용 주소(*.vercel.app)로 오면 거절.
const HOSTS = new Set(['enablesoft.co.kr', 'www.enablesoft.co.kr']);
function hostAllowed(request) {
  let host = request.headers.get('x-forwarded-host') || request.headers.get('host') || '';
  if (!host) { try { host = new URL(request.url).host; } catch { return false; } }
  host = host.toLowerCase().replace(/:\d+$/, '');
  return HOSTS.has(host) || (!process.env.VERCEL && LOOPBACK.has(host));   // 내 컴퓨터 시험은 버셀 밖에서만
}
// ② 시험으로 보이는 신청(qa·test·테스트…)은 버리지 않고 구글 시트에만 적는다(어시미·카톡 알림 없음).
//    병원 이름·성함·이메일 주소만 본다. 메모는 진짜 원장님도 "테스트"라고 쓸 수 있어 보지 않는다. 구글 쪽 looksTest_ 와 같은 규칙.
export function looksTest(b) {
  const word = (v) => /(^|[^a-z])(qa|test|testing|probe)([^a-z]|$)/i.test(v) || /^[\s()\[\]]*(테스트|시험\s*신청|검증용)/.test(v);
  return word(clip(b?.hname, 100)) || word(clip(b?.cname, 50)) || /@(example\.[a-z.]+|[^@]+\.(invalid|example|test))$/i.test(clip(b?.cmail, 254));
}

/** 폼 본문 → 일감. 필수가 모자라면 null */
function buildPostback(b, now = new Date()) {
  if (!b || typeof b !== 'object' || Array.isArray(b)) return null;
  const clinic = clip(b.hname, 100), name = clip(b.cname, 50), email = clip(b.cmail, 254);
  const phone = clip(b.cphone, 30).replace(/[^0-9+-]/g, '');
  const digits = phone.replace(/\D/g, '');
  if (!clinic || !name || digits.length < 9 || digits.length > 15 || !clip(b.terms, 200)) return null;
  const data = {
    '병원': clinic, '담당자': name, '직책': clip(b.crole, 50), '연락처': phone,
    '이메일': /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) ? email : '',
    '메모': memoOf(b), '신청 경로': isStudio(b) ? 'studio' : 'landing',
    '신청 시각': now.toLocaleString('sv-SE', { timeZone: 'Asia/Seoul', hour12: false }).slice(0, 16),
    '개인정보 동의': clip(b.terms, 200),
  };
  for (const k of Object.keys(data)) if (!data[k]) delete data[k];
  return {
    source: `landing:demo:${now.getTime()}-${randomBytes(4).toString('hex')}`,
    title: Array.from(`${clinic} · ${label(b)}`).slice(0, 200).join(''),
    data,
  };
}

/** 구글 앱스 스크립트로 보낼 폼 본문(옛 칸 이름 hos·nm·ph·ok·want + 새 칸 email·role·memo·src) */
function buildSheetForm(b) {
  const f = new URLSearchParams({
    want: wantOf(b), hos: clip(b.hname, 60), nm: clip(b.cname, 30),
    ph: clip(b.cphone, 30).replace(/\D/g, ''), ok: '1',
    email: clip(b.cmail, 100), role: clip(b.crole, 50), memo: memoOf(b), src: isStudio(b) ? 'enablesoft.co.kr/studio' : 'enablesoft.co.kr',
  });
  return f;
}

/** 앱스 스크립트로 한 번 보낸다. 구글은 접수 뒤 302로 넘기므로 302도 성공으로 본다(따라가지 않음). */
async function sendSheet(env, form) {
  // ③ 우리만 아는 암호. 같은 값이 앱스 스크립트 속성 FORM_KEY 에도 있어야 알림이 나간다. 코드에는 적지 않는다.
  const k = (env.APPS_SCRIPT_KEY ?? '').trim();
  if (k) form.set('k', k);
  const url = (env.APPS_SCRIPT_URL ?? '').trim() || DEFAULT_APPS_SCRIPT_URL;
  if (url === 'off') return { ok: false, code: 'off' };
  try {
    const res = await fetch(url, {
      method: 'POST', redirect: 'manual', signal: AbortSignal.timeout(10000),
      headers: { 'content-type': 'application/x-www-form-urlencoded' }, body: form.toString(),
    });
    if (res.ok || res.status === 302 || res.status === 303) return { ok: true };
    return { ok: false, code: `http_${res.status}` };
  } catch { return { ok: false, code: 'network' }; }
}

/** 한 번 보낸다. 넘겨주기(3xx)는 따라가지 않는다(열쇠가 다른 곳으로 새지 않게). */
async function sendPostback(cfg, body) {
  try {
    const res = await fetch(cfg.url, {
      method: 'POST', redirect: 'manual', signal: AbortSignal.timeout(8000),
      headers: { authorization: `Bearer ${cfg.token}`, 'content-type': 'application/json', accept: 'application/json' },
      body: JSON.stringify(body),
    });
    if (res.ok) return { ok: true };
    return { ok: false, code: `http_${res.status}`, retry: res.status >= 500 || res.status === 429 };
  } catch { return { ok: false, code: 'network', retry: true }; }
}

async function deliver(cfg, body) {
  let r;
  for (let i = 0; i < 3; i++) {
    r = await sendPostback(cfg, body);
    if (r.ok || !r.retry) return r;
    await new Promise((ok) => setTimeout(ok, 400 * (i + 1)));
  }
  return r;
}

// 허용 출처: 이 함수가 떠 있는 바로 그 도메인(Vercel 주소 · 나중에 붙일 자체 도메인 모두) + ALLOWED_ORIGINS.
// Origin 이 없으면 Referer 로 본다. 둘 다 없으면 거절.
function originAllowed(request, env) {
  const h = request.headers;
  let origin = h.get('origin') ?? '';
  if (!origin || origin === 'null') { try { origin = new URL(h.get('referer') ?? '').origin; } catch { return false; } }
  let host;
  try { host = new URL(origin).host; } catch { return false; }
  const own = [h.get('x-forwarded-host'), h.get('host')].filter(Boolean);
  try { own.push(new URL(request.url).host); } catch { /* 상대 주소면 건너뛴다 */ }
  if (own.includes(host)) return true;
  return (env.ALLOWED_ORIGINS ?? '').split(',').map((s) => s.trim()).filter(Boolean).includes(origin);
}

// 같은 IP 가 10분에 30건 넘게 보내면 막는다(도배 방지 · 함수 인스턴스마다 따로 세는 가벼운 장치)
const hits = new Map();
function take(ip, now = Date.now()) {
  const list = (hits.get(ip) ?? []).filter((t) => now - t < 10 * 60 * 1000);
  if (list.length >= 30) { hits.set(ip, list); return false; }
  list.push(now); hits.set(ip, list);
  if (hits.size > 5000) hits.clear();
  return true;
}

const json = (status, body) => new Response(JSON.stringify(body), { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });

export function GET() {
  const key = guardKey(process.env);
  if (!key) return json(200, { off: true });
  const s = `${Date.now()}.${randomBytes(9).toString('base64url')}`;
  return json(200, { t: `${s}.${sign(key, s)}`, bits: GUARD_BITS, wait: GUARD_WAIT });
}

export async function POST(request) {
  const env = process.env;
  if (!hostAllowed(request)) { console.log('demo blocked: host'); return json(403, { error: 'host' }); }
  if (!originAllowed(request, env)) return json(403, { error: 'origin' });
  const ip = (request.headers.get('x-forwarded-for') ?? 'unknown').split(',')[0].trim();
  if (!take(ip)) return json(429, { error: 'rate_limited' });

  const raw = await request.text();
  if (raw.length > 16 * 1024) return json(413, { error: 'too_large' });
  let body;
  try { body = JSON.parse(raw); } catch { return json(400, { error: 'bad_json' }); }
  if (clip(body?.website, 50)) return json(200, { ok: true });   // 스팸 함정 칸: 받은 척만 한다
  const pb = buildPostback(body);
  if (!pb) return json(400, { error: 'invalid' });
  if (!phoneOk(body.cphone)) { console.log('demo blocked: phone'); return json(400, { error: 'phone' }); }
  const key = guardKey(env);
  const bad = key ? guardCheck(key, body.gt, body.gn) : '';
  if (bad) { console.log(`demo blocked: ${bad}`); return json(400, { error: 'guard' }); }
  const conf = postbackConfig(env);
  if (!conf.ok) console.error(`demo postback off: ${conf.reason}`);
  if (looksTest(body)) {   // 시트가 못 받았을 때만 아래 보통 길로 보낸다(기록을 잃지 않게)
    const t = await sendSheet(env, buildSheetForm(body));
    if (t.ok) { console.log(`demo test-like ${pb.source} sheet only`); return json(200, { ok: true }); }
  }
  // 어시미와 구글 시트(솔라피 알림)로 동시에 보낸다. 한쪽이 실패해도 다른 쪽이 받으면 성공.
  const [r, s] = await Promise.all([
    conf.ok ? deliver(conf.cfg, pb) : Promise.resolve({ ok: false, code: conf.reason }),
    sendSheet(env, buildSheetForm(body)),
  ]);
  if (!r.ok) console.error(`demo postback failed: ${r.code}`);
  if (!s.ok) console.error(`demo sheet failed: ${s.code}`);
  if (!r.ok && !s.ok) return json(!conf.ok && s.code === 'off' ? 503 : 502, { error: !conf.ok && s.code === 'off' ? 'not_configured' : 'upstream' });
  console.log(`demo request ok ${pb.source} assimi=${r.ok} sheet=${s.ok}`);   // 개인정보는 찍지 않는다
  return json(200, { ok: true });
}
