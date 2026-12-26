(() => {
  const hd = document.querySelector('.hd');
  const onScroll = () => hd && hd.classList.toggle('scrolled', scrollY > 8);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // mega menu: hover on desktop, click/keyboard everywhere
  document.querySelectorAll('.gnb li.has').forEach(li => {
    const btn = li.querySelector('button, a');
    let t;
    const open = v => { li.classList.toggle('open', v); btn.setAttribute('aria-expanded', v); };
    li.addEventListener('mouseenter', () => { clearTimeout(t); open(true); });
    li.addEventListener('mouseleave', () => { t = setTimeout(() => open(false), 120); });
    if (btn.tagName === 'BUTTON') btn.addEventListener('click', () => open(!li.classList.contains('open')));
    li.addEventListener('keydown', e => { if (e.key === 'Escape') { open(false); btn.focus(); } });
    li.addEventListener('focusout', e => { if (!li.contains(e.relatedTarget)) open(false); });
  });

  // mobile drawer
  const burger = document.querySelector('.burger'), drawer = document.querySelector('.drawer');
  if (burger && drawer) burger.addEventListener('click', () => {
    const v = !drawer.classList.contains('open');
    drawer.classList.toggle('open', v); burger.setAttribute('aria-expanded', v);
    document.body.style.overflow = v ? 'hidden' : '';
  });

  // reveal on scroll
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -10% 0px' });
  document.querySelectorAll('.rv').forEach(el => io.observe(el));

  // journey: line fills with scroll, points light up
  const j = document.querySelector('.journey');
  if (j) {
    const fill = j.querySelector('.fill'), items = [...j.querySelectorAll('li')];
    const tick = () => {
      const r = j.getBoundingClientRect(), vh = innerHeight;
      const p = Math.min(1, Math.max(0, (vh * 0.75 - r.top) / (vh * 0.6)));
      fill.style.width = (p * 100) + '%';
      items.forEach((li, i) => li.classList.toggle('lit', p >= i / (items.length - 1) - 0.001));
    };
    addEventListener('scroll', tick, { passive: true }); tick();
  }

  // demo form -> POST DEMO_ENDPOINT, then completion modal
  const DEMO_ENDPOINT = '/api/demo';   // 같은 도메인의 Vercel 함수(api/demo.mjs)가 어시미 #39로 전달
  const f = document.querySelector('form[data-demo]');
  if (f) {
    const modal = (html) => {
      const m = document.createElement('div'); m.className = 'dm-modal';
      m.setAttribute('role', 'dialog'); m.setAttribute('aria-modal', 'true');
      m.innerHTML = '<div class="dm-card">' + html + '<button type="button" class="btn btn-navy dm-ok">확인</button></div>';
      document.body.appendChild(m); document.body.style.overflow = 'hidden';
      const close = () => { m.remove(); document.body.style.overflow = ''; };
      m.querySelector('.dm-ok').addEventListener('click', () => { close(); if (m.dataset.done) location.href = 'index.html'; });
      m.querySelector('.dm-ok').focus();
      return m;
    };
    const guard = formGuard(f.querySelector('[data-guard]'));   // /guard.js: 「로봇이 아닙니다」
    f.addEventListener('submit', async e => {
      e.preventDefault();
      const btn = f.querySelector('.dm-sub'); if (btn.disabled) return;
      if (!phoneOk([...f.querySelectorAll('.ph3 input')].map(i => i.value).join(''))) {
        modal('<h2 class="h3">휴대폰 번호를 확인해 주세요</h2><p>연락드릴 수 있는 번호로<br>다시 적어 주세요.</p>'); return;
      }
      const F = {};
      f.querySelectorAll('.dfd').forEach(d => {
        const k = d.querySelector('span').childNodes[0].textContent.trim();
        const ins = [...d.querySelectorAll('input,select,textarea')];
        F[k] = (ins.length > 1 ? ins.map(i => i.value.trim()).join('-') : ins[0].value.trim());
      });
      const g = (pre) => { const k = Object.keys(F).find(x => x.startsWith(pre)); return k ? F[k] : ''; };
      const memo = [['연락 가능 시간', g('연락')], ['지금 쓰는 프로그램', g('지금 쓰는')], ['알게 된 경로', g('firstCRM')], ['궁금한 점', g('궁금')]]
        .filter(x => x[1]).map(x => x[0] + ': ' + x[1]).join('\n');
      const data = { at: new Date().toISOString(), via: 'landing', svc: '시연 신청', hname: g('병원명'), cname: g('성함'),
        cphone: g('휴대폰'), cmail: g('이메일'), crole: g('직무'), memo, terms: '개인정보 수집·이용 동의 (처리방침 2026-12-07)',
        website: (f.querySelector('[name=website]') || {}).value || '' };
      btn.disabled = true; const label = btn.innerHTML; btn.textContent = '보내는 중…';
      try {
        Object.assign(data, await guard.take());
        const r = await fetch(DEMO_ENDPOINT, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(data) });
        if (!r.ok) throw new Error(r.status);
        const m = modal('<div class="dm-ic" aria-hidden="true"><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div><h2 class="h3">시연 신청이 완료되었습니다</h2><p>영업일 기준 3일 이내에<br>남겨 주신 연락처로 연락드리겠습니다.</p>');
        m.dataset.done = '1'; f.reset();
        if (window.trackLead) trackLead('시연 신청');   // 방문 분석(track.js): 신청 종류만 보낸다
      } catch (err) {
        modal('<h2 class="h3">접수에 실패했어요</h2><p>잠시 후 다시 시도하시거나<br>대표전화 02-511-7223 · 카카오톡으로 문의해 주세요.</p>');
      } finally { btn.disabled = false; btn.innerHTML = label; }
    });
  }
})();

