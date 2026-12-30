// 시험: 가짜 어시미를 띄워 놓고 함수가 맞게 보내는지 본다 — node test/demo.selftest.mjs
import http from 'node:http';
import assert from 'node:assert/strict';
import vm from 'node:vm';
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { GET, POST, phoneOk, looksTest } from '../api/demo.mjs';

// 시각을 앞으로 돌려 「3초 기다리기」를 바로 지나가게 한다
let skew = 0; const realNow = Date.now.bind(Date); Date.now = () => realNow() + skew;
async function solve() {
  const c = await GET().json(); if (c.off) return {};
  for (let n = 0; ; n++) if (createHash('sha256').update(`${c.t}.${n}`).digest().readUInt32BE(0) >>> (32 - c.bits) === 0) { return { gt: c.t, gn: n }; }
}

let got = null, mode = 201;
const fake = http.createServer((q, s) => {
  let b = ''; q.on('data', (c) => (b += c));
  q.on('end', () => { got = { auth: q.headers.authorization, body: JSON.parse(b), url: q.url }; s.writeHead(mode); s.end('{}'); });
});
await new Promise((r) => fake.listen(0, '127.0.0.1', r));
const KEY = 'pb_1_' + 'a'.repeat(32);
process.env.ASSIMI_POSTBACK_URL = `http://127.0.0.1:${fake.address().port}/v1/bots/39/postback`;
process.env.ASSIMI_POSTBACK_TOKEN = KEY;
delete process.env.ALLOWED_ORIGINS;
process.env.APPS_SCRIPT_URL = 'off';   // 시험 중 진짜 구글 시트·카톡으로 보내지 않게 (2026-12-17)

const SITE = 'https://enablesoft.co.kr';
const form = { hname: '퍼스트_강남', cname: '홍길동', cphone: '010-4821-7390', cmail: 'a@b.kr', crole: '대표원장', memo: '연락 가능 시간: 오전', terms: '동의', website: '' };
const post = async (b, headers = { origin: SITE }) => { if (b && typeof b === 'object' && !b.raw) { b = { ...(await solve()), ...b }; skew += 3100; } return POST(new Request(`${SITE}/api/demo`, {
  method: 'POST', headers: { 'content-type': 'application/json', ...headers }, body: typeof b === 'string' ? b : JSON.stringify(b) })); };

