// 신청서 지킴이 (2026-12-26): 「로봇이 아닙니다」 확인 + 가짜 전화번호 거르기. 짝: api/demo.mjs
// 외부 회사 도구를 쓰지 않는다(방문자 정보가 밖으로 나가지 않음). 체크하면 브라우저가 짧은 계산을 풀고, 서버가 그 답을 확인한다.
(() => {
  // 전화번호가 진짜 모양인지. api/demo.mjs 의 phoneOk 와 같은 규칙이어야 한다(시험이 둘을 비교한다)
  window.phoneOk = (v) => {
    let d = String(v || '').replace(/\D/g, '');
    if (d.startsWith('82')) d = '0' + d.slice(2).replace(/^0/, '');
    if (!/^(010\d{8}|01[16789]\d{7,8}|02\d{7,8}|0[3-6]\d\d{7,8}|0[57]0\d{7,8})$/.test(d)) return false;
    const rest = d.startsWith('02') ? d.slice(2) : d.slice(3);
    return !/^0/.test(rest) && !/^(\d)\1+$/.test(rest) && rest !== '12345678';
  };

  const wait = (ms) => new Promise((r) => setTimeout(r, ms));
  const zeroBits = (u8) => { let n = 0; for (const b of u8) { if (b) return n + Math.clz32(b) - 24; n += 8; } return n; };
  async function issue() {
    const r = await fetch('/api/demo', { cache: 'no-store' });
    if (!r.ok) throw new Error('guard ' + r.status);
    const c = await r.json(), at = Date.now();
    if (c.off) return { at, off: true };
    const enc = new TextEncoder();
    for (let n = 0; ; n++) {
      const h = new Uint8Array(await crypto.subtle.digest('SHA-256', enc.encode(c.t + '.' + n)));
      if (zeroBits(h) >= c.bits) return { at, wait: c.wait, t: c.t, n };
    }
  }
  // box: 체크 칸(input). take() 가 서버에 보낼 답을 준다. 한 번 쓴 답은 다시 쓰지 않는다.
  window.formGuard = (box) => {
    let job = null;
    const start = () => { job = { p: issue(), at: Date.now() }; job.p.catch(() => { job = null; }); };
    box.addEventListener('change', (e) => { if (!e.isTrusted) { box.checked = false; return; } if (box.checked && !job) start(); });
    return {
      async take() {
        if (!job || Date.now() - job.at > 90 * 60 * 1000) start();
        const g = await job.p; job = null;
        if (g.off) return {};
        const left = g.at + g.wait - Date.now(); if (left > 0) await wait(left + 200);
        return { gt: g.t, gn: g.n };
      },
    };
  };
})();