/* ---------- cosmos : particles flowing on an infinity orbit, gathering at one point ---------- */
(() => {
  const cv = document.querySelector('.cosmos'); if (!cv) return;
  const ctx = cv.getContext('2d');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let W, H, D, cx, cy, A, stars = [], parts = [], t0 = performance.now(), mx = 0, my = 0, run = true;
  const TILT = -0.2, BLUE = [46, 143, 255], SOFT = [199, 224, 253];

  // lemniscate point + tangent-normal for param u
  const lem = (u) => {
    const s = Math.sin(u), c = Math.cos(u), d = 1 + s * s;
    let x = A * c / d, y = A * s * c / d * 1.05;
    const X = x * Math.cos(TILT) - y * Math.sin(TILT), Y = x * Math.sin(TILT) + y * Math.cos(TILT);
    return [cx + X, cy + Y];
  };
  const gauss = () => { let u = 0, v = 0; while (!u) u = Math.random(); while (!v) v = Math.random(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); };

  function size() {
    D = Math.min(devicePixelRatio || 1, 2);
    W = cv.clientWidth; H = cv.clientHeight;
    cv.width = W * D; cv.height = H * D; ctx.setTransform(D, 0, 0, D, 0, 0);
    cx = W / 2; cy = H * 0.47;
    A = Math.min(W * 0.33, 470); if (W < 640) A = W * 0.48;
    stars = Array.from({ length: Math.round(W * H / 11000) }, () => ({ x: Math.random() * W, y: Math.random() * H, r: Math.random() * 1.2 + .2, p: Math.random() * 6.28, s: Math.random() * .8 + .2, z: Math.random() }));
    const n = W < 640 ? 140 : 280;
    parts = Array.from({ length: n }, () => ({
      u: Math.random() * Math.PI * 2, sp: (0.0028 + Math.random() * 0.0024) * (Math.random() < .5 ? 1 : 1),
      off: gauss(), r: Math.random() < .08 ? Math.random() * 1.6 + 1.4 : Math.random() * 1.1 + .35,
      c: Math.random() < .55 ? SOFT : Math.random() < .7 ? BLUE : [255, 255, 255], a: Math.random() * .6 + .4
    }));
  }

  function frame(now) {
    const T = (now - t0) / 1000, intro = Math.min(1, T / 2.4), ease = 1 - Math.pow(1 - intro, 3);
    ctx.clearRect(0, 0, W, H);

    // stars (parallax with pointer)
    for (const s of stars) {
      const tw = .45 + .55 * Math.sin(T * s.s * 1.6 + s.p);
      ctx.globalAlpha = tw * (.15 + s.z * .35);
      ctx.fillStyle = '#fff';
      ctx.beginPath(); ctx.arc(s.x + mx * s.z * 14, s.y + my * s.z * 10, s.r, 0, 6.283); ctx.fill();
    }
    ctx.globalAlpha = 1;

    // faint orbits around the core
    ctx.save(); ctx.translate(cx, cy);
    for (let i = 0; i < 0; i++) {
      ctx.save(); ctx.rotate(TILT + T * (0.02 + i * 0.008) * (i % 2 ? -1 : 1));
      ctx.strokeStyle = `rgba(160,190,240,${0.07 - i * 0.012})`; ctx.lineWidth = 1;
      ctx.beginPath(); ctx.ellipse(0, 0, A * (1.25 + i * 0.32), A * (0.42 + i * 0.14), 0, 0, 6.283); ctx.stroke(); ctx.restore();
    }
    ctx.restore();

    // infinity guide line, drawn in
    ctx.strokeStyle = 'rgba(170,200,255,.15)'; ctx.lineWidth = 1.2; ctx.beginPath();
    const steps = 360, lim = Math.floor(steps * ease);
    for (let i = 0; i <= lim; i++) { const [x, y] = lem(i / steps * 6.2832); i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }
    ctx.stroke();

    // particles
    ctx.globalCompositeOperation = 'lighter';
    for (const p of parts) {
      if (!reduce) p.u += p.sp;
      const [x, y] = lem(p.u), [x2, y2] = lem(p.u + 0.01);
      const dx = x2 - x, dy = y2 - y, L = Math.hypot(dx, dy) || 1;
      const dist = Math.hypot(x - cx, y - cy) / A;            // 0 at the crossing → particles pinch into the point
      const spread = (2 + 16 * Math.min(1, dist)) * p.off;
      const px = x - dy / L * spread, py = y + dx / L * spread;
      const al = .62 * p.a * ease * (0.35 + 0.65 * Math.min(1, dist * 1.4 + .2));
      // short streak along the direction of travel
      ctx.strokeStyle = `rgba(${p.c[0]},${p.c[1]},${p.c[2]},${al * .55})`; ctx.lineWidth = p.r;
      ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px - dx / L * p.r * 5, py - dy / L * p.r * 5); ctx.stroke();
      ctx.fillStyle = `rgba(${p.c[0]},${p.c[1]},${p.c[2]},${al})`;
      ctx.beginPath(); ctx.arc(px, py, p.r, 0, 6.283); ctx.fill();
    }

    // the point : glowing core with pulse rings
    const pulse = (T * 0.55) % 1;
    const g = ctx.createRadialGradient(cx, cy, 0, cx, cy, A * 0.55);
    g.addColorStop(0, `rgba(46,143,255,${0.22 * ease})`); g.addColorStop(.25, `rgba(46,143,255,${0.07 * ease})`); g.addColorStop(1, 'rgba(46,143,255,0)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(cx, cy, A * 0.55, 0, 6.283); ctx.fill();
    ctx.globalCompositeOperation = 'source-over';
    if (T > 2) for (const k of [pulse, (pulse + .5) % 1]) {
      ctx.strokeStyle = `rgba(46,143,255,${(1 - k) * .18})`; ctx.lineWidth = 1.4;
      ctx.beginPath(); ctx.arc(cx, cy, 10 + k * A * 0.35, 0, 6.283); ctx.stroke();
    }
    const core = 0 * Math.min(1, Math.max(0, (T - 1.6) / .5));
    ctx.fillStyle = '#2E8FFF'; ctx.shadowColor = '#2E8FFF'; ctx.shadowBlur = 30;
    ctx.beginPath(); ctx.arc(cx, cy, core, 0, 6.283); ctx.fill();
    ctx.shadowBlur = 0; ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(cx, cy, core * .38, 0, 6.283); ctx.fill();

    if (run && !reduce) requestAnimationFrame(frame);
  }

  size(); addEventListener('resize', () => { size(); if (reduce) frame(performance.now() + 9e3); });
  addEventListener('pointermove', e => { mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5; }, { passive: true });
  new IntersectionObserver(([e]) => { const was = run; run = e.isIntersecting; if (run && !was && !reduce) requestAnimationFrame(frame); }).observe(cv);
  if (reduce) { t0 -= 9e3; frame(performance.now()); } else requestAnimationFrame(frame);
})();