let r = await post(form); assert.equal(r.status, 200);
assert.equal(got.auth, `Bearer ${KEY}`); assert.equal(got.url, '/v1/bots/39/postback');
assert.equal(got.body.title, '퍼스트_강남 · 시연 신청'); assert.match(got.body.source, /^landing:demo:/);
assert.equal(got.body.data['신청 경로'], 'landing'); assert.equal(got.body.data['연락처'], '010-4821-7390');
assert.deepEqual(Object.keys(got.body).sort(), ['data', 'source', 'title']);
got = null; r = await post(form, { referer: `${SITE}/demo.html` }); assert.equal(r.status, 200, 'Origin 이 없으면 Referer 로 본다'); assert.ok(got);
got = null; r = await post({ ...form, website: 'x' }); assert.equal(r.status, 200); assert.equal(got, null, '스팸은 안 보낸다');
r = await post({ ...form, terms: '' }); assert.equal(r.status, 400);
r = await post({ ...form, cphone: '123' }); assert.equal(r.status, 400);
r = await post({ hname: 'a' }); assert.equal(r.status, 400);
r = await post('{'); assert.equal(r.status, 400);
r = await post('"' + 'a'.repeat(17 * 1024) + '"'); assert.equal(r.status, 413);
r = await post(form, { origin: 'https://evil.example' }); assert.equal(r.status, 403);
r = await post(form, {}); assert.equal(r.status, 403, 'Origin · Referer 둘 다 없으면 거절');
process.env.ALLOWED_ORIGINS = 'https://ok.example';
r = await post(form, { origin: 'https://ok.example' }); assert.equal(r.status, 200, 'ALLOWED_ORIGINS 에 있으면 받는다');
mode = 401; r = await post(form); assert.equal(r.status, 502, '열쇠가 거절되면 실패로 돌려준다');
mode = 201; got = null;
process.env.ASSIMI_POSTBACK_TOKEN = ''; r = await post(form); assert.equal(r.status, 503, '열쇠가 없으면 안 보낸다'); assert.equal(got, null);
process.env.ASSIMI_POSTBACK_TOKEN = KEY; process.env.ASSIMI_POSTBACK_URL = 'http://evil.com/x';
r = await post(form); assert.equal(r.status, 503, 'https 가 아닌 주소로는 안 보낸다');
// 구글 시트(솔라피 알림) 쪽: 가짜 앱스 스크립트를 띄워 옛 칸 이름 + 새 칸으로 가는지, 어시미가 꺼져도 성공인지 본다
let sheetGot = null, sheetMode = 302;
const fakeSheet = http.createServer((q, s) => { let b = ''; q.on('data', (c) => (b += c)); q.on('end', () => { sheetGot = new URLSearchParams(b); s.writeHead(sheetMode, { location: 'https://x/' }); s.end(); }); });
await new Promise((ok) => fakeSheet.listen(0, '127.0.0.1', ok));
process.env.APPS_SCRIPT_URL = `http://127.0.0.1:${fakeSheet.address().port}/exec`;
process.env.ASSIMI_POSTBACK_TOKEN = '';
r = await post(form); assert.equal(r.status, 200, '어시미가 꺼져도 시트가 받으면 성공');
assert.equal(sheetGot.get('hos'), '퍼스트_강남'); assert.equal(sheetGot.get('nm'), '홍길동'); assert.equal(sheetGot.get('ph'), '01048217390');
assert.equal(sheetGot.get('ok'), '1'); assert.equal(sheetGot.get('want'), '시연 신청'); assert.equal(sheetGot.get('email'), 'a@b.kr');
assert.equal(sheetGot.get('role'), '대표원장'); assert.equal(sheetGot.get('memo'), '연락 가능 시간: 오전');
assert.equal(sheetGot.get('src'), 'enablesoft.co.kr');
r = await post({ ...form, via: 'studio', grade: '스탠다드', svc: '앤서미(상담봇), 문자 자동화', photo: '모두 써도 돼요', crmId: 'first_admin' }); assert.equal(r.status, 200);
assert.equal(sheetGot.get('want'), '1stSTUDIO 상담 신청 · 스탠다드 · 앤서미+문자'); assert.equal(sheetGot.get('src'), 'enablesoft.co.kr/studio');
assert.equal(sheetGot.get('memo'), '관심 등급: 스탠다드\n관심 서비스: 앤서미(상담봇), 문자 자동화\n사진 사용: 모두 써도 돼요\n1stCRM 아이디: first_admin\n연락 가능 시간: 오전');
sheetMode = 500; r = await post(form); assert.equal(r.status, 502, '둘 다 실패면 실패');
process.env.APPS_SCRIPT_URL = 'off';
// 2026-12-26 자동 신청 막기
process.env.ASSIMI_POSTBACK_TOKEN = KEY; process.env.ASSIMI_POSTBACK_URL = `http://127.0.0.1:${fake.address().port}/v1/bots/39/postback`;
const err = async (r) => (await r.json()).error;
const good = ['010-4821-7390', '01020001000', '+82 10-4821-7390', '02-511-7223', '02-2345-6789', '031-712-3456', '070-4821-7390', '011-234-5679'];
const fakeNo = ['010-0000-0000', '010-1111-1111', '010-1234-5678', '010-0123-4567', '010-482-739', '123456789', '999-4821-7390', '02-000-0000', '+1 415 555 2671', ''];
const ctx = vm.createContext({ window: {} }); vm.runInContext(readFileSync(new URL('../legacy/guard.js', import.meta.url), 'utf8'), ctx);
for (const [list, want] of [[good, true], [fakeNo, false]]) for (const p of list) { assert.equal(phoneOk(p), want, p); assert.equal(ctx.window.phoneOk(p), want, '화면 쪽 ' + p); }
got = null; r = await post({ ...form, cphone: '010-0000-0000' }); assert.equal(r.status, 400); assert.equal(await err(r), 'phone'); assert.equal(got, null);
r = await post({ ...form, via: 'studio', cphone: '010-0000-0000' }); assert.equal(r.status, 400, '스튜디오 신청도 막는다');
r = await post({ ...form, raw: 1 }); assert.equal(await err(r), 'guard', '확인 답이 없으면 막는다'); assert.equal(got, null);
let a = await solve(); r = await post({ ...form, raw: 1, ...a }); assert.equal(await err(r), 'guard', '3초 안에 보내면 막는다');
skew += 3100; r = await post({ ...form, raw: 1, ...a }); assert.equal(r.status, 200, '3초 뒤에는 받는다'); assert.ok(got);
got = null; r = await post({ ...form, raw: 1, ...a }); assert.equal(await err(r), 'guard', '같은 답을 두 번 못 쓴다'); assert.equal(got, null);
a = await solve(); skew += 3100; r = await post({ ...form, raw: 1, ...a, gt: a.gt.slice(0, -1) + (a.gt.endsWith('A') ? 'E' : 'A') }); assert.equal(await err(r), 'guard', '서명을 고치면 막는다');
skew += 3 * 3600e3; r = await post({ ...form, raw: 1, ...a }); assert.equal(await err(r), 'guard', '두 시간이 지나면 막는다');
// 2026-12-31 가짜 신청 줄이기
const at = async (host) => { const a = await solve(); skew += 3100; return POST(new Request(`https://${host}/api/demo`, { method: 'POST', headers: { origin: `https://${host}` }, body: JSON.stringify({ ...form, ...a }) })); };
got = null; r = await at('enablesoft-renewal.vercel.app'); assert.equal(r.status, 403); assert.equal(await err(r), 'host', '개발용 주소는 막는다'); assert.equal(got, null);
r = await at('www.enablesoft.co.kr'); assert.equal(r.status, 200, 'www 도 받는다');
process.env.APPS_SCRIPT_URL = `http://127.0.0.1:${fakeSheet.address().port}/exec`; sheetMode = 302;
r = await post(form); assert.equal(sheetGot.get('k'), null, '암호를 안 넣었으면 안 보낸다');
process.env.APPS_SCRIPT_KEY = 'k'.repeat(40); got = null; r = await post(form); assert.equal(r.status, 200); assert.equal(sheetGot.get('k'), 'k'.repeat(40)); assert.ok(got, '진짜 신청은 어시미에도 간다');
got = null; sheetGot = null; r = await post({ ...form, hname: 'QA검증', cname: 'qa-test-1257800' }); assert.equal(r.status, 200); assert.ok(sheetGot, '시험 신청도 시트에는 남는다'); assert.equal(got, null, '시험 신청은 어시미로 안 간다');
sheetMode = 500; got = null; r = await post({ ...form, hname: 'qa-test' }); assert.equal(r.status, 200); assert.ok(got, '시트가 못 받으면 어시미로라도 남긴다');
process.env.APPS_SCRIPT_URL = 'off';
for (const b of [{ hname: 'qa-test-20261230-41375' }, { hname: 'QA검증' }, { hname: '테스트' }, { cname: 'qa' }, { cmail: 'a@example.com' }, { cmail: 'a@example.jp' }, { cmail: 'qa@example.invalid' }]) assert.equal(looksTest({ ...form, ...b }), true, JSON.stringify(b));
for (const b of [{}, { hname: 'Aqua의원' }, { hname: '라테스트의원' }, { hname: 'Contest Clinic' }, { hname: '더베스트성형외과' }, { memo: '테스트로 써 보고 싶습니다' }, { cmail: 'test@naver.com' }]) assert.equal(looksTest({ ...form, ...b }), false, JSON.stringify(b));
console.log('모두 통과'); fake.close(); fakeSheet.close();
