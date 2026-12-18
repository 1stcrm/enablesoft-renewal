// 시험: 가짜 어시미를 띄워 놓고 함수가 맞게 보내는지 본다 — node test/demo.selftest.mjs
import http from 'node:http';
import assert from 'node:assert/strict';
import { POST } from '../api/demo.mjs';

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

const SITE = 'https://demo.vercel.app';
const form = { hname: '퍼스트_강남', cname: '홍길동', cphone: '010-1234-5678', cmail: 'a@b.kr', crole: '대표원장', memo: '연락 가능 시간: 오전', terms: '동의', website: '' };
const post = (b, headers = { origin: SITE }) => POST(new Request(`${SITE}/api/demo`, {
  method: 'POST', headers: { 'content-type': 'application/json', ...headers }, body: typeof b === 'string' ? b : JSON.stringify(b) }));

let r = await post(form); assert.equal(r.status, 200);
assert.equal(got.auth, `Bearer ${KEY}`); assert.equal(got.url, '/v1/bots/39/postback');
assert.equal(got.body.title, '퍼스트_강남 · 시연 신청'); assert.match(got.body.source, /^landing:demo:/);
assert.equal(got.body.data['신청 경로'], 'landing'); assert.equal(got.body.data['연락처'], '010-1234-5678');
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
assert.equal(sheetGot.get('hos'), '퍼스트_강남'); assert.equal(sheetGot.get('nm'), '홍길동'); assert.equal(sheetGot.get('ph'), '01012345678');
assert.equal(sheetGot.get('ok'), '1'); assert.equal(sheetGot.get('want'), '시연 신청'); assert.equal(sheetGot.get('email'), 'a@b.kr');
assert.equal(sheetGot.get('role'), '대표원장'); assert.equal(sheetGot.get('memo'), '연락 가능 시간: 오전');
assert.equal(sheetGot.get('src'), 'enablesoft.co.kr');
r = await post({ ...form, via: 'studio', grade: '스탠다드', svc: '앤서미(상담봇), 문자 자동화', photo: '모두 써도 돼요', crmId: 'first_admin' }); assert.equal(r.status, 200);
assert.equal(sheetGot.get('want'), '1stSTUDIO 상담 신청 · 스탠다드 · 앤서미+문자'); assert.equal(sheetGot.get('src'), 'enablesoft.co.kr/studio');
assert.equal(sheetGot.get('memo'), '관심 등급: 스탠다드\n관심 서비스: 앤서미(상담봇), 문자 자동화\n사진 사용: 모두 써도 돼요\n1stCRM 아이디: first_admin\n연락 가능 시간: 오전');
sheetMode = 500; r = await post(form); assert.equal(r.status, 502, '둘 다 실패면 실패');
process.env.APPS_SCRIPT_URL = 'off';
console.log('모두 통과'); fake.close(); fakeSheet.close();