/* ---------- hero loop : a point travels the infinity, lighting each step ---------- */
(() => {
  const loop = document.querySelector('.loop'); if (!loop) return;
  const path = loop.querySelector('.run'), comet = loop.querySelector('.comet');
  const L = path.getTotalLength(), nodes = [...loop.querySelectorAll('.node')];
  // position of each node along the path: nearest sample
  const S = 600, samples = Array.from({ length: S + 1 }, (_, i) => path.getPointAtLength(L * i / S));
  const vb = loop.querySelector('svg').viewBox.baseVal;
  nodes.forEach(n => {
    const x = parseFloat(n.style.left) / 100 * vb.width, y = parseFloat(n.style.top) / 100 * vb.height;
    let bi = 0, bd = 1e9; samples.forEach((p, i) => { const d = (p.x - x) ** 2 + (p.y - y) ** 2; if (d < bd) { bd = d; bi = i; } });
    n._at = L * bi / S;
  });
  const SEG = L * 0.08;
  path.style.strokeDasharray = `${SEG} ${L}`;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  loop.classList.add('drawn'); setTimeout(() => loop.classList.add('ready'), 500);
  if (reduce) return;
  let start = null, run = true;
  const DUR = 14000;
  function f(now) {
    if (start === null) start = now;
    const d = ((now - start) / DUR % 1) * L;
    const p = path.getPointAtLength(d);
    comet.setAttribute('cx', p.x); comet.setAttribute('cy', p.y);
    path.style.strokeDashoffset = -(d - SEG);
    nodes.forEach(n => { const k = (d - n._at + L) % L; n.classList.toggle('on', k < L * 0.06); });
    if (run) requestAnimationFrame(f);
  }
  setTimeout(() => { loop.classList.add('live'); requestAnimationFrame(f); }, 1200);
  new IntersectionObserver(([e]) => { const w = run; run = e.isIntersecting; if (run && !w && loop.classList.contains('live')) requestAnimationFrame(f); }).observe(loop);
})();

// journey v2: sticky title, steps light up one by one while scrolling
(() => {
  const list = document.querySelector('.jv-list'); if (!list) return;
  const steps = [...list.querySelectorAll('.js')], fill = list.querySelector('.rail-fill');
  const cur = document.querySelector('.jv-count .cur');
  const tick = () => {
    const mid = innerHeight * 0.5, r = list.getBoundingClientRect();
    let idx = 0;
    steps.forEach((el, i) => { if (el.getBoundingClientRect().top < mid) idx = i; });
    steps.forEach((el, i) => { el.classList.toggle('on', i === idx); el.classList.toggle('done', i < idx); });
    if (cur) cur.textContent = String(idx + 1).padStart(2, '0');
    const last = steps[steps.length - 1].getBoundingClientRect().top - r.top + 8;
    fill.style.height = Math.max(0, Math.min(last, mid - r.top - 12)) + 'px';
  };
  addEventListener('scroll', tick, { passive: true }); addEventListener('resize', tick); tick();
})();


// Timed consultation examples. Pause outside the viewport and for reduced motion.
(() => {
 const root=document.querySelector('.chat-demo'); if(!root)return;
 const scene=root.querySelector('.chat-scene'), lang=root.querySelector('.chat-language');
 const stories=[
  ['한국어','기본 상담 → 예약','쌍꺼풀 상담을 예약하고 싶어요.','토요일 오전 10시 상담 가능해요.<br>이 시간으로 신청해 드릴까요?','네, 좋아요!','✓ 토요일 10:00 · 예약 신청 접수','ko'],
  ['English','외국어 문의 → 같은 언어로 답변','Do you offer consultations in English?','Yes! We can help you in English.<br>When would you like to visit?','Saturday, please.','✓ Consultation request received','en'],
  ['日本語','외국어 문의 → 같은 언어로 답변','土曜日にカウンセリングはできますか？','はい、土曜日もご相談いただけます。<br>ご希望のお時間を教えてください。','午前10時を希望します。','✓ カウンセリングのご希望を受付','ja']
 ];
 let index=0,timer; const reduced=matchMedia('(prefers-reduced-motion: reduce)');
 function render(){const [language,title,q,a,follow,ok,locale]=stories[index];lang.textContent=language;scene.innerHTML='<span class="tm">'+title+'</span><p class="q" lang="'+locale+'">'+q+'</p><div class="a"><i class="av">A</i><p lang="'+locale+'">'+a+'</p></div><p class="q follow" lang="'+locale+'">'+follow+'</p><span class="ok" lang="'+locale+'">'+ok+'</span>';scene.classList.remove('is-playing');void scene.offsetWidth;scene.classList.add('is-playing');root.querySelectorAll('.chat-progress>span').forEach((dot,i)=>dot.classList.toggle('active',i===index));}
 function stop(){clearInterval(timer);timer=null;}
 function start(){if(timer||reduced.matches||document.hidden)return;render();timer=setInterval(()=>{index=(index+1)%stories.length;render();},6500);}
 let visible=false;new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;visible?start():stop();},{threshold:.25}).observe(root);
 document.addEventListener('visibilitychange',()=>{if(document.hidden)stop();else if(visible)start();});
 reduced.addEventListener('change',()=>{stop();if(visible)start();});
})();

/* Cofoundary 섹션 — cofoundary.com 의 «Extruded Particle Ring» 을 three.js 없이 Canvas2D 로 옮김 (같은 링 수치·기울기·색) */
(function(){
  var cv=document.querySelector('#cofoundary .cf-ring'); if(!cv||!cv.getContext) return;
  var ctx=cv.getContext('2d'), DPR=Math.min(window.devicePixelRatio||1,2), W=0,H=0;
  function size(){var sec=cv.parentElement,g=sec.querySelector('.cf-grid');if(window.innerWidth<=760&&g){cv.style.top=(g.offsetTop+(g.closest('.wrap')||sec).offsetTop+g.offsetHeight/2-cv.offsetHeight/2)+'px';}else{cv.style.top='';}var r=cv.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*DPR;cv.height=H*DPR;}
  size(); window.addEventListener('resize',size);
  function sprite(rgb){var c=document.createElement('canvas');c.width=c.height=32;var g=c.getContext('2d'),gr=g.createRadialGradient(16,16,0,16,16,16);
    gr.addColorStop(0,'rgba('+rgb+',1)');gr.addColorStop(.3,'rgba('+rgb+',.8)');gr.addColorStop(1,'rgba('+rgb+',0)');g.fillStyle=gr;g.beginPath();g.arc(16,16,16,0,7);g.fill();return c;}
  var DPRK=1.15;var SB=sprite('30,112,255'), SS=sprite('142,156,174'), SA=sprite('18,110,255'), SA2=sprite('184,209,242');
  function seg(o){var P=[],hd=o.depth/2;function pt(r,a,z){P.push([Math.cos(a)*r,Math.sin(a)*r,z]);}
    for(var ai=0;ai<=o.angularSteps;ai++){var a=o.startAngle+o.arc*ai/o.angularSteps;
      for(var ri=0;ri<=o.radialSteps;ri++){var r=o.innerRadius+(o.outerRadius-o.innerRadius)*ri/o.radialSteps;pt(r,a,hd);pt(r,a,-hd);}
      for(var zi=0;zi<=o.depthSteps;zi++){var z=-hd+o.depth*zi/o.depthSteps;pt(o.innerRadius,a,z);pt(o.outerRadius,a,z);}}
    [o.startAngle,o.startAngle+o.arc].forEach(function(a){for(var ri=0;ri<=o.radialSteps;ri++){var r=o.innerRadius+(o.outerRadius-o.innerRadius)*ri/o.radialSteps;
      for(var zi=0;zi<=o.depthSteps;zi++)pt(r,a,-hd+o.depth*zi/o.depthSteps);}});return P;}
  var spec={innerRadius:1.12,outerRadius:3.15,depth:.96,radialSteps:13,depthSteps:5}, gap=Math.PI*.035, bArc=Math.PI*.5, bStart=Math.PI*.02;
  var blue=seg(Object.assign({},spec,{startAngle:bStart,arc:bArc,angularSteps:56}));
  var silver=seg(Object.assign({},spec,{startAngle:bStart+bArc+gap,arc:Math.PI*2-bArc-gap*2,angularSteps:164}));
  var seed=1070;function rnd(){seed=(seed*1664525+1013904223)%4294967296;return seed/4294967296;}
  var dust=[];for(var i=0;i<320;i++){var an=rnd()*Math.PI*2,ra=2.8+rnd()*3.6,sp=rnd(),x=Math.cos(an)*ra+.55+(rnd()-.5)*1.2,y=Math.sin(an)*ra*.62+(rnd()-.5)*1.7,z=-1.6+rnd()*2.2;
    if(Math.abs(x)<1.9&&Math.abs(y)<1.35&&sp<.82)continue;rnd();rnd();dust.push([x,y,z,rnd()>.28]);}
  var rx=.64,ry=-.34,rz0=-.08,spin=0,dz=0,dy=0,F=1/Math.tan(42/2*Math.PI/180),CAMZ=9.25;
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches, vis=true;
  if('IntersectionObserver' in window) new IntersectionObserver(function(e){vis=e[0].isIntersecting;},{rootMargin:'200px'}).observe(cv);
  function draw(list,spr,px,alpha,sc,zr,yr2){
    var cz=Math.cos(zr),sz=Math.sin(zr),cx=Math.cos(rx),sx=Math.sin(rx),cy=Math.cos(ry+yr2),sy=Math.sin(ry+yr2),c0=Math.cos(rz0),s0=Math.sin(rz0);
    ctx.globalAlpha=alpha;var half=H/2,k=F*half;
    for(var i=0;i<list.length;i++){var p=list[i],x=p[0],y=p[1],z=p[2];
      var x1=x*cz-y*sz,y1=x*sz+y*cz;              /* 링 자체 z 회전 */
      x1*=sc;y1*=sc;z*=sc;
      var x2=x1*c0-y1*s0,y2=x1*s0+y1*c0;          /* 그룹 z 기울기 */
      var y3=y2*cx-z*sx,z3=y2*sx+z*cx;             /* x 기울기 */
      var x4=x2*cy+z3*sy,z4=-x2*sy+z3*cy;          /* y 기울기 */
      var d=CAMZ-z4;if(d<.1)continue;
      var X=W/2+x4/d*k,Y=half-y3/d*k,R=px*half/d/2*DPRK;
      ctx.drawImage(p.length>3?(p[3]?SA:SA2):spr,X-R,Y-R,R*2,R*2);}
  }
  function frame(){
    if(vis||reduce){ctx.setTransform(DPR,0,0,DPR,0,0);ctx.clearRect(0,0,W,H);ctx.globalCompositeOperation='lighter';
      draw(dust,SA,.064,.46,1,dz,dy);
      draw(silver,SS,.066,.54,.8,spin,0);
      draw(blue,SB,.078,.95,.8,spin,0);
      ctx.globalAlpha=1;ctx.globalCompositeOperation='source-over';}
    if(reduce) return; spin+=.001;dz-=.00016;dy+=.00024;requestAnimationFrame(frame);}
  frame();
})();
/* 12/10 세미나 — 지난 세미나 「종료」, 앞으로 할 세미나 「D-n」 (보는 날 기준) */
(function(){var t=new Date();t.setHours(0,0,0,0);
document.querySelectorAll('[data-ev]').forEach(function(el){var p=el.dataset.ev.split('-');if(p.length<3)return;
var d=new Date(+p[0],+p[1]-1,+p[2]),n=Math.round((d-t)/864e5);
if(n<0){var e=el.querySelector('.ended,.ended-t');if(e)e.hidden=false;el.classList.add('is-ended')}
else{var b=el.querySelector('.dday');if(b){b.textContent=n===0?'D-DAY':'D-'+n;b.hidden=false}}});})();
