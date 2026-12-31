#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""firstCRM 사이트 시안 — 정적 페이지 생성기.  python3 -I build.py  →  site/"""
import time
VER = str(int(time.time()))
TRACK = '<script src="/track.js" defer></script>'   # 방문 분석(구글 애널리틱스 · 메타 픽셀). 번호는 legacy/track.js
NAVER = '<meta name="naver-site-verification" content="7d231cd9fd785ab5529d4d98385677f67e34e7ab">'   # 네이버 서치어드바이저 소유 확인, 지우지 말 것
import os, shutil, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "site"
TEL = "02-511-7223"

# ---------------------------------------------------------------- icons
I = {
 "phone": '<path d="M4 3h3l2 5-2 1a11 11 0 0 0 5 5l1-2 5 2v3a2 2 0 0 1-2 2A15 15 0 0 1 2 5a2 2 0 0 1 2-2z"/>',
 "cal": '<rect x="3" y="4" width="16" height="15" rx="2"/><path d="M3 9h16M7 2v4M15 2v4"/>',
 "pen": '<path d="M14 3l5 5L8 19H3v-5z"/><path d="M12 5l5 5"/>',
 "won": '<path d="M3 6l3 12 5-10 5 10 3-12M2 11h18M2 14h18"/>',
 "msg": '<path d="M3 5h16v10H8l-5 4z"/>',
 "chart": '<path d="M3 19h16M6 15v-4M11 15V6M16 15v-7"/>',
 "user": '<circle cx="11" cy="7" r="4"/><path d="M3 20c1-4 4-6 8-6s7 2 8 6"/>',
 "arrow": '<path d="M4 11h14M12 5l6 6-6 6"/>',
 "chev": '<path d="M2 4l4 4 4-4"/>',
}
def ico(k, w=22):
    return f'<svg viewBox="0 0 22 22" width="{w}" height="{w}" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[k]}</svg>'
ARR = '<svg class="arr" width="16" height="16" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 11h14M12 5l6 6-6 6"/></svg>'

# ---------------------------------------------------------------- site map
PRODUCTS = [
 ("cti", "전화 · CTI", "phone", "전화가 오면 고객이 먼저 보입니다"),
 ("reservation", "예약 · 접수", "cal", "예약현황 · 접수현황 · 예약검색"),
 ("chart", "차트", "pen", "상담 · 펜 · 사진 · 텍스트 · 관리차트"),
 ("billing", "수납 · 처방", "won", "수납 · 처방전 · DUR"),
 ("message", "문자", "msg", "예약 안내부터 재방문 안내까지"),
 ("stats", "통계", "chart", "통계 · 통화목록"),
]
ROLES = [
 ("director", "대표원장 · 경영", "병원 흐름을 묻지 않고 확인합니다."),
 ("consultant", "상담실장", "전화 받는 순간부터 고객을 알고 상담합니다."),
 ("coordinator", "코디네이터 · 데스크", "예약과 접수가 끊기지 않게 잇습니다."),
 ("nurse", "간호 · 피부관리", "시술 기록을 태블릿에서 바로 남깁니다."),
]

GROUPS = [
 ("front", "원무", "예약 · 접수 · 전화 · 수납", ["reservation","cti","billing"]),
 ("clinic", "진료", "상담 · 펜 · 사진 · 관리 차트", ["chart"]),
 ("marketing", "마케팅", "문자 · AI 고객관리", ["message","stats"]),
]
KAKAO = "https://pf.kakao.com/_pxkjaC"
KAKAO_ICO = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M12 3.6c-5 0-9 3.15-9 7.04 0 2.5 1.66 4.7 4.17 5.95l-.85 3.1c-.08.28.24.5.48.34l3.7-2.45c.49.06.99.1 1.5.1 5 0 9-3.15 9-7.04S17 3.6 12 3.6z"/></svg>'

# 첫 화면 · 앤서미 광고 도착 자리(#ansermi). AI 부분(#ai) 바로 앞에 들어간다. 광고 링크: /#ansermi , /?t=global#ansermi , /?t=inside#ansermi (2026-12-22)
AI_LEAD = r'''<section class="sec dark on-dark lp-hero" id="ansermi"><div class="wrap"><div class="row">
 <div class="rv">
  <span class="soon">앤서미 · 2027년 1월 중순 적용 예정</span>
  <h2 class="h2" id="lp-h1">밤 11시에 들어온 문의,<br>누가 답하고 있나요?</h2>
  <p class="lede" id="lp-lede">상담 고민은 퇴근 뒤에 더 많습니다. 홈페이지 상담봇 앤서미가 먼저 답하고, 그 대화는 아침에 퍼스트CRM 차트에 그대로 남습니다.</p>
  <div class="cta"><a class="btn btn-blue" href="{R}demo.html">시연 신청 <svg class="arr" width="16" height="16" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 11h14M12 5l6 6-6 6"/></svg></a><a class="btn btn-line" href="tel:025117223">02-511-7223</a></div>
  <p class="note">병원 환경을 듣고, 실제 화면으로 보여 드립니다.</p>
 </div>
 <div class="lp-chat rv"><div class="ai-g bot lp-chatbox" aria-label="한국어 상담과 예약, 영어 및 일본어 상담 예시">
<div class="chat-top"><span>앤서미 · 24시간 상담</span><span class="chat-language">한국어</span></div>
<div class="chat-scene"><span class="tm">기본 상담 → 예약</span><p class="q">쌍꺼풀 상담을 예약하고 싶어요.</p><div class="a"><i class="av">A</i><p>토요일 오전 10시 상담 가능해요.<br>이 시간으로 신청해 드릴까요?</p></div><p class="q follow">네, 좋아요!</p><span class="ok">✓ 토요일 10:00 · 예약 신청 접수</span></div>
<div class="chat-progress"><small>상담 예시</small></div></div></div>
</div></div></section>

<section class="sec paper lp-vid lp-b"><div class="wrap"><div class="row">
 <div class="frame rv"><iframe src="https://www.youtube-nocookie.com/embed/HJnUVubNYdg?rel=0&playsinline=1" title="앤서미 소개 영상" loading="lazy" allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen></iframe></div>
 <div class="rv"><div class="kicker">이렇게 이어집니다</div><h2 class="h2">문의가 들어온 순간부터<br>차트에 남기까지<span class="dot">.</span></h2>
  <ol class="lp-flow">
   <li><div><b>문의가 들어옵니다</b><p>진료 중에도, 모두 퇴근한 밤과 주말에도 병원 홈페이지로 문의가 옵니다.</p></div></li>
   <li><div><b>앤서미가 바로 답합니다</b><p>병원 홈페이지와 퍼스트CRM에 연동된 정보로 답하고, 원하는 시간에 상담 신청까지 받습니다.</p></div></li>
   <li><div><b>아침에 차트에 남아 있습니다</b><p>상담 내용과 예약 신청이 퍼스트CRM에 그대로 들어옵니다. 옮겨 적거나 다시 물어볼 일이 없습니다.</p></div></li>
  </ol></div>
</div></div></section>

<script>
/* 광고에 따라 맨 위 문장만 바꿉니다: /?t=global#ansermi / /?t=inside#ansermi (없으면 밤 11시 문의) */
(function(){var V={
 global:["외국인 환자 문의,<br>메신저를 늘리지 마세요<span class=\"dot\">.</span>","영어, 일본어 등 외국어 질문에 앤서미가 같은 언어로 답합니다. 메신저를 여러 개 열어 두지 않아도, 대화는 퍼스트CRM 한 곳에 남습니다."],
 inside:["AI를 붙이는 방식이<br>다릅니다<span class=\"dot\">.</span>","고르실 때 먼저 물어보세요. “우리 병원 환자 정보, 어디로 가나요?” 퍼스트CRM은 AI가 CRM 안에서 일하도록 처음부터 함께 만들고 있습니다."]};
 var t=new URLSearchParams(location.search).get("t"),v=V[t];if(!v)return;
 document.getElementById("lp-h1").innerHTML=v[0];document.getElementById("lp-lede").textContent=v[1];})();
</script>
'''

# 첫 화면 · 문자 큐레이션 광고 도착 자리(#sms). AI 부분(#ai) 카드 4개 아래, 「AI를 CRM 옆에 붙이지 않고」 위(대표님 지시로 옮김). 틀은 앤서미 자리와 같은 것을 쓴다 (2026-12-22)
SMS_LEAD = r'''<section class="sec dark on-dark lp-hero" id="sms"><div class="wrap"><div class="row">
 <div class="rv">
  <span class="soon">AI 문자 큐레이션 · 2027년 1월 중순 적용 예정</span>
  <h2 class="h2">모든 환자에게<br>똑같은 문자를 보내고 있나요?</h2>
  <p class="lede">휴가 일정이 고민이던 분, 경과 확인을 앞둔 분, 보습법을 물어보신 분. 퍼스트CRM이 차트 기록을 보고 누구에게, 언제, 어떤 문자를 보낼지 제안합니다.</p>
  <div class="cta"><a class="btn btn-blue" href="{R}demo.html">시연 신청 <svg class="arr" width="16" height="16" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 11h14M12 5l6 6-6 6"/></svg></a><a class="btn btn-line" href="tel:025117223">02-511-7223</a></div>
  <p class="note">병원 환경을 듣고, 실제 화면으로 보여 드립니다.</p>
 </div>
 <div class="lp-chat rv"><div class="ai-g lp-sms" role="img" aria-label="환자 세 분의 차트 기록에 맞춰 AI가 서로 다른 문자를 제안하는 예시">
<div class="chat-top"><span>AI 문자 제안 · 오늘 3명</span><span>승인 전</span></div>
<div class="ls-r"><b>지우 님</b><small>차트 · 휴가 일정이 고민</small><p>휴가 일정 잡히셨어요?</p><em>오늘 오후 5시</em></div>
<div class="ls-r"><b>서연 님</b><small>차트 · 이번 주 경과 확인</small><p>이번 주 경과 확인, 어느 날이 편하세요?</p><em>월요일 오전 10시</em></div>
<div class="ls-r"><b>민지 님</b><small>차트 · 보습법 문의</small><p>알려 드린 보습법, 해 보시니 어떠셨어요?</p><em>내일 낮 12시</em></div>
<div class="chat-progress"><span class="ok">✓ 세 분 모두 수신 동의</span><small>가상 예시</small></div></div></div>
</div></div></section>

<section class="sec paper lp-vid lp-b"><div class="wrap"><div class="row">
 <div class="frame rv"><iframe src="https://www.youtube-nocookie.com/embed/7ieCaV_TweQ?rel=0&playsinline=1" title="AI 문자 큐레이션 소개 영상" loading="lazy" allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen></iframe></div>
 <div class="rv"><div class="kicker">이렇게 챙깁니다</div><h2 class="h2">차트 기록에서<br>문자 한 통까지<span class="dot">.</span></h2>
  <ol class="lp-flow">
   <li><div><b>차트 기록을 봅니다</b><p>상담 때 나눈 이야기와 다음 방문 시기를 보고, 지금 연락드릴 분을 찾습니다.</p></div></li>
   <li><div><b>AI가 문자를 제안합니다</b><p>받을 분과 보낼 시각, 그분께 맞는 문구를 초안으로 준비합니다.</p></div></li>
   <li><div><b>확인하고 승인하면 나갑니다</b><p>AI가 마음대로 보내지 않습니다. 실장님이 승인한 문자만, 수신에 동의한 환자에게 나갑니다.</p></div></li>
  </ol></div>
</div></div></section>
'''

# 첫 화면 · 보험 청구 광고 도착 자리(#claim). 링크: /#claim (2026-12-25)
CLAIM_LEAD = r'''<section class="sec dark on-dark lp-hero" id="claim"><div class="wrap"><div class="row">
 <div class="rv">
  <span class="soon">보험 청구 · 비트플러스 연동</span>
  <h2 class="h2">보험 청구가 무료라면,<br>사전점검도 무료인가요?</h2>
  <p class="lede">청구는 보내는 일이고, 사전점검은 보내기 전에 틀린 곳을 찾는 일입니다. 퍼스트CRM은 사전점검까지 되는 비트플러스와 연결됩니다. 가입비 없이 월&nbsp;3만&nbsp;원(VAT&nbsp;별도)입니다.</p>
  <div class="cta"><a class="btn btn-blue" href="{R}demo.html">시연 신청 <svg class="arr" width="16" height="16" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 11h14M12 5l6 6-6 6"/></svg></a><a class="btn btn-line" href="tel:025117223">02-511-7223</a></div>
  <p class="note">비트플러스는 별도 가입 · 별도 요금이며, 요금은 변경될 수 있습니다.</p>
 </div>
 <div class="lp-chat rv"><div class="ai-g lp-sms" role="img" aria-label="청구를 보내기 전에 확인할 항목을 먼저 보여 주는 예시">
<div class="chat-top"><span>청구 사전점검 · 오늘 3건</span><span>보내기 전</span></div>
<div class="ls-r"><b>명세서 1</b><small>상병 · 처방</small><p>상병과 처방이 맞는지 확인해 주세요</p><em>확인할 항목</em></div>
<div class="ls-r"><b>명세서 2</b><small>약 사용량</small><p>사용량 기준을 확인해 주세요</p><em>확인할 항목</em></div>
<div class="ls-r"><b>명세서 3</b><small>기재 내용</small><p>빠진 내용이 없습니다</p><em>이대로 청구</em></div>
<div class="chat-progress"><span class="ok">✓ 확인하고 청구</span><small>가상 예시</small></div></div></div></div>
</div></div></section>

<section class="sec paper lp-vid lp-b"><div class="wrap"><div class="row">
 <div class="frame rv"><iframe src="https://www.youtube-nocookie.com/embed/pBXJhvWp86w?rel=0&playsinline=1" title="보험 청구 사전점검 소개 영상" loading="lazy" allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen></iframe></div>
 <div class="rv"><div class="kicker">이렇게 이어집니다</div><h2 class="h2">접수에서<br>보험 청구까지<span class="dot">.</span></h2>
  <ol class="lp-flow">
   <li><div><b>퍼스트CRM에서 접수합니다</b><p>상담, 예약, 접수는 지금 쓰시는 화면에서 그대로 하시면 됩니다.</p></div></li>
   <li><div><b>청구 정보가 넘어갑니다</b><p>보험 청구에 필요한 정보가 비트플러스로 자동으로 넘어갑니다.</p></div></li>
   <li><div><b>보내기 전에 점검합니다</b><p>삭감될 만한 내용을 먼저 확인하고, 고친 다음 청구합니다.</p></div></li>
  </ol></div>
</div></div></section>
'''

# 첫 화면 · 의사 편(DB 관리) 광고 도착 자리(#db). 링크: /#db (2026-12-26)
DB_LEAD = r'''<section class="sec dark on-dark lp-hero" id="db"><div class="wrap"><div class="row">
 <div class="rv">
  <span class="soon">상담실장님 다섯 분과 만든 CRM</span>
  <h2 class="h2">CRM의 본질은,<br>DB 관리입니다</h2>
  <p class="lede">원장님 생각하고, 실제 환자들이 움직이는 건 다른 경우가 많습니다. 퍼스트CRM은 강남의 상담실장님 다섯 분을 고문으로 위촉해서, 그분들이 만들어 달라는 대로 만들었습니다.</p>
  <div class="cta"><a class="btn btn-blue" href="{R}demo.html">시연 신청 <svg class="arr" width="16" height="16" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 11h14M12 5l6 6-6 6"/></svg></a><a class="btn btn-line" href="tel:025117223">02-511-7223</a></div>
  <p class="note">병원 환경을 듣고, 실제 화면으로 보여 드립니다.</p>
 </div>
 <div class="lp-chat rv"><div class="ai-g lp-sms" role="img" aria-label="들어온 문의가 빠짐없이 한곳에 남는 예시">
<div class="chat-top"><span>오늘 들어온 문의 · 3건</span><span>모두 등록됨</span></div>
<div class="ls-r"><b>전화 문의</b><small>신규</small><p>전화가 오면 고객 DB로 남습니다</p><em>상담 내용 기록</em></div>
<div class="ls-r"><b>홈페이지 문의</b><small>신규</small><p>상담 차트로 넘어오고, 담당자가 압니다</p><em>담당자에게 문자 알림</em></div>
<div class="ls-r"><b>네이버 예약</b><small>예약</small><p>예약 현황에 함께 보입니다</p><em>다음 주 화요일</em></div>
<div class="chat-progress"><span class="ok">✓ 빠진 문의 없음</span><small>가상 예시</small></div></div></div></div>
</div></div></section>

<section class="sec paper lp-vid lp-b"><div class="wrap"><div class="row">
 <div class="frame rv"><iframe src="https://www.youtube-nocookie.com/embed/xLCVautraMg?rel=0&playsinline=1" title="DB 관리 소개 영상" loading="lazy" allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen></iframe></div>
 <div class="rv"><div class="kicker">이렇게 챙깁니다</div><h2 class="h2">첫 문의에서<br>병원에 오실 때까지<span class="dot">.</span></h2>
  <ol class="lp-flow">
   <li><div><b>DB를 모읍니다</b><p>전화로 온 문의도, 홈페이지 게시판에 남긴 문의도 한곳에 남습니다.</p></div></li>
   <li><div><b>오실 때까지 챙깁니다</b><p>지난 상담 내용을 차트에서 보고, 누가 받아도 이어서 상담합니다.</p></div></li>
   <li><div><b>오신 뒤에도 이어집니다</b><p>치료계획에 맞춰 다음 예약을 안내하는 문자가 나갑니다.</p></div></li>
  </ol></div>
</div></div></section>
'''

def header(R, cur):
    ac = lambda k: ' aria-current="page"' if cur == k else ''
    gm = "".join(f'<a href="{R}product/{g}.html"><b>{n}</b><span>{d}</span></a>' for g,n,d,_ in GROUPS)
    rm = "".join(f'<a href="{R}roles/{s}.html"><b>{n}</b></a>' for s,n,_ in ROLES)
    dg = "".join(f'<a class="sub" href="{R}product/{g}.html">{n}</a>' for g,n,_,_ in GROUPS)
    dr = "".join(f'<a class="sub" href="{R}roles/{s}.html">{n}</a>' for s,n,_ in ROLES)
    return f'''<header class="hd"><div class="wrap">
<a class="logo" href="{R}index.html" aria-label="firstCRM 홈"><img src="{R}brand/wordmark-primary.svg" alt="firstCRM" width="125" height="30"></a>
<nav aria-label="주 메뉴"><ul class="gnb">
 <li class="has"><a href="{R}product/front.html" aria-haspopup="true" aria-expanded="false"{ac("product")}>주요 기능</a>
  <div class="mega simple">{gm}</div></li>
 <li class="has"><a href="{R}roles/director.html" aria-haspopup="true" aria-expanded="false"{ac("roles")}>직무별 활용</a>
  <div class="mega simple">{rm}</div></li>
 <li><a href="{R}pricing.html"{ac("pricing")}>요금 · 도입</a></li>
 <li><a href="{R}blog.html"{ac("blog")}>블로그</a></li>
 <li><a href="{R}news.html"{ac("news")}>제품소식</a></li>
 <li><a href="/studio/">1stSTUDIO</a></li>
</ul></nav>
<div class="right"><a class="kakao" href="{KAKAO}" target="_blank" rel="noopener" aria-label="카카오톡 채널로 문의" title="카카오톡 채널로 문의">{KAKAO_ICO}</a><a class="btn btn-navy btn-sm" href="{R}demo.html">시연 신청</a>
<button class="burger" aria-label="메뉴 열기" aria-expanded="false"><span></span></button></div>
</div></header>
<div class="drawer" aria-label="모바일 메뉴">
 <a href="{R}product/front.html">주요 기능</a>{dg}
 <a href="{R}roles/director.html">직무별 활용</a>{dr}
 <a href="{R}pricing.html">요금 · 도입</a><a href="{R}blog.html">블로그</a><a href="{R}news.html">제품소식</a><a href="/studio/">1stSTUDIO</a>
 <a class="kakao-row" href="{KAKAO}" target="_blank" rel="noopener">{KAKAO_ICO} 카카오톡으로 문의</a>
 <a class="btn btn-navy" href="{R}demo.html">시연 신청</a>
</div>'''

def footer(R):
    p = "".join(f'<li><a href="{R}product/{s}.html">{n}</a></li>' for s,n,_,_ in GROUPS)
    r = "".join(f'<li><a href="{R}roles/{s}.html">{n}</a></li>' for s,n,_ in ROLES)
    return f'''<footer class="ft"><div class="wrap">
<div class="top">
 <div><img src="{R}brand/wordmark-reverse.svg" alt="firstCRM" width="125" height="30"><p>성형외과 · 피부과 상담실을 위한 클라우드 CRM. 하나로 모으고, 다음 관계로 잇다.</p></div>
 <div><h4>제품</h4><ul>{p}</ul></div>
 <div><h4>직무별</h4><ul>{r}</ul></div>
 <div><h4>시작하기</h4><ul><li><a href="{R}pricing.html">요금 · 도입</a></li><li><a href="{R}blog.html">블로그</a></li><li><a href="{R}news.html">제품소식</a></li><li><a href="{R}demo.html">시연 신청</a></li></ul></div>
 <div><h4>연동서비스</h4><ul><li><a href="/studio/">1stSTUDIO</a></li></ul></div>
</div>
<div class="bot"><div>(주)인에이블소프트 · 사업자등록번호 613-88-00648 · 서울 강남구 테헤란로4길 15 메가시티오피스텔 1310호 · 대표전화 {TEL}<br>정보보호최고책임자 송철수(대표이사) · <a href="mailto:support@enablesoft.co.kr">support@enablesoft.co.kr</a></div>
<div><a href="{R}privacy.html">개인정보 처리방침</a></div></div>
</div></footer>'''

import re as _re
_HT = _re.compile(r'(<h[12][^>]*>)(.*?)(</h[12]>)', _re.S)
_PD = _re.compile(r'(?<=[가-힣A-Za-z0-9)"\'])\.(?=\s*(?:<em|<br|<span class="dot"|$))')
def blue_periods(html):
    """제목(h1·h2) 끝 마침표를 파란색으로 (12/09)"""
    return _HT.sub(lambda m: m.group(1) + _PD.sub('<span class="dot">.</span>', m.group(2)) + m.group(3), html)

# ---------------------------------------------------------------- SEO · GEO · AEO (12/10)
import json as _json, html as _html
SITE = "https://enablesoft.co.kr/"
OLD_PARENT = {c: g for g, _, _, ch in GROUPS for c in ch}      # 옛 기능 페이지 → 새 묶음 페이지
SITEMAP = []
ORG = {"@type": "Organization", "@id": SITE + "#org", "name": "(주)인에이블소프트", "url": SITE,
       "logo": SITE + "brand/symbol-primary.svg", "telephone": "+82-2-511-7223",
       "address": {"@type": "PostalAddress", "addressCountry": "KR", "addressRegion": "서울", "addressLocality": "강남구",
                   "streetAddress": "테헤란로4길 15 메가시티오피스텔 1310호"},
       "sameAs": [KAKAO, "https://studio.1stcrm.co.kr/"]}
APP = {"@type": "SoftwareApplication", "@id": SITE + "#app", "name": "firstCRM", "alternateName": "1stCRM",
       "applicationCategory": "BusinessApplication", "operatingSystem": "웹 브라우저", "inLanguage": "ko",
       "description": "성형외과 · 피부과 상담실을 위한 클라우드 CRM. 전화(CTI) · 예약 · 접수 · 상담 차트 · 수납 · 문자를 한 화면에서 쓰고, AI 고객관리(베타)가 고객이 빠지는 구간을 찾아 문자 세팅을 추천합니다.",
       "url": SITE, "publisher": {"@id": SITE + "#org"},
       "offers": {"@type": "Offer", "price": "200000", "priceCurrency": "KRW", "url": SITE + "pricing.html",
                  "priceSpecification": {"@type": "UnitPriceSpecification", "price": "200000", "priceCurrency": "KRW",
                                         "unitText": "월", "valueAddedTaxIncluded": False}}}
_DET = _re.compile(r'<details><summary>(.*?)</summary>(.*?)</details>', _re.S)
_NOSNIP = _re.compile(r'<div class="(stage-bg|fc-m|rs-stage|jm|rs|ai-g)([ "])')
def _txt(h): return _re.sub(r'\s+', ' ', _html.unescape(_re.sub(r'<[^>]+>', ' ', h))).strip()

def page(path, title, desc, cur, body, art=None):
    depth = path.count("/")
    R = "../" * depth
    url = SITE + ("" if path == "index.html" else path)
    slug = path.rsplit("/", 1)[-1][:-5]
    old = path.startswith("product/") and slug in OLD_PARENT
    hide = old or path in ("product/index.html", "roles/index.html")
    canon = SITE + f"product/{OLD_PARENT[slug]}.html" if old else ((SITE + ("roles/director.html" if path.startswith("roles/") else "product/front.html")) if hide else url)
    if not hide: SITEMAP.append(url)
    # 구조화 데이터 — 홈: 회사 · 사이트 · 제품 / 하위: 이동 경로 / 질문이 있으면 FAQ (확인 전 답은 뺀다)
    g = []
    if path == "index.html":
        g += [ORG, {"@type": "WebSite", "@id": SITE + "#site", "name": "firstCRM", "url": SITE, "inLanguage": "ko", "publisher": {"@id": SITE + "#org"}}, APP]
    else:
        crumbs = [("firstCRM", SITE)]
        if depth: crumbs.append((("블로그", SITE + "blog.html") if cur == "blog" else ("제품소식", SITE + "news.html")) if path.startswith("news/") else (("주요 기능" if path.startswith("product/") else "직무별 활용"), SITE + path.split("/")[0] + "/" + ("front.html" if path.startswith("product/") else "director.html")))
        crumbs.append((title.split(" — ")[0], url))
        g.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]})
    if path == "pricing.html": g.append(APP)
    if art:   # 12/31 쓴 사람이 있는 글 — 누가 언제 쓴 글인지 검색 · AI에 알린다
        g.append({"@type": "Article", "headline": title.split(" — ")[0], "description": desc, "datePublished": art["date"], "inLanguage": "ko", "mainEntityOfPage": url,
                  "author": {"@type": "Person", "name": "송철수", "jobTitle": "(주)인에이블소프트 대표이사"}, "publisher": ORG, "image": SITE + "og.png"})
    qa = [(_txt(q), _txt(a)) for q, a in _DET.findall(body) if "todo" not in a]
    if qa: g.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]})
    ld = _json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False).replace("</", "<\\/")
    t, d = _html.escape(_txt(title)), _html.escape(_txt(desc))
    meta = (f'<link rel="canonical" href="{canon}">' + ('<meta name="robots" content="noindex,follow">' if hide else '') +
            f'<meta property="og:type" content="website"><meta property="og:site_name" content="firstCRM"><meta property="og:locale" content="ko_KR">'
            f'<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{canon}">'
            f'<meta property="og:image" content="{SITE}og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{d}"><meta name="twitter:image" content="{SITE}og.png">'
            f'<script type="application/ld+json">{ld}</script>')
    body = _NOSNIP.sub(lambda m: f'<div data-nosnippet class="{m.group(1)}{m.group(2)}', body)   # 화면 예시(예시 이름 · 숫자)는 검색 · AI 인용에서 뺀다
    html = f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
{meta}
<link rel="icon" href="{R}brand/favicon.svg" type="image/svg+xml"><link rel="icon" href="{R}brand/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="{R}brand/apple-touch-icon.png">
<link rel="stylesheet" href="{R}assets/site.css?v={VER}">{NAVER if path == "index.html" else ""}{TRACK}</head>
<body>{header(R, cur)}<main>{body.replace("{R}", R)}</main>{footer(R)}
<script src="{R}assets/site.js?v={VER}"></script></body></html>'''
    html = blue_periods(html)
    html = _re.sub(r'(shots/news/img/[\w.-]+?)\.(?:png|jpe?g)\b', r'\1.webp', html, flags=_re.I)
    f = OUT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(html, encoding="utf-8")

# ---------------------------------------------------------------- mocks
def m_app():
    times = ["10:00","10:30","11:00","11:30","12:00","13:30","14:00","14:30"]
    ev = {(0,1):'<div class="ev g">김○○ · 내원<small>보톡스 리터치</small></div>',
          (1,2):'<div class="ev b h2x">이○○ · 상담중<small>눈 재수술 상담</small></div>',
          (2,0):'<div class="ev v">박○○ · 예약<small>네이버 예약</small></div>',
          (3,3):'<div class="ev o">최○○ · 변경<small>11:30 → 14:00</small></div>',
          (5,1):'<div class="ev v">정○○ · 예약<small>카카오 예약</small></div>',
          (6,2):'<div class="ev g">한○○ · 내원<small>레이저 토닝 5회차</small></div>',
          (4,3):'<div class="ev b">윤○○ · 상담<small>코 성형 첫 상담</small></div>'}
    cells = '<div class="t"></div>' + "".join(f'<div class="hdr">{n}</div>' for n in ["상담실 1","상담실 2","시술실","피부관리"])
    for r,t in enumerate(times):
        cells += f'<div class="t">{t}</div>' + "".join(f'<div class="c">{ev.get((r,c),"")}</div>' for c in range(4))
    return f'''<div class="win"><div class="win-top"><div class="lights"><i></i><i></i><i></i></div>
<div class="tabs"><span class="on">예약현황</span><span>접수현황</span><span>상담차트</span><span>수납</span></div><div class="who">상담실장 · 강남본원</div></div>
<div class="app"><nav class="side" aria-hidden="true"><p>예약</p><a class="on"><i></i>예약현황</a><a><i></i>접수현황</a><a><i></i>예약검색</a>
<p>차트</p><a><i></i>상담차트</a><a><i></i>펜차트</a><a><i></i>사진차트</a><a><i></i>관리차트</a><p>운영</p><a><i></i>수납</a><a><i></i>문자</a><a><i></i>통계</a></nav>
<div class="sched"><div class="sched-head"><b>12월 9일 (화)</b><div class="pills"><span>오늘 예약 23</span><span>내원 9</span><span>대기 2</span></div></div><div class="grid">{cells}</div></div>
<aside class="call"><div class="ring"><span class="pulse"></span>전화 수신 중<small>010-****-1234</small></div>
<div class="cust"><div class="av">이</div><div><b>이○○ 님</b><span>재방문 · 4회 내원 · 마지막 11/28</span></div></div>
<div class="chips"><span class="chip b">눈 재수술 관심</span><span class="chip">회복기간 중요</span><span class="chip">네이버 유입</span></div>
<ul class="hist"><li><span>11/28</span><b>눈 재수술 상담 · 견적 안내</b></li><li><span>10/02</span><b>보톡스 · 수납 완료</b></li><li><span>08/15</span><b>첫 상담 · 사진 4장</b></li></ul>
<div class="acts"><span class="p">예약 잡기</span><span>상담 기록</span></div></aside></div>
<span class="sample">화면 예시 · 가상 데이터</span></div>'''

def m_call():
    return '''<div class="win round" style="max-width:420px;margin:0 auto"><div class="win-top"><div class="lights"><i></i><i></i><i></i></div><div class="tabs"><span class="on">전화 수신</span></div></div>
<div class="call" style="border:0;padding:20px"><div class="ring"><span class="pulse"></span>전화 수신 중<small>010-****-1234</small></div>
<div class="cust"><div class="av">이</div><div><b>이○○ 님</b><span>재방문 · 4회 내원</span></div></div>
<div class="chips"><span class="chip b">눈 재수술 관심</span><span class="chip">회복기간 중요</span></div>
<ul class="hist"><li><span>다음 예약</span><b>12/18 (목) 14:00 · 수술 전 검사</b></li><li><span>최근 상담</span><b>11/28 눈 재수술 · 견적 안내</b></li><li><span>담당</span><b>상담실장 김○○</b></li></ul>
<div class="acts"><span class="p">예약 잡기</span><span>통화 메모</span></div></div></div>'''

def m_pen():
    return '''<div class="win round"><div class="win-top"><div class="lights"><i></i><i></i><i></i></div><div class="tabs"><span>상담차트</span><span class="on">펜차트</span><span>사진차트</span></div></div>
<div class="pen"><div class="canvas"><div class="tools"><i class="on"></i><i></i><i></i></div>
<svg viewBox="0 0 300 340" aria-hidden="true"><ellipse cx="150" cy="170" rx="92" ry="122" fill="none" stroke="#C9CFD8" stroke-width="2"/>
<path d="M108 150q18-10 34 0M158 150q18-10 34 0" fill="none" stroke="#C9CFD8" stroke-width="2"/><path d="M150 165v40l-10 8" fill="none" stroke="#C9CFD8" stroke-width="2"/><path d="M128 240q22 12 44 0" fill="none" stroke="#C9CFD8" stroke-width="2"/>
<path d="M104 142q20-16 40-4" fill="none" stroke="#2E8FFF" stroke-width="3" stroke-linecap="round"/><path d="M156 138q20-12 40 4" fill="none" stroke="#2E8FFF" stroke-width="3" stroke-linecap="round"/>
<path d="M196 120l40-30" stroke="#202C43" stroke-width="1.5"/><text x="210" y="84" font-size="13" fill="#202C43" font-family="Pretendard">절개 6mm</text>
<circle cx="120" cy="200" r="16" fill="none" stroke="#F97316" stroke-width="2.5" stroke-dasharray="4 4"/><text x="40" y="262" font-size="12" fill="#C2410C" font-family="Pretendard">색소 주의</text></svg></div>
<div class="form"><h4>시술 동의서</h4><div class="f"><span>고객</span><b>이○○</b></div><div class="f"><span>시술</span><b>상안검 재수술</b></div><div class="f"><span>설명</span><b>부작용 · 회복기간 안내 완료</b></div><div class="f"><span>일시</span><b>2026.12.09 11:42</b></div>
<div class="sign"><small>고객 서명</small><svg viewBox="0 0 160 50"><path d="M5 35c15-30 25 10 40-5s20-20 30 0 25 5 40-10 25 10 40 5" fill="none" stroke="#202C43" stroke-width="2.2" stroke-linecap="round"/></svg></div></div></div>
<span class="sample">화면 예시 · 가상 데이터</span></div>'''

def m_bill():
    return '''<div class="win round"><div class="win-top"><div class="lights"><i></i><i></i><i></i></div><div class="tabs"><span class="on">수납</span><span>처방전</span></div><div class="who">이○○ 님</div></div>
<table class="tbl"><thead><tr><th>항목</th><th>구분</th><th class="r">수량</th><th class="r">금액</th></tr></thead><tbody>
<tr><td>상안검 재수술</td><td>수술</td><td class="r">1</td><td class="r">2,800,000</td></tr>
<tr><td>수술 전 검사</td><td>검사</td><td class="r">1</td><td class="r">120,000</td></tr>
<tr><td>회복 관리 패키지</td><td>관리</td><td class="r">3</td><td class="r">270,000</td></tr>
<tr><td>패키지 할인</td><td>할인</td><td class="r"></td><td class="r">−90,000</td></tr>
<tr class="sum"><td colspan="3">합계 · 카드 2,000,000 / 현금 1,100,000</td><td class="r">3,100,000</td></tr></tbody></table>
<div style="padding:14px 16px;font-size:12px;color:#6B7686;display:flex;gap:16px"><span>● 처방전 1건 발행</span><span>● DUR 확인 완료</span></div></div>'''

def m_phone():
    return '''<div class="phone"><div class="scr"><div class="from">강남○○성형외과</div>
<div class="bubble">이○○ 님, <b>12월 18일(목) 오후 2시</b> 수술 전 검사 예약이 확정되었습니다. 변경은 02-000-0000으로 연락 주세요.</div>
<div class="bubble">시술 후 <b>2주</b>가 지났습니다. 붓기와 회복은 괜찮으신가요? 경과 확인 내원을 안내드립니다.</div>
<div class="bubble me">네 다음 주 화요일 가능할까요?</div></div></div>'''

def m_stats():
    hs = [38,52,46,61,58,72,66,80,74,88,70,92]
    bars = "".join(f'<div style="height:{h}%"{" class=hi" if i==len(hs)-1 else ""}></div>' for i,h in enumerate(hs))
    xs = "".join(f"<span>{m}</span>" for m in ["1","2","3","4","5","6","7","8","9","10","11","12"])
    return f'''<div class="win round"><div class="win-top"><div class="lights"><i></i><i></i><i></i></div><div class="tabs"><span class="on">통계</span><span>통화목록</span></div><div class="who">2026년</div></div>
<div class="kpis"><div><span>상담 → 예약</span><b>52%</b></div><div><span>신규 · 재방문</span><b>41 · 87</b></div><div><span>통화 건수</span><b>1,284</b></div></div>
<div style="padding:24px 16px 16px"><div class="bars">{bars}</div><div class="bars-x">{xs}</div></div>
<span class="sample">화면 예시 · 가상 데이터</span></div>'''

FLOW_SVG = '''<svg class="flowline" viewBox="0 0 1440 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<path d="M-40 860 C 300 860, 520 700, 900 690 S 1240 560, 1290 300 S 1330 120, 1300 110"/><circle cx="1300" cy="110" r="9"/></svg>'''


# ---------------------------------------------------------------- hero key visual : infinity of journey + staff
def hero_loop():
    import math
    VW, VH, CX, CY, A, YS = 1200, 340, 600, 170, 560, 0.82
    def pt(t):
        d = 1 + math.sin(t) ** 2
        return CX + A * math.cos(t) / d, CY + A * math.sin(t) * math.cos(t) / d * YS
    P = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in (pt(2 * math.pi * i / 720) for i in range(721)))
    stops = [
     # (t, dx, dy, html)  — left loop = 고객 여정, right loop = 병원의 하루
     (math.pi/2+0.95, "0%", "-70%", '<div class="ui"><p class="tag"><i class="d c"></i>홈페이지 상담 · 밤 11:42</p><div class="bub">쌍꺼풀 재수술도 상담 가능할까요?</div><div class="bub me">네, 내일 오전 상담 가능해요 🙂</div></div>'),
     (math.pi,       "-6%", "0%",  '<div class="ui"><p class="tag"><i class="d c"></i>예약 확정</p><div class="cal"><b>18</b><div><strong>12월 18일 (목) 14:00</strong><span>수술 전 검사 · 네이버 예약</span></div></div></div>'),
     (3*math.pi/2-0.95, "0%", "70%", '<div class="ui"><p class="tag"><i class="d c"></i>시술 후 2주 · 자동 안내</p><div class="noti"><span class="ap">💬</span><div><strong>붓기는 괜찮으신가요?</strong><span>경과 확인 내원을 안내드려요</span></div></div></div>'),
     (-math.pi/2+0.95, "0%", "70%", '<div class="ui"><p class="tag"><i class="d s"></i>전화 수신 · 상담실장</p><div class="who2"><span class="av2">이</span><div><strong>이○○ 님</strong><span>재방문 4회 · 눈 재수술 관심</span></div></div></div>'),
     (0,             "6%", "0%",   '<div class="ui"><p class="tag"><i class="d s"></i>펜차트 · 원장</p><div class="pen2"><svg viewBox="0 0 120 54"><path d="M8 30q14-14 28 0M52 30q14-14 28 0" fill="none" stroke="#2E8FFF" stroke-width="2.4" stroke-linecap="round"/><path d="M92 40c6-12 10 6 16-4s6 8 10 0" fill="none" stroke="#202C43" stroke-width="1.6" stroke-linecap="round"/></svg><span>동의서 서명 완료 ✓</span></div></div>'),
     (math.pi/2-0.95, "0%", "-70%", '<div class="ui"><p class="tag"><i class="d s"></i>수납 · 데스크</p><div class="pay"><span>상안검 재수술 외 2건</span><strong>3,100,000원</strong><em>수납 완료</em></div></div>'),
    ]
    chips = ""
    for t, dx, dy, html in stops:
        x, y = pt(t)
        chips += f'<div class="node" style="left:{x / VW * 100:.2f}%;top:{y / VH * 100:.2f}%"><i class="pin"></i><div class="uiw" style="--dx:{dx};--dy:{dy}">{html}</div></div>'
    return f'''<section class="hero4">
 <div class="wrap h4copy">
  <div class="h-id rise1"><i></i>성형외과 · 피부과 전용 클라우드 CRM</div>
  <h1 class="slogan"><span class="ln"><span>하나로 모으고,</span></span><span class="ln"><span>다음 관계로 잇다<i class="pt"></i></span></span></h1>
  <p class="h4lede rise2"><b>예약 · 상담 · 차트 · 수납 · 문자</b>를 하나로 모은 병원 CRM. <br>첫 문의부터 재방문까지, 고객과 병원의 관계를 한 흐름으로 잇습니다.</p>
  <div class="cta rise3"><a class="btn btn-navy" href="{{R}}demo.html">시연 신청 {ARR}</a><a class="btn btn-line" href="{{R}}product/front.html">제품 둘러보기</a></div>
 </div>
 <div class="wrap"><div class="loop" style="aspect-ratio:{VW}/{VH}" aria-label="고객 여정과 병원의 일이 firstCRM에서 만나는 무한 고리">
  <svg viewBox="0 0 {VW} {VH}" preserveAspectRatio="none" aria-hidden="true"><path class="track" d="{P}"/><path class="run" d="{P}"/><circle class="comet" r="7"/></svg>
  <span class="lbl l">고객 여정</span><span class="lbl r">병원의 하루</span>
  {chips}
  <span class="core" style="left:50%;top:50%"><img src="{{R}}brand/symbol-micro.svg" alt=""><b>firstCRM</b></span>
 </div></div>
</section>'''

# ---------------------------------------------------------------- home
RS_I = {  # 1.6px stroke icons, 24 box
 "cal":'<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4"/>',
 "acc":'<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4M8 14h3M8 17h6"/>',
 "srch":'<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4"/><circle cx="15" cy="16" r="2.4"/>',
 "user":'<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
 "card":'<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h4"/>',
 "chart":'<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4v2h6V4M9 11h6M9 15h4"/>',
 "img":'<rect x="4" y="4" width="16" height="16" rx="2"/><path d="m4 16 5-5 4 4 2-2 5 5"/>',
 "pen":'<path d="M8 4H6a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2h7M9 4v2h6V4"/><path d="m14 19 6-6-2-2-6 6v2z"/>',
 "call":'<path d="M5 4h4l2 5-3 2a11 11 0 0 0 5 5l2-3 5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "msg":'<rect x="3" y="6" width="18" height="13" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "stat":'<path d="M4 4v16h16"/><path d="m7 15 4-4 3 3 5-6"/>',
}

def rs_ic(k): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{RS_I[k]}</svg>'

def rs_shell(active, btns, content, cls=""):
    """접힌 왼쪽 메뉴(아이콘만) + 위 도구줄 — 실제 앱의 접힘 상태를 다시 그림"""
    menu = ["cal","acc","srch",None,"user","card","chart","img","pen",None,"call","msg","stat"]
    side = "".join('<i class="sep"></i>' if k is None else f'<span class="mi{" on" if k==active else ""}">{rs_ic(k)}</span>' for k in menu)
    top = "".join(f'<span class="bt">{t}</span>' for t in btns)
    return f'''<div class="rs rs-mini {cls}"><aside class="rs-side"><div class="rs-logo"><img src="{{R}}brand/symbol-white.svg" alt=""></div>{side}</aside>
 <div class="rs-main"><div class="rs-top">{top}<span class="gap"></span><span class="bt ic">공지사항</span><span class="bt ic">도움말</span></div>{content}</div></div>'''

def rs_cti():
    rows = [("수신","14:32","010-****-5821","이서연","눈 재수술 상담 문의"),("발신","14:10","010-****-1290","최유진","2차 상담 일정 확인"),
            ("부재","13:52","010-****-7733","신규","—"),("수신","13:20","010-****-4410","박하은","리프팅 예약 변경"),("수신","11:05","010-****-0932","강도윤","보톡스 재방문")]
    tr = "".join(f'<tr><td><em class="k {"in" if k=="수신" else "out" if k=="발신" else "miss"}">{k}</em></td><td>{t}</td><td>{n}</td><td><b>{c}</b></td><td>{m}</td></tr>' for k,t,n,c,m in rows)
    content = f'''<div class="rs-filter"><span class="lb">통화일자</span><span class="inp">2026.12.09</span><span class="bt">오늘</span><span class="gap"></span><span class="bk">검색</span></div>
 <table class="rs-tbl"><thead><tr><th>구분</th><th>시간</th><th>전화번호</th><th>고객명</th><th>메모</th></tr></thead><tbody>{tr}</tbody></table>'''
    pop = f'<div class="rs-pop cti">{jm_cti()}</div>'
    return '<div class="rs-stage">' + rs_shell("call", ["고객등록","예약등록","상담등록"], content) + pop + '</div>'

def rs_pen():
    """펜차트 — 실제 새 디자인 구조(검색줄 · 도구줄 · 카드 격자 196×264)를 다시 그림 · 예시 데이터.
       카드 = 머리(체크 · 작성시각 · 수정/삭제) + 회색 미리보기(문서 축소판) + 표식(왼쪽 위 서명 알약 · 오른쪽 아래 N장)"""
    seal = '<svg viewBox="0 0 16 16" width="11" height="11"><path fill="currentColor" d="M8 1l1.8 1.3 2.2-.2.7 2.1 1.8 1.3-.7 2.1.7 2.1-1.8 1.3-.7 2.1-2.2-.2L8 15l-1.8-1.3-2.2.2-.7-2.1L1.5 10.5l.7-2.1-.7-2.1 1.8-1.3.7-2.1 2.2.2z"/></svg>'
    docs = {
     "eye": '<path d="M14 40c10-9 26-12 38-8 7 2 12 5 16 9" stroke="#191F28"/><path d="M14 40c11 7 29 9 43 4 5-1 9-3 11-4" stroke="#191F28"/><circle cx="40" cy="40" r="5" stroke="#191F28"/><path d="M15 36c11-8 27-10 40-6 6 2 10 4 13 7" stroke="#F04452" stroke-dasharray="2 2.5"/>',
     "nose": '<path d="M40 16v26c-3 5-8 6-11 5M40 42c3 5 8 6 11 5" stroke="#191F28"/><path d="M37 18c-2 10-2 18 0 24" stroke="#F04452" stroke-dasharray="2 2.5"/><path d="M48 24l8-5" stroke="#2E8FFF"/>',
     "form": '<rect x="14" y="14" width="52" height="5" rx="1" fill="#D1D6DB"/><path d="M14 27h52M14 33h52M14 39h40M14 45h46M14 51h30" stroke="#E1E5EA"/><path d="M44 62c4-5 6 2 9-1s4-3 7 0" stroke="#191F28"/>',
     "face": '<ellipse cx="40" cy="40" rx="20" ry="25" stroke="#191F28"/><path d="M26 52c5 8 23 8 28 0" stroke="#F04452" stroke-dasharray="2 2.5"/><path d="M30 34h6M44 34h6" stroke="#191F28"/>',
    }
    cards = [("2026-12-09 14:20","eye","s",2),("2026-12-09 11:05","form","s",None),("2026-12-09 10:40","nose","p",2),("2026-12-08 17:30","face",None,None),
             ("2026-12-08 15:10","form","s",3),("2026-12-08 13:00","eye",None,None),("2026-12-08 11:20","nose","s",None),("2026-12-07 16:45","form","p",2)]
    def card(t, d, sg, n):
        pill = (f'<em class="pp s">{seal}전자서명</em>' if sg=="s" else f'<em class="pp p">{seal}일부서명 1/2</em>' if sg=="p" else '')
        cnt = f'<em class="pn-n">{n}장</em>' if n else ''
        return (f'<div class="pcard"><div class="ph"><i class="cb"></i><span>{t}</span><span class="ic"><svg viewBox="0 0 16 16" width="11" height="11" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M10.5 2.5l3 3L6 13H3v-3z"/></svg></span><span class="ic"><svg viewBox="0 0 16 16" width="11" height="11" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"><path d="M3 4.5h10M6.5 4.5V3h3v1.5M4.5 4.5l.6 8.5h5.8l.6-8.5"/></svg></span></div>'
                f'<div class="pv"><div class="doc"><svg viewBox="0 0 80 80" fill="none" stroke-width="1.3" stroke-linecap="round">{docs[d]}</svg></div>{pill}{cnt}</div></div>')
    grid = "".join(card(*c) for c in cards)
    content = f'''<div class="rs-filter"><span class="lb">작성일자</span><span class="inp">2026.12.07</span><span class="tl">~</span><span class="inp">2026.12.09</span><span class="bt">오늘</span><span class="sel">기간선택</span><span class="inp ph">제목</span><span class="ck">전자서명</span><span class="ck">미서명</span><span class="gap"></span><span class="bt">상세검색</span><span class="bk">검색</span><span class="bt">초기화</span></div>
 <div class="rs-filter pn-tb"><span class="ck">전체 선택</span><span class="cnt">검색결과 총 8건</span><span class="cta">전자서명</span><span class="bt">휴지통</span><span class="dl">삭제</span><span class="gap"></span><span class="sel n">30 ▾</span></div>
 <div class="pgrid">{grid}</div>'''
    return rs_shell("pen", ["고객등록","예약등록","수납등록","펜차트등록"], content, "rs-pn")

def rs_ums():
    rows = [("12.09 09:00","김지민","예약 안내","[1stCRM의원] 오늘 오전 9시 상담 예약을 안내드립니다.","성공"),
            ("12.09 10:30","오지훈","시술 후 안내","수술 후 2주, 붓기는 괜찮으신가요? 경과 확인 내원을…","성공"),
            ("12.08 18:00","정민서","전날 안내","내일 오전 10시 20분 수술 전 검사 예약이 있습니다.","성공"),
            ("12.08 14:12","한예린","재방문 안내","레이저 토닝 6회차 시기입니다. 편한 시간에 예약…","성공"),
            ("12.08 11:40","윤지아","예약 변경","예약이 12월 9일 11:00로 변경되었습니다.","대기")]
    tr = "".join(f'<tr><td>{t}</td><td><b>{n}</b></td><td><em class="tg">{k}</em></td><td class="msg">{m}</td><td><em class="st {"ok" if st=="성공" else "wait"}">{st}</em></td></tr>' for t,n,k,m,st in rows)
    content = f'''<div class="rs-filter"><span class="lb">발송일자</span><span class="inp">2026.12.08 ~ 12.09</span><span class="sel">문자종류</span><span class="gap"></span><span class="bk">검색</span></div>
 <table class="rs-tbl"><thead><tr><th>발송시간</th><th>수신자</th><th>문자종류</th><th>문자내용</th><th>발송상태</th></tr></thead><tbody>{tr}</tbody></table>'''
    return rs_shell("msg", ["고객등록","예약등록","문자발송"], content)


def rs_cura():
    """AI 고객관리 β 홈(04-C) — 실제 curation/home.tsx 구조를 다시 그림 · 숫자는 예시"""
    def co(title, n, sub, rank=None, tag=None, foot="+ 캠페인 만들기"):
        top = ""
        if rank or tag:
            top = '<div class="ctop">' + (f'<i class="rk">{rank}</i>' if rank else '') + (f'<em class="tg {tag[0]}">{tag[1]}</em>' if tag else '') + '</div>'
        hot = " hot" if rank == 1 else ""
        return f'<div class="co{hot}">{top}<b class="ct">{title}</b><div class="cs"><b>{n}명</b>{sub}</div><div class="cf">{foot}<span>›</span></div></div>'
    def stage(i, t, sub, line, rate, med, cards):
        return (f'<section class="st"><div class="sh"><i>{i}</i><b>{t}</b><span>{sub}</span></div>'
                f'<div class="cv"><div>{line} <b>{rate}%</b></div><div class="bar"><i style="width:{rate}%"></i><u style="left:{med}%"></u></div><span>중위 {med}%</span></div>{cards}</section>')
    cols = (stage(1,"예약 전","문의 · 등록","신규 → 30일 안 예약",41,48, co("통화했지만 예약 안 함",86," · 최근 30일",rank=2))
          + stage(2,"예약 후","내원 전","예약 → 내원",88,86, co("노쇼 후 재예약 없음",23," · 최근 90일",tag=("good","강점")))
          + stage(3,"내원","상담 · 결제","상담 → 시술",52,61, co("상담 후 미내원",142," · 최근 180일",rank=1,tag=("hot","가장 새는 곳"),foot='캠페인 <b>1개</b> <em>보내는 중 1</em>'))
          + stage(4,"시술·수술 후","재방문","재방문 고객 비율",34,38, co("마지막 방문 120~365일",318," · 새 예약 없음",rank=3)))
    content = ('<div class="cu"><div class="cu-hd"><b>AI 고객관리 <em class="beta">BETA</em></b><span class="mu">분석 기준 2026-12-07 · 매주 월요일 새벽 다시 분석</span><span class="gap"></span><span class="pr">+ AI와 대화로 새 캠페인</span></div>'
        '<div class="cu-dg"><p><b>AI 진단</b> · 상담까지 온 고객이 시술로 이어지는 비율이 비슷한 병원보다 낮아요. 상담 후 2주 안에 안내 문자를 보내는 것부터 권해요.</p><span class="bt">문제 지점 자세히</span></div>'
        '<div class="cu-sub"><b>여정 × 코호트</b><span>막대 = 우리 · 검은 선 = 재방문이 비슷한 병원 중위 · <i class="rk">1</i> = 문제 지점 순위</span></div>'
        f'<div class="cu-jr">{cols}</div></div>')
    return rs_shell("msg", ["고객등록","예약등록","문자발송"], content, "rs-cu")


def jm_cti():
    def row(l1,v1,l2=None,v2=None):
        r=f'<span class="lb">{l1}:</span><span class="v">{v1}</span>'
        r+= f'<span class="lb">{l2}:</span><span class="v">{v2}</span>' if l2 else ''
        return r
    grid = (row("고객이름",'<span class="dd">이서연 <i>▾</i></span><em class="cnt">2</em>',"고객번호","010-****-5821")
          + row("담당 서비스 제공자","김원장","상담자","김실장")
          + row("마지막예약","2026-11-28 15:00","다음예약","2026-12-18 14:00"))
    b1 = ["저장","","","","예약현황",("상담생성","red")]
    b2 = ["","",("메모","blue"),"검색","예약생성","차트보기"]
    btn = lambda x: '<span></span>' if x=="" else (f'<span class="b {x[1]}">{x[0]}</span>' if isinstance(x,tuple) else f'<span class="b">{x}</span>')
    return f"""<div class="jm jm-cti"><div class="ct-bar"><b>1stCRM CTI</b><span>전화가 왔습니다</span></div>
<div class="ct-top"><div class="ct-pf"><i class="av"><svg viewBox="0 0 24 24"><circle cx="12" cy="9" r="4.2" fill="#C9CED6"/><path d="M4 21c1.6-4.4 4.6-6.4 8-6.4s6.4 2 8 6.4z" fill="#C9CED6"/></svg></i><span class="tm">00:12</span></div>
<div class="ct-grid">{grid}<span class="lb">내용:</span><span class="v memo">눈 재수술 상담 · 견적 안내. 붓기 관리 문의 있었음.</span></div></div>
<div class="ct-btns">{''.join(btn(x) for x in b1)}</div><div class="ct-btns">{''.join(btn(x) for x in b2)}</div></div>"""

def jm_resv():
    blocks = [(0,0,2,"김지민","F","상담__쌍꺼풀","N"),(0,3,2,"최유진","F","상담__코 성형","K"),(0,6,2,"윤지아","F","상담",None),
              (1,1,2,"이서연","F","시술__레이저 토닝",None),(1,4,3,"정민서","F","수술__눈 재수술","N"),(1,8,2,"임수아","F","시술__필러","K"),(0,9,2,"오지훈","M","관리__수술 후 경과",None)]
    times=["AM 09:00","AM 09:20","AM 09:40","AM 10:00","AM 10:20","AM 10:40","AM 11:00","AM 11:20","AM 11:40","PM 12:00","PM 12:20"]
    rows="".join(f'<span class="t" style="grid-row:{r+2}">{t}</span><i class="ln" style="grid-row:{r+2}"></i>' for r,t in enumerate(times))
    chip=lambda c: f'<i class="pc {"nv" if c=="N" else "kk"}">{c}</i>' if c else ''
    bl="".join(f'<div class="b c{c}" style="grid-column:{c+2};grid-row:{r+2}/span {n}"><b>{chip(ch)}{nm}<em class="{g}">{g}</em></b><span>[{it}]</span></div>' for c,r,n,nm,g,it,ch in blocks)
    heads='<span class="h" style="grid-column:2">상담실</span><span class="h" style="grid-column:3">시술실</span>'
    card=lambda st,ur,dt,dd,ch,chl,nm,ph,prod: f"""<div class="oc"><div class="oc-h"><em class="bd {'wait' if st=='승인 대기' else 'ok'}">{st}</em>{'<span class="ur">● 안 읽음</span>' if ur else ''}</div>
<div class="oc-d"><b>{dt}</b><span class="dd">{dd}</span></div><div class="oc-c"><i class="chip {ch}">{chl}</i><span>{nm}</span><span class="ph">{ph}</span></div><div class="oc-p">{prod}</div>
{'<div class="oc-a"><span class="no">거절</span><span class="yes">수락</span></div>' if st=='승인 대기' else ''}</div>"""
    panel = (card("승인 대기",True,"12.10 (목) 14:00~14:30","D-1","nv","N 네이버","신채원","010-****-3317","쌍꺼풀 상담")
           + card("승인 대기",True,"12.11 (금) 11:00~11:30","D-2","kk","K 카카오","배소율","010-****-2048","레이저 토닝 1회"))
    return f"""<div class="jm jm-sch"><div class="sc-bar"><span class="nav"><i>‹</i><b>2026년 12월 09일 수요일</b><i>›</i></span><span class="sp"></span><span class="tg on">온라인 예약<em>2</em><i></i></span><span class="tg">접수현황<i></i></span></div>
<div class="sc-body"><div class="rs-grid sc-grid">{heads}{rows}{bl}</div><aside class="sc-panel"><div class="sp-h"><b>온라인 예약</b><span>승인 대기 2</span></div>{panel}</aside></div></div>"""

def _mh(title, seg=True):
    sg = '<span class="seg"><b>펼쳐보기</b><span>모아보기</span></span>' if seg else ''
    return f'<div class="md-h"><b>{title}</b>{sg}<span class="x">✕</span></div>'

def _fld(l, v, ph=False): return f'<div class="fd"><span class="l">{l}</span><span class="v{" ph" if ph else ""}">{v}</span></div>'

def _chips(label, items, on):
    return f'<div class="cr"><span class="l">{label}</span><span class="cs">' + "".join(f'<i class="c{" on" if x in on else ""}">{x}</i>' for x in items) + '</span></div>'

def jm_counsel():
    body = (f'<div class="fr2">{_fld("상담일자","2026.12.09")}{_fld("고객명","최유진 <em class=F>F</em> · 20260004")}</div>'
      + _chips("상담내용", ["코 성형","쌍꺼풀","눈 재수술","리프팅"], ["코 성형"])
      + _chips("상담결과", ["수술 예약","재상담","보류"], ["수술 예약"])
      + _chips("유입경로", ["네이버","인스타그램","소개","인터넷"], ["네이버"])
      + '<div class="ed"><div class="tb"><i>B</i><i>I</i><i>U</i><i class="w">sans-serif ▾</i><i class="w">14 ▾</i><i>☰</i></div>'
      + '<p>콧대 + 코끝 수술 희망. 실리콘 vs 자가연골 비교 설명, 견적 안내.<br>수술 전 검사 12/18 예약.</p></div>'
      + f'<div class="fr2">{_fld("희망시기","2026.12.18")}{_fld("다음일정","2026.12.18")}</div>')
    ft = '<div class="md-f"><span class="bt">취소</span><span class="bt blue">저장</span><span class="bt dark">저장예약생성</span></div>'
    return f'<div class="jm jm-md">{_mh("상담 등록")}<div class="md-b">{body}</div>{ft}</div>'

def jm_pen():
    tools = ["T","T²","✎","─","□","○","●","⌫","⟲","↶","↷"]
    tb = "".join(f'<i class="{"on" if t=="✎" else ""}">{t}</i>' for t in tools)
    sk = """<svg viewBox="0 0 320 150" fill="none" stroke-linecap="round"><g stroke="#C5CBD3" stroke-width="1.4"><path d="M60 40c20-14 50-18 70-6M190 34c22-12 52-8 70 6"/><path d="M58 70c20-16 52-18 74-2-22 14-54 14-74 2zM188 68c22-16 54-14 74 2-22 12-52 12-74-2z"/><path d="M160 60v40c-6 8-14 10-20 8M160 100c6 8 14 10 20 8"/><path d="M128 128c20 8 44 8 64 0"/></g>
<path d="M58 62c22-18 56-20 78-2" stroke="#F04452" stroke-width="2" stroke-dasharray="4 5"/><path d="M186 60c22-18 56-16 78 2" stroke="#F04452" stroke-width="2" stroke-dasharray="4 5"/>
<path d="M140 52l-10-20M130 32h-18" stroke="#2E8FFF" stroke-width="1.8"/><text x="70" y="28" fill="#2E8FFF" font-size="12">8mm 절개</text></svg>"""
    body = (f'<div class="fr2">{_fld("작성일자","2026.12.09")}{_fld("제목","눈 재수술 디자인")}</div>'
      + f'<div class="pt-tb">{tb}<span class="sw"><i style="background:#191F28"></i><i class="on" style="background:#F04452"></i><i style="background:#2E8FFF"></i></span></div>'
      + f'<div class="pt-cv">{sk}</div><div class="pt-pg"><i class="on">1</i><i>2</i><i>3</i><span>배경 · 눈 디자인 3장</span></div>')
    ft = '<div class="md-f"><span class="bt">취소</span><span class="bt blue">저장</span></div>'
    return f'<div class="jm jm-md">{_mh("펜차트 등록", False)}<div class="md-b">{body}</div>{ft}</div>'

def jm_bill():
    svc = '<div class="cr"><span class="l">서비스유형</span><span class="cs"><b class="grp">수술__눈 재수술</b><i class="c on">상안검 재수술</i><i class="c">수술 후 경과</i><b class="grp">관리</b><i class="c on">붓기 관리</i></span></div>'
    cell = lambda l,v,cls="": f'<span class="k {cls}">{l}</span><span class="n{" ro" if cls=="ro" else ""}">{v}</span>'
    pay = ('<div class="pay"><div class="ph"><b>서비스유형</b><span>✕</span></div><div class="pg">'
      + cell("정상가격","3,100,000원","ro") + cell("부가세","0원","ro") + cell("미수금액","0")
      + cell("카드","2,000,000") + cell("현금","1,100,000") + cell("현영현금","", "red")
      + cell("통장","") + cell("수납금액","3,100,000원","ro") + '</div></div>')
    body = (_fld("수납일자","2026.12.09") + f'<div class="fr2">{_fld("고객명","이서연 <em class=F>F</em>")}{_fld("","20260002 · 1996-05-01",True)}</div>'
      + svc + pay)
    ft = '<div class="md-f"><span class="bt">취소</span><span class="bt blue">저장</span></div>'
    return f'<div class="jm jm-md">{_mh("수납 등록")}<div class="md-b">{body}</div>{ft}</div>'

def jm_msg():
    return """<div class="jm jm-chat"><div class="ch-h"><b>1stCRM의원</b><span>문자</span></div>
<div class="bb"><small>12.17 18:00 · 전날 안내</small>이서연님, 내일(12/18) 오후 2시 수술 전 검사 예약이 있습니다. 금식은 8시간 지켜 주세요.</div>
<div class="bb"><small>수술 후 3일 · 관리 안내</small>붓기는 괜찮으신가요? 냉찜질은 하루 3번 15분씩, 세안은 내일부터 가능해요 🙂</div>
<div class="bb"><small>수술 후 2주 · 재방문 안내</small>경과 확인 내원 시기입니다. 편한 시간을 알려 주시면 예약 도와드릴게요.</div>
<div class="bb me">다음 주 화요일 오전 가능할까요?</div></div>"""

def rs_screen():
    I = {  # 1.6px stroke icons, 24 box
     "cal":'<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4"/>',
     "acc":'<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4M8 14h3M8 17h6"/>',
     "srch":'<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4"/><circle cx="15" cy="16" r="2.4"/>',
     "user":'<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
     "card":'<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h4"/>',
     "chart":'<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4v2h6V4M9 11h6M9 15h4"/>',
     "img":'<rect x="4" y="4" width="16" height="16" rx="2"/><path d="m4 16 5-5 4 4 2-2 5 5"/>',
     "pen":'<path d="M8 4H6a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2h7M9 4v2h6V4"/><path d="m14 19 6-6-2-2-6 6v2z"/>',
     "call":'<path d="M5 4h4l2 5-3 2a11 11 0 0 0 5 5l2-3 5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
     "msg":'<rect x="3" y="6" width="18" height="13" rx="2"/><path d="m3 7 9 6 9-6"/>',
     "stat":'<path d="M4 4v16h16"/><path d="m7 15 4-4 3 3 5-6"/>',
    }
    ic = lambda k: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{I[k]}</svg>'
    menu = [("cal","예약현황",1),("acc","접수현황",0),("srch","예약검색",0),None,("user","고객",0),("card","수납",0),
            ("chart","상담차트",0),("img","사진차트",0),("pen","펜차트",0),None,("call","통화목록",0),("msg","문자검색",0),("stat","통계",0)]
    side = "".join('<i class="sep"></i>' if m is None else f'<span class="mi{" on" if m[2] else ""}">{ic(m[0])}{m[1]}</span>' for m in menu)
    days = [("월",7),("화",8),("수",9),("목",10),("금",11),("토",12),("일",13),("월",14),("화",15),("수",16),("목",17),("금",18),("토",19),("일",20)]
    strip = "".join(f'<span class="d{" sat" if w=="토" else " sun" if w=="일" else ""}{" on" if n==9 else ""}"><small>{w}</small>{n}</span>' for w,n in days)
    times = ["AM 09:00","AM 09:20","AM 09:40","AM 10:00","AM 10:20","AM 10:40","AM 11:00","AM 11:20","AM 11:40","PM 12:00","PM 12:20"]
    # (col, startRow, rows, name, gender, item)
    bk = [(0,0,2,"김지민","F","상담__쌍꺼풀"),(0,3,2,"최유진","F","상담__코 성형"),(0,6,2,"윤지아","F","상담"),
          (1,1,2,"이서연","F","시술__레이저 토닝"),(1,4,3,"정민서","F","수술__눈 재수술"),(1,7,2,"임수아","F","시술__필러"),
          (2,0,3,"박하은","F","시술__리프팅"),(2,4,2,"강도윤","M","시술__보톡스"),(2,7,2,"한예린","F","시술__레이저 토닝"),(0,9,2,"오지훈","M","관리__수술 후 경과")]
    rows = "".join(f'<span class="t" style="grid-row:{r+2}">{t}</span>' for r,t in enumerate(times))
    lines = "".join(f'<i class="ln" style="grid-row:{r+2}"></i>' for r in range(len(times)))
    blocks = "".join(f'<div class="b c{c}" style="grid-column:{c+2};grid-row:{r+2}/span {n}"><b>{nm}<em class="{g}">{g}</em></b><span>[{it}]</span></div>' for c,r,n,nm,g,it in bk)
    heads = "".join(f'<span class="h" style="grid-column:{k+2}">{t}</span>' for k,t in enumerate(["상담실","시술실","피부관리실"]))
    return f'''<div class="rs rise3" aria-label="firstCRM 예약현황 화면 (예시 데이터)">
 <aside class="rs-side"><div class="rs-logo"><img src="{{R}}brand/wordmark-white.svg" alt="firstCRM" width="118" height="28"></div>{side}</aside>
 <div class="rs-main">
  <div class="rs-top"><span class="sel">고객명</span><span class="inp">고객검색</span><span class="bk">검색</span><span class="gap"></span><span class="bt">고객등록</span><span class="bt">예약등록</span><span class="bt">수납등록</span><span class="bt hide-s">상담등록</span><span class="bt hide-s">문자발송</span></div>
  <div class="rs-bar"><span class="nav"><i>‹</i><b>2026년 12월 09일 수요일</b><i>›</i></span><span class="bt">오늘</span><span class="seg"><b>일</b><span>주</span><span>월</span></span><span class="sp"></span><span class="bt hide-s">현황판</span><span class="bk">예약검색</span></div>
  <div class="rs-strip">{strip}</div>
  <div class="rs-grid">{heads}{lines}{rows}{blocks}</div>
 </div>
</div>'''

def hero_shot():
    cols = ["상담실", "시술실", "피부관리실"]
    # (row, col, span, name, item, state)  state: done / in / wait / now
    bk = [(0,0,1,"김지민","쌍꺼풀 상담","done"),(0,1,2,"이서연","눈 재수술","in"),(0,2,1,"박하은","리프팅","done"),
          (1,0,1,"최유진","코 성형 상담","now"),(1,2,1,"강도윤","보톡스","in"),
          (2,0,1,"윤지아","재상담","wait"),(2,2,1,"한예린","레이저 토닝","wait"),
          (3,0,1,"오지훈","수술 후 경과","wait"),(3,1,1,"임수아","필러","wait")]
    lab = {"done":"완료","in":"시술 중","wait":"예약","now":"상담 중"}
    times = ["10:00","11:00","12:00","13:00"]
    taken = {(r+i,c) for r,c,sp,*_ in bk for i in range(sp)}
    cells = ""
    for r,t in enumerate(times):
        cells += f'<span class="tm" style="grid-row:{r+2}">{t}</span>'
    for r,c,sp,nm,it,st in bk:
        cells += f'<div class="bk {st}" style="grid-row:{r+2}/span {sp};grid-column:{c+2}"><b>{nm}</b><span>{it}</span><em>{lab[st]}</em></div>'
    for r in range(4):
        for c in range(3):
            if (r,c) not in taken:
                cells += f'<div class="bk empty" style="grid-row:{r+2};grid-column:{c+2}"></div>'
    head = "".join(f'<span class="ch" style="grid-column:{i+2}">{c}</span>' for i,c in enumerate(cols))
    return f'''<section class="hero5">
 <div class="wrap h4copy">
  <div class="h-id rise1"><i></i>성형외과 · 피부과 전용 클라우드 CRM</div>
  <h1 class="slogan"><span class="ln"><span>하나로 모으고,</span></span><span class="ln"><span>다음 관계로 잇다<i class="pt"></i></span></span></h1>
  <p class="h4lede rise2"><b>예약 · 상담 · 차트 · 수납 · 문자</b>를 하나로 모은 병원 CRM. <br>첫 문의부터 재방문까지, 고객과 병원의 관계를 한 흐름으로 잇습니다.</p>
  <div class="cta rise3"><a class="btn btn-navy" href="{{R}}demo.html">시연 신청 {ARR}</a><a class="btn btn-line" href="{{R}}product/front.html">제품 둘러보기</a></div>
 </div>
 <div class="wrap">{rs_screen()}</div>
</section>'''

def home():
    journey = [("01","전화","받기 전에 누구인지, 지난 상담이 무엇이었는지 봅니다.","전화 · CTI","cti"),
               ("02","예약","네이버 · 카카오 온라인 예약도 전화 예약과 한 달력에서.","예약 · 접수","reservation"),
               ("03","접수 · 상담","내원하면 접수현황에 뜨고, 상담 기록은 차트로.","차트","chart"),
               ("04","시술 · 기록","펜차트 · 사진차트 · 동의서를 태블릿에서.","차트","chart"),
               ("05","수납","시술 항목 그대로 수납과 처방까지.","수납 · 처방","billing"),
               ("06","다음 방문","전날 안내, 시술 후 관리법, 재방문 시기까지 문자로 이어갑니다.","문자","message")]
    MINI = [jm_cti, jm_resv, jm_counsel, jm_pen, jm_bill, jm_msg]
    jl = "".join(f'<li class="js"><i class="dot"></i><div class="n">{n}</div><h3>{t}</h3><p>{d}</p>{MINI[k]()}<a class="where" href="{{R}}product/{OLD_PARENT.get(s, s)}.html">{w} {ARR}</a></li>' for k,(n,t,d,w,s) in enumerate(journey))
    roles = "".join(f'<a href="{{R}}roles/{s}.html"><span class="num">0{i+1}</span><h3>{n}</h3><p>{d}</p><span class="go">자세히 {ARR}</span></a>' for i,(s,n,d) in enumerate(ROLES))
    body = f'''
{hero_shot()}
<section class="sec dark on-dark">
 <div class="wrap">
  <div class="head rv"><div class="kicker">믿고 맡길 수 있게</div><h2 class="h2">2012년부터,<br>상담실 옆에서 만들었습니다.</h2></div>
  <div class="proof rv"><div><b>2012</b><span>성형 · 피부과 CRM 시작</span></div><div><b>300+</b><span>누적 도입 병원</span></div><div><b>월 20만원</b><span>단일 요금 · 가입비 없음</span></div><div><b>MS Azure</b><span>클라우드 보관 · 권한별 열람</span></div></div>
 </div>
</section>
<section class="sec jv-sec">
 <div class="wrap jv">
  <div class="jv-head"><div class="kicker">상담실의 하루</div><h2 class="h2">흩어진 업무를<br>하나의 흐름으로.</h2>
  <p class="lede">전화, 예약, 상담, 시술, 수납, 다음 안내. 단계가 바뀌어도, 담당자가 바뀌어도 고객의 이야기는 이어집니다.</p>
  <div class="jv-count"><b class="cur">01</b><span>/ 06</span></div></div>
  <ol class="jv-list"><i class="rail"></i><i class="rail-fill"></i>{jl}</ol>
 </div>
</section>

{DB_LEAD}
{CLAIM_LEAD}
{AI_LEAD}
<section class="sec ai-sec" id="ai">
 <div class="wrap">
  <div class="head rv"><div class="kicker">AI · 2027년 1월 중순 적용 예정</div><span class="soon">2027년 1월 중순 적용 예정</span><div class="ai-hrow"><h2 class="h2">1년 365일, 24시간<br>AI가 상담합니다.</h2><a class="btn btn-line btn-sm ai-vid" href="https://www.youtube.com/shorts/HJnUVubNYdg" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l12.5-7.5z"/></svg>소개 영상 보기</a></div><p class="lede">AI가 멈추지 않고 콘텐츠를 만들어 사람들을 모으고, 바쁜 진료 시간에도, 모두 퇴근한 밤과 주말에도 상담 AI가 신규 환자를 받습니다.<br class="pcbr"> 받은 상담 내역과 예약 일정은 바로 firstCRM에 들어옵니다.</p></div>
  <div class="ai-cards ai-bento rv">
   <div class="ai-col">
   <a class="ai-c k1" href="/studio/"><div class="ai-g studio-examples"><div class="examples-top"><b>1stSTUDIO 콘텐츠 예시</b><span>인스타그램 · 블로그 · 릴스</span></div><div class="ex-mq"><div class="ex-tr"><figure><div class="ex-art"><img src="{{R}}shots/ct/c01.jpg" alt="AI가 만든 병원 콘텐츠 예시 · 병원 소개" loading="lazy" width="300" height="375"></div><figcaption>병원 소개</figcaption></figure><figure><div class="ex-art"><img src="{{R}}shots/ct/c02.jpg" alt="AI가 만든 병원 콘텐츠 예시 · 시술 정보" loading="lazy" width="300" height="375"></div><figcaption>시술 정보</figcaption></figure><figure><div class="ex-art"><img src="{{R}}shots/ct/c03.jpg" alt="AI가 만든 병원 콘텐츠 예시 · 자주 묻는 질문" loading="lazy" width="300" height="375"></div><figcaption>자주 묻는 질문</figcaption></figure><figure><div class="ex-art"><img src="{{R}}shots/ct/c04.jpg" alt="AI가 만든 병원 콘텐츠 예시 · 상담 전 체크" loading="lazy" width="300" height="375"></div><figcaption>상담 전 체크</figcaption></figure><figure><div class="ex-art"><img src="{{R}}shots/ct/c05.jpg" alt="AI가 만든 병원 콘텐츠 예시 · 시즌 인사" loading="lazy" width="300" height="375"></div><figcaption>시즌 인사</figcaption></figure><figure><div class="ex-art"><img src="{{R}}shots/ct/c06.jpg" alt="AI가 만든 병원 콘텐츠 예시 · 시술 정보" loading="lazy" width="300" height="375"></div><figcaption>시술 정보</figcaption></figure><figure><div class="ex-art"><img src="{{R}}shots/ct/c07.jpg" alt="AI가 만든 병원 콘텐츠 예시 · 외국어 · 영어" loading="lazy" width="300" height="375"></div><figcaption>외국어 · 영어</figcaption></figure><figure><div class="ex-art"><img src="{{R}}shots/ct/c08.jpg" alt="AI가 만든 병원 콘텐츠 예시 · 분위기 키워드" loading="lazy" width="300" height="375"></div><figcaption>분위기 키워드</figcaption></figure><figure><div class="ex-art"><img src="{{R}}shots/ct/c09.jpg" alt="AI가 만든 병원 콘텐츠 예시 · 자주 묻는 질문" loading="lazy" width="300" height="375"></div><figcaption>자주 묻는 질문</figcaption></figure><figure><div class="ex-art"><img src="{{R}}shots/ct/c10.jpg" alt="AI가 만든 병원 콘텐츠 예시 · 시즌 이벤트" loading="lazy" width="300" height="375"></div><figcaption>시즌 이벤트</figcaption></figure><figure><div class="ex-art"><img src="{{R}}shots/ct/c11.jpg" alt="AI가 만든 병원 콘텐츠 예시 · 외국어 · 일본어" loading="lazy" width="300" height="375"></div><figcaption>외국어 · 일본어</figcaption></figure><figure><div class="ex-art"><img src="{{R}}shots/ct/c12.jpg" alt="AI가 만든 병원 콘텐츠 예시 · 원장 노트" loading="lazy" width="300" height="375"></div><figcaption>원장 노트</figcaption></figure><figure><div class="ex-art"><img src="{{R}}shots/ct/c13.jpg" alt="AI가 만든 병원 콘텐츠 예시 · 상담 전 준비" loading="lazy" width="300" height="375"></div><figcaption>상담 전 준비</figcaption></figure><figure><div class="ex-art"><img src="{{R}}shots/ct/c14.jpg" alt="AI가 만든 병원 콘텐츠 예시 · 릴스 표지" loading="lazy" width="300" height="375"></div><figcaption>릴스 표지</figcaption></figure><figure aria-hidden="true"><div class="ex-art"><img src="{{R}}shots/ct/c01.jpg" alt="" loading="lazy" width="300" height="375"></div><figcaption>병원 소개</figcaption></figure><figure aria-hidden="true"><div class="ex-art"><img src="{{R}}shots/ct/c02.jpg" alt="" loading="lazy" width="300" height="375"></div><figcaption>시술 정보</figcaption></figure><figure aria-hidden="true"><div class="ex-art"><img src="{{R}}shots/ct/c03.jpg" alt="" loading="lazy" width="300" height="375"></div><figcaption>자주 묻는 질문</figcaption></figure><figure aria-hidden="true"><div class="ex-art"><img src="{{R}}shots/ct/c04.jpg" alt="" loading="lazy" width="300" height="375"></div><figcaption>상담 전 체크</figcaption></figure><figure aria-hidden="true"><div class="ex-art"><img src="{{R}}shots/ct/c05.jpg" alt="" loading="lazy" width="300" height="375"></div><figcaption>시즌 인사</figcaption></figure><figure aria-hidden="true"><div class="ex-art"><img src="{{R}}shots/ct/c06.jpg" alt="" loading="lazy" width="300" height="375"></div><figcaption>시술 정보</figcaption></figure><figure aria-hidden="true"><div class="ex-art"><img src="{{R}}shots/ct/c07.jpg" alt="" loading="lazy" width="300" height="375"></div><figcaption>외국어 · 영어</figcaption></figure><figure aria-hidden="true"><div class="ex-art"><img src="{{R}}shots/ct/c08.jpg" alt="" loading="lazy" width="300" height="375"></div><figcaption>분위기 키워드</figcaption></figure><figure aria-hidden="true"><div class="ex-art"><img src="{{R}}shots/ct/c09.jpg" alt="" loading="lazy" width="300" height="375"></div><figcaption>자주 묻는 질문</figcaption></figure><figure aria-hidden="true"><div class="ex-art"><img src="{{R}}shots/ct/c10.jpg" alt="" loading="lazy" width="300" height="375"></div><figcaption>시즌 이벤트</figcaption></figure><figure aria-hidden="true"><div class="ex-art"><img src="{{R}}shots/ct/c11.jpg" alt="" loading="lazy" width="300" height="375"></div><figcaption>외국어 · 일본어</figcaption></figure><figure aria-hidden="true"><div class="ex-art"><img src="{{R}}shots/ct/c12.jpg" alt="" loading="lazy" width="300" height="375"></div><figcaption>원장 노트</figcaption></figure><figure aria-hidden="true"><div class="ex-art"><img src="{{R}}shots/ct/c13.jpg" alt="" loading="lazy" width="300" height="375"></div><figcaption>상담 전 준비</figcaption></figure><figure aria-hidden="true"><div class="ex-art"><img src="{{R}}shots/ct/c14.jpg" alt="" loading="lazy" width="300" height="375"></div><figcaption>릴스 표지</figcaption></figure></div></div></div><span class="tag">콘텐츠</span><h3>AI가 멈추지 않는 콘텐츠로<br>사람들을 모읍니다.</h3>
    <ul><li>콘텐츠 자동 생성 및 운영</li><li>의료광고 주의 표현 표시</li><li>인스타그램 · 블로그 예약 게시</li></ul><span class="go">1stSTUDIO에서 자세히 {ARR}</span></a>
   <a class="ai-c k3" href="/studio/"><div class="ai-g rb" role="img" aria-label="홈페이지에서 예약하면 firstCRM 예약표에 바로 들어가는 예시">
<div class="rb-ph"><div class="rw-bar"><i></i><i></i><i></i><span>○○성형외과 홈페이지</span></div><div class="rw-pg"><div class="rw-hero"><u></u><u></u><u class="s"></u><em>상담 예약</em></div><div class="rw-pop"><div class="rp-top"><small>BOOKING</small><b>예약하기</b></div><div class="rp-b"><p><b>바로확정</b> 예약하는 순간 병원 예약표에 바로 잡혀요</p>
<div class="rp-c"><b>대표원장 1:1 상담</b><span>처음 오시는 분 · 약 30분</span></div><div class="rp-t"><span>09:30</span><span class="pick">10:00</span><span>10:30</span><span>11:00</span></div><span class="rp-go">예약 확정</span></div></div></div></div>
<div class="rb-crm"><div class="rc-top"><b>예약현황</b><span>12/13(토)</span><em>홈페이지 예약 1건</em></div>
<div class="rc-g"><span>09:30</span><i class="g">이○○ · 내원</i><i class="b">박○○ · 시술중</i>
<span>10:00</span><i class="slot"><i class="n">김○○ · 1:1 상담<small>홈페이지 · 바로확정</small></i></i><i></i>
<span>10:30</span><i></i><i class="b">최○○ · 대기</i>
<span>11:00</span><i class="g">정○○ · 예약</i><i></i></div></div>
</div><span class="tag">바로 예약</span><h3>상담 내용과 예약이<br>CRM에 알아서 들어옵니다.</h3>
    <ul><li>원하는 원장 · 시간을 골라 바로 확정</li><li>상담 내용 그대로 차트에 등록</li><li>firstCRM 예약현황에 그대로 등록</li><li>옮겨 적거나 다시 전화할 일 없이</li><li>예약 전날 안내 문자로 이어집니다</li></ul><span class="go">1stSTUDIO에서 자세히 {ARR}</span></a>
   </div>
   <div class="ai-col">
   <a class="ai-c k2" href="/studio/"><div class="ai-g bot chat-demo" aria-label="한국어 상담과 예약, 영어 및 일본어 상담 예시">
<div class="chat-top"><span>앤서미 · 24시간 상담</span><span class="chat-language">한국어</span></div>
<div class="chat-scene"><span class="tm">기본 상담 → 예약</span><p class="q">쌍꺼풀 상담을 예약하고 싶어요.</p><div class="a"><i class="av">A</i><p>토요일 오전 10시 상담 가능해요.<br>이 시간으로 신청해 드릴까요?</p></div><p class="q follow">네, 좋아요!</p><span class="ok">✓ 토요일 10:00 · 예약 신청 접수</span></div>
<div class="chat-progress"><span class="active"></span><span></span><span></span><small>상담 예시</small></div></div><span class="tag">상담 문의</span><h3>밤에도 주말에도,<br>AI가 문의에 바로 답합니다.</h3>
    <ul><li>CRM · 홈페이지에 연동된 정보로 정확한 상담</li><li>외국어 질문엔 같은 언어로</li><li>부작용 · 진단 질문은 실장님께 넘기기</li><li>문의는 상담 신청으로 남깁니다</li></ul><span class="go">1stSTUDIO에서 자세히 {ARR}</span></a>
   <a class="ai-c k4" href="{{R}}product/marketing.html"><div class="ai-g jr" role="img" aria-label="고객 여정에서 가장 많이 새는 구간을 찾아 문자 초안으로 잇는 예시">{jm_jr_mini()}</div><span class="tag">문자 · AI 고객관리 <em class="beta">BETA</em></span><h3>다시 오지 않는 고객,<br>어디서 놓쳤는지 찾아 줍니다.</h3>
    <ul><li>비슷한 병원보다 낮은 구간을 순위로</li><li>그 고객에게 보낼 문자 초안을 AI가 작성</li><li>받은 뒤 30일 안 예약 · 내원까지 집계</li></ul><span class="go">문자 기능 자세히 {ARR}</span></a>
   </div>
  </div>
 </div>
</section>

{SMS_LEAD}
<section class="sec ai-sec ai-qsec">
 <div class="wrap">
  <div class="ai-quote aq-vid rv"><div class="aq-v"><iframe src="https://www.youtube-nocookie.com/embed/XflJlKHI6Ac?rel=0&playsinline=1" title="AI를 CRM 안에 넣는 이유 소개 영상" loading="lazy" allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen></iframe></div><div class="aq-r"><div class="aq-t"><b>AI를 CRM 옆에 붙이지 않고,<br>CRM 안에 넣습니다.</b><p>이름과 전화번호는 빼고, 꼭 필요한 내용만 AI에 전하도록 만들고 있습니다.</p><span class="by">1stCRM, AI powered by Cofoundary</span></div><div class="aq-b"><a class="btn aq-w" href="{{R}}demo.html">시연에서 먼저 보기</a><a class="btn btn-blue" href="/studio/">1stSTUDIO에서 AI 연동하기 {ARR}</a></div></div></div>
 </div>
</section>

<section class="sec cofoundary-sec" id="cofoundary"><canvas class="cf-ring" aria-hidden="true"></canvas><div class="wrap">
<div class="cf-top rv"><span class="cf-label">AI PARTNER / COFOUNDARY</span><h2 class="cf-h">병원을 아는 CRM과<br>AI를 만드는 기술이 만났습니다.</h2><p class="cf-lede">AI 전환(AX) 전문 회사 Cofoundary가 firstCRM의 AI를 함께 만듭니다.</p><a class="cf-link" href="https://www.cofoundary.com" target="_blank" rel="noopener">Cofoundary 알아보기 ↗</a></div>
<div class="cf-grid rv">
<article><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v6c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12v6c0 1.7 3.1 3 7 3s7-1.3 7-3v-6"/></svg><h3>병원 현장과 데이터</h3><p>2012년부터 쌓은 상담실 흐름</p></article>
<article><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M7.5 8 11 16M16.5 8 13 16M8.5 6h7"/></svg><h3>AI 설계와 개발</h3><p>설계부터 운영 · 검증까지</p></article>
<article><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3 20 7.5v9L12 21l-8-4.5v-9z"/><path d="m4 7.5 8 4.5 8-4.5M12 12v9"/></svg><h3>CRM 안에서 일하는 AI</h3><p>고객 정보에 이어지는 AI</p></article>
</div>
</div></section>
<section class="sec roles-sec">
 <div class="wrap">
  <div class="head rv"><div class="kicker">직무별</div><h2 class="h2">같은 화면,<br>각자에게 필요한 것.</h2></div>
  <div class="roles rv">{roles}</div>
 </div>
</section>

<section class="sec tight final-sec">
 <div class="wrap">
  <div class="final-inner" style="display:flex;justify-content:space-between;align-items:flex-end;gap:40px;flex-wrap:wrap" >
   <div><h2 class="h1">우리 병원 상담실에서<br>직접 확인하세요<span class="dot">.</span></h2><p class="lede">병원 환경을 듣고, 실제 화면으로 보여 드립니다.</p></div>
   <div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-navy" href="{{R}}demo.html">시연 신청 {ARR}</a><a class="btn btn-line" href="tel:{TEL.replace('-','')}">{TEL}</a></div>
  </div>
  <div class="studio" style="margin-top:80px"><p><b>병원 홈페이지 제작은 1stSTUDIO에서.</b> firstCRM 차트와 이어지는 병원 홈페이지를 만듭니다.</p><a class="link" href="/studio/">1stSTUDIO {ARR}</a></div>
 </div>
</section>'''
    # 12/14 옛 워드프레스 짧은 주소(enablesoft.co.kr/?p=6315) → 옮긴 새 글. 옛 첫 화면이 하던 일 그대로(없는 번호는 옛 /manual/<번호>/ 로)
    pmap = {m.group(1): f"news/{p['slug']}.html" for p in NPOSTS if (m := _re.search(r"enablesoft\.co\.kr/(?:manual|archive)/(\d+)/", p["src"]))}
    body = ('<script>(function(){var m=location.search.match(/[?&]p=(\\d+)/);if(!m)return;var M=' + _json.dumps(pmap, separators=(",", ":"))
            + ';location.replace(M[m[1]]?"/"+M[m[1]]:"/manual/"+m[1]+"/")})()</script>' + body)
    page("index.html", "firstCRM — 성형외과 · 피부과 상담실을 위한 클라우드 CRM",
         "전화, 예약, 상담, 차트, 수납, 문자까지. 성형외과 · 피부과 상담실의 하루를 한 화면에 모으는 클라우드 CRM.", "home", body)

# ---------------------------------------------------------------- product pages
PDATA = {
 "cti": dict(title="전화가 오면,<br>고객이 먼저 보입니다", lede="전화가 울리는 순간 고객 정보, 지난 상담, 다음 예약이 뜹니다. 묻고 찾는 시간 대신 상담에 집중하세요.", mock=m_call,
   before=["성함부터 묻고 차트를 찾는다","통화 내용은 메모지에 적었다가 옮겨 적는다","놓친 전화가 누구였는지 모른다"],
   after=["받기 전에 고객과 지난 상담이 보인다","통화 메모가 그 고객 기록에 바로 남는다","통화목록에서 놓친 전화를 다시 확인한다"],
   specs=[("수신 팝업","전화가 오면 고객 정보 · 최근 상담 · 다음 예약을 표시합니다."),("신규 고객 등록","처음 거는 번호는 그 자리에서 고객으로 등록합니다."),("통화목록","수신 · 발신 · 부재중 통화를 날짜별로 확인합니다."),("통화 메모","통화 중 남긴 메모가 고객 기록에 연결됩니다."),("통화 녹취","상담 통화를 고객 기록에서 다시 들을 수 있습니다. <span class=todo>범위 확인</span>"),("바로 예약","통화 중 예약 등록, 끝나면 안내 문자까지.")]),
 "reservation": dict(title="예약은 한 달력에,<br>접수는 한눈에", lede="전화 · 네이버 · 카카오 예약이 한 화면에 모입니다. 내원하면 접수현황에서 대기와 진행을 확인합니다.", mock=m_app,
   before=["예약 경로마다 따로 확인한다","변경 · 취소를 놓쳐 빈 시간이 생긴다","지금 누가 대기 중인지 물어봐야 안다"],
   after=["모든 예약이 한 달력에 모인다","변경 내역이 예약에 남는다","접수현황에서 대기 · 진행이 보인다"],
   specs=[("예약현황","상담실 · 시술실별로 하루 예약을 한 화면에서 봅니다."),("접수현황","내원 · 대기 · 진행 · 완료 상태를 실시간으로 확인합니다."),("예약검색","기간 · 고객 · 담당자로 예약을 찾습니다."),("외부 예약 연동","네이버 · 카카오 예약을 함께 관리합니다."),("예약 변경 기록","언제 누가 바꿨는지 남습니다."),("예약 안내 문자","확정 · 변경 안내를 예약에서 바로 보냅니다.")]),
 "chart": dict(title="상담부터 시술 기록까지,<br>차트 다섯 개가 하나로", lede="상담차트, 펜차트, 사진차트, 텍스트차트, 관리차트. 고객 한 명 아래에 모든 기록이 모입니다.", mock=m_pen,
   before=["종이 차트와 사진 폴더가 따로 있다","동의서는 스캔해서 보관한다","전후 사진을 찾아 비교하기 어렵다"],
   after=["태블릿에 그린 그대로 차트가 된다","동의서 서명이 차트에 바로 남는다","시술 전후 사진을 나란히 비교한다"],
   specs=[("상담차트","상담 내용 · 견적 · 관심 시술을 기록합니다."),("펜차트","태블릿에 직접 그리고 씁니다. 손글씨 그대로."),("사진차트","시술 사진을 고객별로 보관하고 전후를 비교합니다."),("텍스트차트","경과와 메모를 글로 남깁니다."),("관리차트","피부관리 회차와 내용을 기록합니다."),("동의서 · 출력","서명을 받고, 네모닉 프린터로 메모를 출력합니다.")]),
 "billing": dict(title="시술 항목 그대로,<br>수납과 처방까지", lede="상담에서 정한 항목이 수납으로 이어집니다. 처방전 발행과 DUR 확인도 같은 흐름에서.", mock=m_bill,
   before=["견적과 수납을 다시 입력한다","결제 수단이 섞이면 정산이 복잡하다","처방은 다른 프로그램에서 한다"],
   after=["상담 항목이 수납으로 이어진다","카드 · 현금 분할 수납을 기록한다","처방전 · DUR을 같은 화면에서"],
   specs=[("수납","시술 · 검사 · 관리 항목별로 수납합니다."),("분할 결제","카드 · 현금 등 결제 수단을 나눠 기록합니다."),("처방전","처방전을 발행하고 의약품을 관리합니다."),("DUR 확인","처방 시 DUR 확인을 지원합니다."),("수납 내역","고객별 · 기간별 수납 내역을 확인합니다."),("권한 제한","매출 정보는 권한 있는 계정만 봅니다.")]),
 "message": dict(title="예약 안내부터<br>다음 방문 안내까지", lede="예약 확정, 변경, 시술 후 경과 확인, 재방문 안내. 고객 기록에서 바로 문자를 보냅니다.", mock=m_phone,
   before=["예약 안내를 하나하나 보낸다","시술 후 연락할 고객을 놓친다","수신거부 고객을 따로 관리한다"],
   after=["예약에서 안내 문자를 바로 보낸다","다음 방문 시점에 맞춰 안내한다","수신거부 번호가 자동으로 제외된다"],
   specs=[("예약 안내","확정 · 변경 · 전날 안내를 보냅니다."),("경과 · 재방문 안내","시술 후 시점에 맞춰 안내합니다."),("문자검색","보낸 문자를 고객 · 기간으로 찾습니다."),("문자설정","병원 문구와 발신 번호를 설정합니다."),("수신거부 관리","수신거부 번호는 발송에서 빠집니다."),("발송 비용","발송 건당 실비입니다.")]),
 "stats": dict(title="병원 흐름을<br>숫자로 확인합니다", lede="상담, 예약, 내원, 통화. 감이 아니라 기록으로 병원 흐름을 봅니다.", mock=m_stats,
   before=["월말에 엑셀로 집계한다","상담이 예약으로 얼마나 이어졌는지 모른다","통화가 몰리는 시간을 감으로 안다"],
   after=["통계 화면에서 바로 본다","상담 → 예약 흐름을 확인한다","통화목록으로 시간대를 확인한다"],
   specs=[("통계","기간별 상담 · 예약 · 내원 · 수납을 봅니다."),("통화목록","통화 기록을 날짜 · 담당자별로 확인합니다."),("신규 · 재방문","신규와 재방문 고객을 나눠 봅니다."),("담당자별","상담실장별 상담 · 예약을 확인합니다."),("권한별 열람","경영 지표는 권한 있는 계정만."),("내려받기","필요한 자료를 파일로 받습니다. <span class=todo>확인</span>")]),
}

def product_page(i, s, name):
    d = PDATA[s]
    sub = "".join(f'<a href="{{R}}product/{k}.html"{" aria-current=page" if k==s else ""}>{n}</a>' for k,n,_,_ in PRODUCTS)
    prev = PRODUCTS[i-1]; nxt = PRODUCTS[(i+1) % len(PRODUCTS)]
    specs = "".join(f'<div><b>{a}</b><p>{b}</p></div>' for a,b in d["specs"])
    rel = [r for r in ROLES][:2] if s in ("cti","chart","reservation") else ROLES[:1]
    body = f'''
<section class="phero"><div class="wrap"><div class="row" style="align-items:center">
 <div class="txt rise"><div class="crumbs"><a href="{{R}}product/front.html">주요 기능</a><span>/</span><span>{name}</span></div>
  <h1 class="h1">{d["title"]}<span class="dot">.</span></h1><p class="lede">{d["lede"]}</p>
  <div class="cta"><a class="btn btn-navy" href="{{R}}demo.html">시연 신청 {ARR}</a></div></div>
 <div class="rv">{d["mock"]()}</div></div></div></section>
<section class="sec"><div class="wrap">
 <div class="head rv"><div class="kicker">무엇이 달라지나요</div><h2 class="h2">상담실에서 매일 겪던 일.</h2></div>
 <div class="pa rv"><div class="before"><h3>지금까지</h3><ul>{"".join(f"<li>{x}</li>" for x in d["before"])}</ul></div><div class="after"><h3>firstCRM에서는</h3><ul>{"".join(f"<li>{x}</li>" for x in d["after"])}</ul></div></div>
</div></section>
<section class="sec paper"><div class="wrap">
 <div class="head rv"><div class="kicker">세부 기능</div><h2 class="h2">{name}에 들어 있는 것.</h2></div>
 <div class="specs rv">{specs}</div>
</div></section>
<section class="sec tight"><div class="wrap">
 <div class="pager"><a href="{{R}}product/{prev[0]}.html"><span>← 이전</span><b>{prev[1]}</b></a><a href="{{R}}product/{nxt[0]}.html"><span>다음 →</span><b>{nxt[1]}</b></a></div>
</div></section>
{cta_band()}'''
    page(f"product/{s}.html", f"{name.replace(' · ',' ')} — firstCRM", d["lede"], "product", body)

def cta_band():
    return f'''<section class="sec tight dark on-dark"><div class="wrap" style="display:flex;justify-content:space-between;align-items:flex-end;gap:40px;flex-wrap:wrap">
<div><h2 class="h2">우리 병원 환경에서<br>직접 보세요<span class="dot">.</span></h2><p class="lede">시연에서 쓰고 있는 전화 · 예약 환경에 맞는지 함께 확인합니다.</p></div>
<div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-blue" href="{{R}}demo.html">시연 신청 {ARR}</a><a class="btn btn-line" href="tel:{TEL.replace('-','')}">{TEL}</a></div></div></section>'''



# ---------------------------------------------------------------- AI 고객관리 β 소개용 화면 (curation 코드의 문구·구성 기준 · 숫자는 예시)
def jm_todo():
    rows = [("1","상담 후 결정을 미루고 있는 분","121명","최근 180일 · 상담 후 미예약","hot"),
            ("2","한동안 방문하지 않은 분","319명","마지막 방문 120일~1년",""),
            ("3","수술 예약 후 다시 잡지 않은 분","5명","예약 취소 후 미방문","")]
    li = "".join(f'<li class="{c}"><i class="rk">{r}</i><div><b>{t}</b><span>{d}</span></div><em>{n}</em><span class="go">캠페인 만들기 ›</span></li>' for r,t,n,d,c in rows)
    return f'<div class="jm cu-todo"><div class="ct-h"><b>먼저 챙길 고객</b><span>우선순위에 맞춰 제안해요</span></div><ol>{li}</ol><div class="ct-f">분석만으로 문자가 발송되지는 않아요</div></div>'

def jm_camp():
    return """<div class="jm cu-camp"><div class="cc-h"><b>AI와 대화로 새 캠페인</b><em class="beta">BETA</em></div>
<div class="cc-b"><div class="me">상담 후 결정을 미루는 분께 안내 문자를 보내고 싶어요</div>
<div class="ai"><div class="tg">대상</div><p><b>상담 후 미예약 · 최근 180일</b> · 광고 문자 받기에 동의한 분 <b>121명</b></p>
<div class="tg">AI 문구 초안</div><div class="ab"><div><i>A</i>상담 후 궁금한 점이 있으셨나요? 편하실 때 다시 안내해드릴게요.</div><div><i>B</i>지난 상담 내용 기억하고 있어요. 일정이 정해지면 편하게 연락 주세요.</div></div>
<ul class="ck"><li>금칙어 검사 통과</li><li>080 수신거부 · 비동의 고객 자동 제외</li><li>밤 · 쉬는 날 빼고 나눠 보내기</li></ul></div></div>
<div class="cc-f"><span class="bt">고치기</span><span class="bt blue">승인하고 보내기</span></div></div>"""

def jm_auto():
    return """<div class="jm cu-auto"><div class="ca-h"><b>자동 문자</b><span class="sw on"><i></i>켜짐</span></div>
<div class="ca-r"><span class="k">언제</span><b>근무 시간 밖에 걸려 온 전화를 못 받으면</b></div>
<div class="ca-r"><span class="k">보내는 때</span><b>다음 근무 시작(10시)</b></div>
<div class="ca-r"><span class="k">한도</span><b>같은 분께는 7일에 한 번만</b></div>
<div class="ca-msg"><small>보낼 문구</small>어젯밤 전화 주셨는데 받지 못했어요. 편하신 시간에 다시 연락드릴게요.</div>
<div class="ca-f">켠 지 <b>12일</b> · 일이 생기면 정한 때에 보내요</div></div>"""

def jm_result():
    st = [("발송","문자","121"),("반응","전화","18"),("변화","예약 · 내원","9")]
    fl = '<i class="ar">›</i>'.join(f'<div><span>{a}</span><b>{b}</b><em>{n}<small>명</small></em></div>' for a,b,n in st)
    return f"""<div class="jm cu-res"><div class="cr-h"><b>상담 후 미예약 안내</b><span class="tg">7일 집계 완료</span></div>
<div class="cr-flow">{fl}</div>
<div class="cr-ab"><div class="cr-t">A · B 중 어느 쪽 반응이 많아요?</div>
<div class="row"><i>A</i><div class="bar"><u style="width:62%"></u></div><b>11명</b></div>
<div class="row"><i>B</i><div class="bar"><u style="width:38%"></u></div><b>7명</b></div></div>
<div class="cr-f">발송 이후 전화와 예약 · 내원 기록을 한곳에서 확인해요</div></div>"""


# ---------------------------------------------------------------- AI 고객관리 4단계(현황 → 이탈 구간 → 세팅 추천 → 결과) · 실제 화면 구성 기준 · 숫자는 예시 (12/09)
J_ST = [("문의 전화",78,"w"),("상담",132,"n"),("예약",12,"n"),("시술·수술",6,"n"),("경과 관리",19,"n"),("재방문",284,"r")]
def ai_bars(sel=5, h=118):
    mx = max(n for _,n,_ in J_ST); out=[]
    for i,(t,n,c) in enumerate(J_ST):
        px = max(6, round(n/mx*h))
        tag = '<em class="fst">먼저</em>' if t=="시술·수술" else ''
        out.append(f'<div class="jb {c}{" on" if i==sel else ""}"><div class="jbv"><span class="jbn">{n}명</span><i style="height:{px}px"></i></div><b>{t}{tag}</b></div>')
    return '<div class="jbars">' + "".join(out) + '</div>'
AI_LEG = '<span class="leg"><i class="g"></i>정상·양호<i class="w"></i>주의<i class="r"></i>위험 신호<i class="n"></i>판단 보류</span>'
def jm_journey():
    return f"""<div class="jm ai-jr"><div class="aj-h"><div><b>고객 여정</b><span>구간을 고르면 지금 상태와 문자 운영 현황이 보여요</span></div>{AI_LEG}</div>
{ai_bars()}
<div class="aj-d"><div class="aj-dt"><b>재방문</b><span>284명 · 마지막 방문 90일~1년 · 앞으로 예약 없음</span></div>
<div class="aj-g"><div class="aj-c"><div class="k">지금과 목표 <em>위험 신호</em></div>
<div class="kv"><span>지금 우리 병원</span><b class="r">18%</b></div><div class="tr"><u class="r" style="width:72%"></u></div>
<div class="kv"><span>목표 · 비슷한 병원 중간</span><b>8%</b></div><div class="tr"><u style="width:32%"></u></div></div>
<div class="aj-c gr"><div class="k">설정된 문자 <span>0개</span></div><p><b>이 구간에 가는 문자가 없어요</b>1~2년 안 온 분도 150명 더 있어요</p></div></div></div></div>"""
def jm_diag():
    rows = [("문의 전화","지켜볼 것","n","저녁 시간대 부재 뒤 연락이 닿지 않은 분이 남아 있어요"),
            ("상담","문자 가는 중","g","상담 뒤 결정을 미룬 분이 많고, 스스로 돌아오는 분은 적어요"),
            ("예약","문자 가는 중","g","첫 예약을 취소한 신환은 3명 중 1명 넘게 끝내 오지 않아요"),
            ("시술·수술","먼저 채울 자리","R","다시 잡지 않은 분은 적지만 매출 영향이 큰 자리예요"),
            ("경과 관리","문자 없음","r","경과 예약 없이 가신 분 절반 넘게 120일 안에 오지 않아요"),
            ("재방문","나쁨","w","오래 안 온 구환 비율이 비슷한 병원보다 크게 나빠요")]
    li = "".join(f'<li><b>{a}</b><em class="pl {c}">{t}</em><p>{d}</p></li>' for a,t,c,d in rows)
    return f"""<div class="jm ai-dg"><div class="ad-h"><span class="k">AI 진단 보고서 · 2026-12-07 기록까지</span>
<h4>재방문 구간이 가장 크게 비어 있고, 수술 뒤 경과 관리 쪽 이탈도 먼저 챙길 자리예요</h4><span class="go">할 일 시작하기</span></div>
<div class="ad-s">구간별 판단</div><ul class="ad-l">{li}</ul></div>"""
def jm_bench():
    rows = [("보낼 수 있는 고객 중 오래 안 온 분",28,52,40,"18%","중위 8% · 반년 전 13%","나쁨","w",(48,100)),
            ("통화 뒤 7일 안 예약",78,34,58,"22%","중위 36% · 반년 전 17%","나쁨","w",(0,48)),
            ("걸려 온 전화 부재",20,58,50,"36%","중위 24% · 반년 전 34%","지켜볼 것","n",(52,100)),
            ("신규 등록 뒤 30일 안 예약",52,82,40,"70%","중위 57% · 반년 전 52%","비슷하거나 나음","n",(0,34))]
    li=[]
    for t,med,cur,past,v,sub,tag,c,(b0,b1) in rows:
        li.append(f'<li><b class="bn">{t}</b><div class="bt-r"><span class="band" style="left:{b0}%;width:{b1-b0}%"></span><u style="left:{med}%"></u><i class="bpa" style="left:{past}%"></i><i class="bnow {c}" style="left:{cur}%"></i></div><div class="bv"><b>{v}</b><span>{sub}</span></div><em class="pl {c}">{tag}</em></li>')
    return f"""<div class="jm ai-bm"><div class="ab-h"><b>비슷한 병원과 견주면</b><span>세로선 = 비슷한 병원 중위 · 흐린 점 = 반년 전 · 띠 = 나쁜 쪽</span></div><ul>{"".join(li)}</ul></div>"""
def jm_camp():
    return """<div class="jm ai-cp"><div class="cp-h"><b>AI 추천 · 재방문 구간</b><em class="beta">BETA</em><span>이탈을 막을 문자 세팅이에요</span></div>
<div class="cp-sec"><div class="tg">대상</div><p><b>마지막 방문 90일~1년 · 예약 없음</b> · 광고 문자 받기에 동의한 분 <b>284명</b></p></div>
<div class="cp-sec"><div class="tg">A · B 테스트 설계</div><div class="cp-ab"><div><i>A</i><b>142명</b><span>반씩 무작위로</span></div><div><i>B</i><b>142명</b><span>반씩 무작위로</span></div><div class="ms"><span>비교 기준</span><b>30일 안 예약</b></div></div></div>
<div class="cp-sec"><div class="tg">추천 설정값</div><dl class="cp-set"><dt>보내는 때</dt><dd>화요일 오전 10시</dd><dt>나눠 보내기</dt><dd>3회차 · 밤 · 쉬는 날 빼고</dd><dt>한도</dt><dd>같은 분께 30일에 한 번</dd></dl></div>
<div class="cp-sec"><div class="tg">추천 문구</div><div class="cp-msg"><div><i>A</i>마지막 관리 뒤 시간이 꽤 지났어요. 지금 피부 상태 한번 확인해 보실래요?</div><div><i>B</i>다시 찾아 주시면 지난 기록 보고 이어서 상담해 드릴게요.</div></div></div>
<div class="cp-f"><span class="ok">금칙어 검사 통과 · 080 수신거부 제외</span><span class="bt">고치기</span><span class="bt blue">승인하고 보내기</span></div></div>"""
def jm_result():
    k = [("발송 완료","284","대상 중 발송한 인원"),("3일 안 전화","9","3.2%"),("30일 안 예약","23","8.1%"),("30일 안 내원","14","4.9%")]
    kp = "".join(f'<div><span>{a}</span><b>{n}<small>명</small></b><em>{d}</em></div>' for a,n,d in k)
    return f"""<div class="jm ai-rs"><div class="rs-hh"><span class="t g">완료</span><span class="t">단체 문자</span><b>구환 · 오래 안 오심 안내</b></div>
<div class="rs-pg"><div class="pr"><span>캠페인 진행 현황</span><b>100% 진행</b></div><div class="tr"><u></u></div><div class="pr s"><span>전체 대상 284명 · 남은 대상 0명</span><span>발송 완료 · 반응 관찰 중</span></div></div>
<div class="rs-kp">{kp}</div>
<div class="rs-ab"><div class="t">A · B 비교 · 30일 안 예약</div>
<div class="row"><i>A</i><div class="bar"><u style="width:70%"></u></div><b>15명 · 10.6%</b></div>
<div class="row b"><i>B</i><div class="bar"><u style="width:37%"></u></div><b>8명 · 5.6%</b></div></div>
<div class="rs-nx"><span>다음 운영 포인트</span><b>A 문구 반응이 두 배 가까이 좋아요</b><p>A 문구로 1~2년 안 온 분께도 이어 보내 보세요.</p></div></div>"""
def jm_sales():
    rows = [("김지훈 원장","38,420,000","31,200,000","4,120,000","2,600,000","500,000"),
            ("이수민 실장","21,760,000","17,900,000","2,310,000","1,550,000","0"),
            ("박서아 실장","16,980,000","13,400,000","1,980,000","1,600,000","0"),
            ("최하늘 관리사","6,240,000","4,870,000","920,000","450,000","0")]
    tr = "".join(f'<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>' for a,b,c,d,e,f in rows)
    return f"""<div class="jm ai-sl"><div class="sl-tab"><b>수납</b><span>고객</span></div>
<div class="sl-f"><span class="inp">2026.11.01 ~ 2026.11.30</span><span class="rd on">직원별통계</span><span class="rd">전체통계</span></div>
<table><thead><tr><th>담당직원</th><th>매출</th><th>카드</th><th>현금</th><th>통장</th><th>미수</th></tr></thead><tbody>{tr}
<tr class="sum"><td>소계</td><td><b>83,400,000</b></td><td>67,370,000</td><td>9,330,000</td><td>6,200,000</td><td>500,000</td></tr></tbody></table></div>"""

def jm_flow():
    """문자 여정 만들기 — 실제 화면 구성(시작 → 조건 → Yes/No 안내 문자 → 보내는 시간과 방식 → 결과) · 숫자는 예시"""
    sw = '<span class="fw-sw"><i></i></span>'
    split = '<svg class="fw-ln" viewBox="0 0 100 30" preserveAspectRatio="none"><path d="M50 0 C50 18 25 12 25 30" /><path d="M50 0 C50 18 75 12 75 30" /></svg>'
    merge = '<svg class="fw-ln" viewBox="0 0 100 30" preserveAspectRatio="none"><path d="M25 0 C25 18 50 12 50 30" /><path d="M75 0 C75 18 50 12 50 30" /></svg>'
    return f"""<div class="jm fw"><div class="fw-top"><div class="fw-cr">AI 고객관리 › 문자 여정 만들기 <em>AI 추천</em></div>
<b class="fw-t">재방문 · 오래 안 오심 안내</b><span class="fw-s">재방문 · 마지막 방문 90일~1년 · 앞으로 예약 없는 분</span></div>
<div class="fw-cv">
<div class="nd n-st"><div class="nh"><span>시작 · 지금 쌓인 분께 한 번</span><b>284명</b></div><div class="nb"><b>마지막 방문 90일~1년 · 예약 없음</b><small>재방문</small></div></div>
<div class="fw-ar"></div>
<div class="nd n-cd"><div class="nh"><span>조건 1단계</span><b>284명</b>{sw}</div><div class="nb"><p><u>내원 횟수 ▾</u> 가 <u>2회 이상 ▾</u> ?</p><small>Yes와 No로 나눠요</small></div></div>
{split}
<div class="fw-2"><div><span class="yn y">Yes · 168명</span></div><div><span class="yn">No · 116명</span></div></div>
<div class="fw-2">
<div class="nd n-ms"><div class="nh"><span>안내 문자 A</span><b>168명</b>{sw}</div><div class="nb"><div class="bub">자주 찾아 주셨는데 요즘 뜸하셨어요. 지난 관리 기록 보고 이어서 안내해 드릴게요.</div></div></div>
<div class="nd n-ms"><div class="nh"><span>안내 문자 B</span><b>116명</b>{sw}</div><div class="nb"><div class="bub">첫 방문 뒤 시간이 꽤 지났어요. 지금 피부 상태 한번 확인해 보실래요?</div></div></div></div>
{merge}
<div class="nd n-sd"><div class="nh"><span>보내는 시간과 방식</span><b>284명 · 문구 2개</b></div><div class="nb"><p><u>나눠 보내요 ▾</u></p><p><u>12/15(화) ▾</u> <u>오전 10시 ▾</u> 부터 3회차</p><small>300명 가까이는 나눠 보내기를 추천해요. 밤 · 쉬는 날은 빼요.</small></div></div>
<div class="fw-ar"></div>
<div class="nd n-rs"><div class="nh"><span>결과 · 이렇게 나와요</span></div><div class="nb"><small>보낸 뒤 30일 안 예약을 A · B로 견줘요</small></div></div>
</div></div>"""

def rs_report():
    kp = (('예약이나 재방문 없이 떠난 분','512<small>명</small>','지난 보고서보다 14명 줄었어요',''),
          ('문자가 막는 구간','3<small>/6</small>','문자 없는 구간 3곳','w'),
          ('최근 4주 보낸 문자','984<small>통</small>','반응은 아래에서',''))
    k = "".join(f'<div class="rk {c}"><span>{a}</span><b>{b}</b><em>{d}</em></div>' for a,b,d,c in kp)
    content = f"""<div class="rp"><div class="rp-t"><span class="mu">2026-12-07 분석 · 매주 월요일 새벽 다시 분석해요</span><span class="gap"></span><b class="lk">AI 진단 보고서 보기</b><span class="bt">지금 다시 분석</span></div>
<h4>수술 예약을 놓친 분과 경과 예약 없이 가신 분부터, 그다음 오래 안 온 구환을 채워요</h4>
<div class="rp-k">{k}</div><div class="rp-j"><div class="aj-h"><div><b>고객 여정</b></div>{AI_LEG}</div>{ai_bars(h=96)}</div></div>"""
    return rs_shell("stat", ["고객등록","예약등록","문자발송"], content, "rs-rp")

def jm_jr_mini():
    """홈 AI 4칸 · 문자 칸 — 고객 여정 막대 + 막힌 구간 한 줄 · 숫자는 예시"""
    return f"""<div class="jm ai-jr jr-mini"><div class="aj-h"><div><b>고객 여정</b></div></div>
{ai_bars(h=56)}
<div class="jr-al"><b>재방문 284명</b><span>이 구간에 가는 문자가 없어요</span><em>문자 초안 만들기</em></div></div>"""

def rs_journey():
    """홈 AI 고객관리 — 고객 여정 + 막힌 구간(재방문) 화면 · 숫자는 예시 (12/10)"""
    return rs_shell("stat", ["고객등록","예약등록","문자발송"], jm_journey(), "rs-rp rs-jr")

# ---------------------------------------------------------------- 기능 카테고리 상세 (닥터팔레트 feature 구성 · 12/09)
CK = '<svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path d="M3 8.5l3 3 7-7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def fcard(icon, title, checks, mock, tone="b", wide=False):
    ul = "".join(f"<li>{CK}{c}</li>" for c in checks)
    return (f'<div class="fcard t-{tone}{" wide" if wide else ""} rv"><div class="fc-t"><span class="fc-i">{ico(icon,22)}</span>'
            f'<h3>{title.replace("<br>"," ")}</h3><ul>{ul}</ul></div><div class="fc-m">{mock}</div></div>')
def fsec(label, h2, inner, paper=False):
    hd = f'<div class="fs-h"><span class="fs-n"></span><span class="fs-lb">{label}</span><h2 class="h2">{h2}</h2></div>'
    k = '<div class="fc-t">'
    if k in inner:   # 제목을 글 칸 안으로 — 좌우가 바뀌면 제목도 같이 (12/09)
        inner = inner.replace(k, k + hd, 1)
        return f'<section class="sec fsec"><div class="wrap">{inner}</div></section>'
    return f'<section class="sec fsec"><div class="wrap">{hd.replace("fs-h","fs-h rv",1)}{inner}</div></section>'
def minis(items):
    return '<div class="fminis rv">' + "".join(f'<div><span class="fc-i">{ico(i,20)}</span><b>{t}</b><p>{d}</p></div>' for i,t,d in items) + '</div>'
def marquee(items):
    one = "".join(f'<div class="mq-c"><span class="fc-i">{ico(i,18)}</span><b>{t}</b><span>{d}</span></div>' for i,t,d in items)
    return f'<div class="mq" aria-hidden="true"><div class="mq-track">{one}{one}</div></div>'

CATS = {
 "front": dict(name="원무", h1="전화부터 수납까지,<br>데스크 일이 한 화면에서", lede="예약 · 접수 · 전화 · 수납을 따로 열지 않습니다. 고객 한 명의 흐름으로 이어집니다.", kv=lambda: rs_cti(),
   chips=[("cal","예약현황","방별 하루 일정"),("cal","접수현황","내원 · 대기"),("cal","온라인 예약","네이버 · 카카오"),("phone","CTI 수신 팝업","받기 전 고객 확인"),("phone","통화목록","수신 · 부재중"),("won","수납","나눠 결제"),("won","처방전 · DUR","같은 흐름에서")],
   secs=lambda: (
     fsec("예약 · 접수","전화 · 네이버 · 카카오 예약을<br>한 달력에서",
       fcard("cal","온라인 예약도<br>수락 한 번이면 달력에",["네이버 · 카카오 예약이 승인 대기로 들어와요","수락하면 바로 예약현황에 올라가요","안 읽은 예약은 따로 표시돼요"], jm_resv(), "b")),
     fsec("전화 · CTI","벨이 울리면,<br>고객이 먼저 보입니다",
       fcard("phone","누구인지 묻기 전에<br>지난 상담까지",["고객이름 · 담당자 · 마지막 · 다음 예약이 떠요","팝업에서 바로 예약 · 상담 · 메모","처음 거는 번호는 그 자리에서 고객 등록"], jm_cti(), "b"), True),
     fsec("수납 · 처방","상담에서 정한 항목 그대로,<br>수납까지",
       fcard("won","시술 항목을<br>다시 입력하지 마세요",["서비스유형 그대로 수납 항목이 돼요","카드 · 현금 · 통장 나눠 받기","처방전 발행 · DUR 확인도 같은 흐름"], jm_bill(), "g")),
   )),
 "clinic": dict(name="진료", h1="상담부터 시술 기록까지,<br>종이 없이 한 고객 아래로", lede="상담 · 펜 · 사진 · 텍스트 · 관리 차트가 고객 한 명 아래에 모입니다.", kv=lambda: rs_pen(),
   chips=[("pen","상담차트","내용 · 결과 · 유입경로"),("pen","펜차트","태블릿에 그대로"),("pen","사진차트","전후 비교"),("pen","텍스트차트","경과 · 메모"),("pen","관리차트","회차 · 경과"),("pen","전자서명","동의서 서명"),("pen","네모닉 출력","차트 메모 인쇄")],
   secs=lambda: (
     fsec("상담차트","상담 내용 · 결과 · 견적을<br>한 장에",
       fcard("pen","상담 한 번이<br>다음 예약까지 이어져요",["상담내용 · 상담결과 · 유입경로를 고르기만","견적과 메모는 서식 그대로","저장하면서 바로 예약 생성"], jm_counsel(), "b")),
     fsec("펜차트","태블릿에 그린 그대로,<br>차트가 됩니다",
       fcard("pen","디자인 · 동의서를<br>종이 없이",["펜 · 도형 · 색으로 디자인을 그려요","배경 이미지 위에 여러 장","고객 서명까지 차트에 함께 남아요"], jm_pen(), "v"), True),
     fsec("사진 · 텍스트 · 관리","남는 기록은<br>모두 그 고객 아래로",
       minis([("pen","사진차트","시술 사진을 고객별로 보관하고 전후를 나란히 비교해요."),("pen","텍스트차트","경과와 메모를 글로 남겨요."),("pen","관리차트","피부관리 회차와 내용을 기록해요.")])),
   )),
 "marketing": dict(name="마케팅", h1="한 번 온 고객이<br>다시 오도록", lede="예약 안내 문자부터, AI가 병원 상황을 읽고 이탈을 막는 문자 세팅까지. 고객 기록에서 바로 이어집니다.", kv=lambda: rs_ums(),
   chips=[("msg","예약 안내","확정 · 변경 · 전날"),("msg","재방문 안내","시술 후 시기에 맞춰"),("chart","AI 현황 분석","매주 진단 보고서"),("chart","이탈 구간","어디서 빠지는지"),("chart","문자 세팅 추천","여정 · A/B · 문구"),("chart","결과 리포트","캠페인마다")],
   secs=lambda: (
     fsec("문자","예약 안내부터<br>다음 방문 안내까지",
       fcard("msg","시술 후 시점에 맞춰<br>먼저 연락해요",["전날 안내 · 시술 후 관리 · 재방문 시기","고객 기록에서 바로 보내요","수신거부 번호는 발송에서 빠져요"], jm_msg(), "b")),
     fsec('AI 고객관리 <em class="beta h2b">BETA</em> · ① 현황 분석',"통계를 넘어,<br>AI가 병원 상황을 읽어 줍니다",
       fcard("chart","매주 월요일,<br>AI 진단 보고서",["예약 · 통화 · 내원 기록으로 여섯 구간의 상태를 판단해요","어디부터 챙길지 한 문장으로 짚어 줘요","구간마다 지금 문자가 가고 있는지도 함께 봐요"], jm_diag(), "v")),
     fsec('AI 고객관리 <em class="beta h2b">BETA</em> · ② 이탈 구간',"고객이 어디서<br>가장 많이 빠지는지",
       fcard("chart","문의 전화부터 재방문까지,<br>구간마다 인원으로",["구간별로 예약 · 재방문 없이 떠난 분을 세요","비슷한 병원 중간 수준을 목표로 잡아 차이를 보여 줘요","이탈 인원이 늘고 있는지 추이도 봐요"], jm_journey(), "b")),
     fsec('AI 고객관리 <em class="beta h2b">BETA</em> · ③ 문자 세팅 추천',"그 구간의 이탈을 막을 문자,<br>세팅까지 AI가 추천해요",
       fcard("msg","AI가 문자 여정을<br>짜 드려요",["조건으로 고객을 나눠 A · B 문구를 따로 보내요","나눌 조건 · 보내는 때 · 나눠 보내기 값을 추천해요","그 구간 고객에게 맞는 문구를 써 줘요","블록을 눌러 고치고, 승인해야 나가요"], jm_flow(), "v")),
     fsec('AI 고객관리 <em class="beta h2b">BETA</em> · ④ 결과 리포트',"캠페인마다<br>결과 리포트로",
       fcard("chart","보낸 뒤 전화 · 예약 · 내원까지<br>세어 드려요",["3일 안 전화, 30일 안 예약 · 내원을 세요","A · B 중 어느 문구가 나았는지 비교해요","다음 운영 포인트를 알려 주고, 복제해서 다시 보내요"], jm_result(), "g")),
   )),
}
def alt_flip(html):
    n = [0]
    def f(m):
        n[0] += 1
        return m.group(0) + (" flip" if n[0] % 2 == 0 else "")
    return _re.sub(r'class="fcard t-[a-z]', f, html)
FX_I = {
 "list":'<path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r="1"/><circle cx="4.5" cy="12" r="1"/><circle cx="4.5" cy="18" r="1"/>',
 "doc":'<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
 "sign":'<path d="M3 17c3-4 5-8 7-8s-1 8 2 8 3-4 5-4 2 3 4 3"/><path d="M3 21h18"/>',
 "print":'<path d="M7 9V3h10v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v7H7z"/>',
 "send":'<path d="M21 3 10 14M21 3l-7 18-4-7-7-4z"/>',
 "repeat":'<path d="M17 2l4 4-4 4"/><path d="M3 11V9a3 3 0 0 1 3-3h15M7 22l-4-4 4-4"/><path d="M21 13v2a3 3 0 0 1-3 3H3"/>',
 "find":'<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
 "block":'<circle cx="12" cy="12" r="9"/><path d="m6 6 12 12"/>',
 "ab":'<rect x="3" y="5" width="8" height="14" rx="2"/><rect x="13" y="5" width="8" height="14" rx="2"/>',
 "ai":'<path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
}
FX_MAP = {"전화 · CTI":"call","예약 · 접수":"cal","차트":"chart","수납 · 처방":"card","문자":"msg","통계":"stat","예약현황":"cal","접수현황":"acc","온라인 예약":"srch","CTI 수신 팝업":"call","통화목록":"list","수납":"card","처방전 · DUR":"doc",
 "상담차트":"chart","펜차트":"pen","사진차트":"img","텍스트차트":"doc","관리차트":"acc","전자서명":"sign","네모닉 출력":"print",
 "예약 안내":"msg","시술 후 안내":"send","재방문 안내":"repeat","문자검색":"find","수신거부":"block","AI 고객관리 β":"ai","자동 문자":"call","통계":"stat","AI 현황 분석":"ai","이탈 구간":"stat","문자 세팅 추천":"ab","결과 리포트":"doc","원무":"call","진료":"pen","마케팅":"msg","전화 회선 무제한":"call","사진 저장 무제한":"img","설치 없음":"srch","가입비 없음":"card","문자 · 알림톡 발송":"msg","네모닉 메모 프린터":"print","홈페이지 · AI 상담봇":"ai","비슷한 병원 비교":"chart","매출 통계":"card"}
def fx_ic(t):
    k = FX_MAP.get(t, "list"); path = RS_I.get(k) or FX_I[k]
    return f'<svg class="fx" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>'
def findex(items):
    return '<ol class="fidx rv">' + "".join(f'<li><b>{fx_ic(t)}{t}</b><span class="d">{d}</span></li>' for (_,t,d) in items) + '</ol>'
def cat_page(g):
    d = CATS[g]
    others = "".join(f'<a class="fo rv" href="{{R}}product/{k}.html"><span>{CATS[k]["name"]}</span><b>{CATS[k]["h1"].replace("<br>"," ")}</b>{ARR}</a>' for k in CATS if k != g)
    body = f'''<section class="fh2"><div class="wrap">
 <div class="fh2-top rise"><div><div class="fh2-crumb"><a href="{{R}}product/front.html">주요 기능</a><span>/</span><b>{d["name"]}</b></div><h1 class="h1">{d["h1"]}</h1></div>
  <div class="fh2-r"><p class="lede">{d["lede"]}</p><div class="cta"><a class="btn btn-navy" href="{{R}}demo.html">시연 신청 {ARR}</a></div></div></div>
 <div class="fh2-kv rise2"><div class="kv-in">{d["kv"]()}</div></div>
 {findex(d["chips"])}
</div></section>
{alt_flip("".join(d["secs"]()))}
<section class="sec tight fo-sec"><div class="wrap"><div class="fothers">{others}</div></div></section>{cta_band()}'''
    page(f"product/{g}.html", f"{d['name']} — firstCRM 주요 기능", d["lede"], "product", body)

def product_index():
    page("product/index.html", "주요 기능 — firstCRM", "원무 · 진료 · 마케팅.", "product",
         '<script>location.replace("front.html")</script><section class="sec"><div class="wrap"><a class="link" href="front.html">주요 기능 보기</a></div></section>')
    for g in CATS: cat_page(g)

ROLE_BA = {
 "director": ("직원에게 물어보고, 엑셀을 모아야 보이던 병원 상황", "AI 진단 · 이탈 구간 · 매출 통계를 화면에서 바로"),
 "consultant": ("전화를 받고 나서야 누구인지 찾던 상담", "벨이 울리면 지난 상담 · 견적 · 다음 예약이 먼저"),
 "coordinator": ("네이버 · 카카오 · 전화 예약을 옮겨 적던 데스크", "모든 예약이 한 달력에, 내원은 접수현황에서"),
 "nurse": ("종이 차트에 그리고, 사진은 따로 옮기던 기록", "태블릿 펜차트 · 사진차트 · 동의서 서명까지 한 번에"),
}
def roles_index():
    # 12/14 게이트 페이지 없앰 — 직무별 활용은 첫 하위(대표원장)로 바로 간다. 옛 주소는 이동만.
    page("roles/index.html", "직무별 활용 — firstCRM", "원장, 상담실장, 데스크, 간호 · 피부관리.", "roles",
         '<script>location.replace("director.html")</script><section class="sec"><div class="wrap"><a class="link" href="director.html">직무별 활용 보기</a></div></section>')

# 제품소식 — 탭(공지사항 · 매뉴얼 · 세미나 · 블로그) + 카드 격자 (12/09)
# 12/10 옛 enablesoft.co.kr 매뉴얼 · 자료실 글을 옮김 — src/news/posts.json(본문) + src/news/titles.py(목록 · 썸네일 제목)
#        썸네일은 BX 피그마 「게시판 썸네일」(106:589) 4종 — 배경 · 그림은 shots/news/cover-*.svg, 글자는 HTML
import sys as _sys
_sys.path.insert(0, str(ROOT / "src/news"))
from titles import T as NT
NPOSTS = _json.load(open(ROOT / "src/news/posts.json"))
NLABEL = {"notice": "공지사항", "manual": "매뉴얼", "seminar": "세미나", "blog": "블로그"}
NOTICES = []  # (제목, 썸네일 1줄, 2줄, 날짜 칸, 링크) — 12/10 임시 공지 3개 뺌, 실제 공지가 생기면 넣는다
NTABS = [("manual","매뉴얼"),("seminar","세미나")]  # 12/31 블로그는 따로 뺌(blog.html, 위쪽 메뉴)  # 12/14 「전체」 뺌 · 매뉴얼은 리스트 + 검색
_OLDURL = {p["src"]: p["slug"] for p in NPOSTS}
def _nbody(p):
    b = p["body"]
    b = _re.sub(r'@@IMG@@([\w.-]+)', r'{R}shots/news/img/\1', b)
    b = _re.sub(r'@@YT:([\w-]+)@@', r'<div class="nv"><iframe src="https://www.youtube-nocookie.com/embed/\1?rel=0" title="영상" loading="lazy" allowfullscreen></iframe></div>', b)
    b = _re.sub(r'@@VM:(\d+)@@', r'<div class="nv"><iframe src="https://player.vimeo.com/video/\1" title="영상" loading="lazy" allowfullscreen></iframe></div>', b)
    def lk(m):  # 옛 매뉴얼 · 자료실 글끼리 건 링크는 새 글 페이지로
        u = _html.unescape(m.group(1)); u2 = u if u.endswith("/") else u + "/"
        return f'href="{{R}}news/{_OLDURL[u2]}.html"' if u2 in _OLDURL else m.group(0)
    b = _re.sub(r'href="(https://enablesoft\.co\.kr/(?:manual|archive)/[^"]+)"', lk, b)
    # 그림을 감싼 옛 원본 그림 링크 → 옮긴 그림으로
    b = _re.sub(r'<a href="https://enablesoft\.co\.kr/[^"]*\.(?:png|jpe?g|gif|webp)"([^>]*)>(\s*<img src="(\{R\}shots/news/img/[^"]+)")', r'<a href="\3"\1>\2', b, flags=_re.I)
    b = b.replace('href="https://enablesoft.co.kr/#apply"', 'href="{R}demo.html"')
    b = _re.sub(r'<a href="https://enablesoft\.co\.kr/manual/img/(\d{4})/(\d{2})/([\w.-]+)"[^>]*>[^<]*</a>', lambda m: f'<a href="{{R}}shots/news/img/ext-{m.group(1)}-{m.group(2)}-{m.group(3)}">그림 크게 보기</a>', b)
    b = _re.sub(r'<a href="https://enablesoft\.co\.kr/(?:archive/(?:3429|5337)/|cert/[^"]*)"[^>]*>(.*?)</a>', r'\1', b, flags=_re.S)   # 옮기지 않은 옛 글 · 없어진 파일
    b = b.replace('href="{R}', 'data-in="1" href="{R}')
    b = _re.sub(r'data-in="1" (href="[^"]*") target="_blank" rel="noopener"', r'\1', b)
    return b
NEV = {}  # 세미나 여는 날(글 날짜와 다를 때만) — slug: "YYYY-MM-DD". 지난날이면 「종료」, 앞이면 「D-n」(보는 날 기준, site.js)
def nev(p): return NEV.get(p["slug"], p["date"]) if p["kind"] == "seminar" else ""
def ncard(k, title, l1, l2, date, href, ext=False, vid=False, ev=""):
    pill = NLABEL[k] + (" · 영상" if vid else "")
    tgt = ' target="_blank" rel="noopener"' if ext else ''
    tag = f'<a class="nc rv" data-k="{k}" href="{href}"{tgt}>' if href else f'<div class="nc rv" data-k="{k}">'
    end = '</a>' if href else '</div>'
    evs = f' data-ev="{ev}"' if ev else ''
    return (f'{tag}<div class="nth2 k-{k}"{evs} style="background-image:url({{R}}shots/news/cover-{k}.svg)"><span class="nth-pills"><span class="pill">{pill}</span><span class="dday" hidden></span></span><b>{l1}<br>{l2}</b><span class="ended" hidden><i>종료</i></span></div>'
            f'<div class="nm"><span class="lb">{NLABEL[k]}</span>{f"<time>{date}</time>" if date else ""}</div><h3>{title}</h3>{end}')
def nrow(title, date, href, ext=False, vid=False, aud=""):
    tgt = ' target="_blank" rel="noopener"' if ext else ''
    v = '<span class="nl-v">영상</span>' if vid else ''
    return f'<li class="nl" data-a="{aud or "staff"}" data-q="{_html.escape(title.lower())}"><a href="{href}"{tgt}><b>{title}</b>{v}<time>{date or "-"}</time></a></li>'
def news_posts():
    for p in NPOSTS:
        if p.get("yt"): continue
        title, *_ = NT[p["slug"]]
        k, d = p["kind"], p["date"]
        y = int(d[:4])
        note = (f'<p class="nnote">{y}년에 올린 글이라 지금의 화면 · 기능 · 요금과 다를 수 있어요. 궁금한 점은 <a href="{KAKAO}" target="_blank" rel="noopener">카카오 채널</a>로 물어봐 주세요.</p>' if y < 2021 or (k != "manual" and y < 2026) else "")
        evattr = f' data-ev="{nev(p)}"' if nev(p) else ""
        by = f'<span>· 글 {p["by"]}</span>' if p.get("by") else ""
        lh, ll = ("manual-admin", "관리자 매뉴얼") if p.get("aud") == "admin" else (k, NLABEL[k])
        lu = "blog.html" if k == "blog" else f"news.html#{lh}"
        crumb = '<a href="{R}blog.html">블로그</a>' if k == "blog" else f'<a href="{{R}}news.html">제품소식</a> › <a href="{{R}}{lu}">{ll}</a>'
        body = (f'<section class="npost"><div class="np-top"><div class="wrap nw np-tw"><div class="np-tl"><div class="fh2-crumb">{crumb}</div>'
                f'<h1 class="np-h">{title}</h1><div class="np-m"{evattr}><span class="lb">{NLABEL[k]}</span><time datetime="{d}">{d.replace("-", ".")}</time>{by}<span class="dday" hidden></span><span class="ended-t" hidden>종료</span></div></div>'
                f'<a class="btn np-list" href="{{R}}{lu}">목록으로</a></div></div><div class="wrap nw">{note}'
                f'<article class="np-b">{_nbody(p)}</article>'
                f'<div class="np-f"><a class="btn aq-w" href="{{R}}{lu}">← {ll} 목록</a><a class="btn btn-blue" href="{KAKAO}" target="_blank" rel="noopener">카카오 채널로 문의하기</a></div></div></section>'
                '<script>(function(){var t=document.querySelector(".np-top");function f(){t.classList.toggle("stuck",window.scrollY>140)}addEventListener("scroll",f,{passive:true});f()})()</script>')
        desc = p.get("desc") or _txt(_nbody(p))[:110] or title
        page(f"news/{p['slug']}.html", f"{title} — firstCRM {NLABEL[k]}", desc, "blog" if k == "blog" else "news", body, art=p if p.get("by") else None)
def blog(rows):
    """블로그 목록 — 12/31 제품소식 탭에서 위쪽 메뉴로 뺌. 글 주소(news/a-*.html)는 그대로. 썸네일이 없어 카드 대신 매뉴얼과 같은 게시판 목록"""
    body = f'''<section class="fh2"><div class="wrap"><div class="fh2-top rise"><div><div class="fh2-crumb"><b>블로그</b></div><h1 class="h1">원장님이 자주 묻는 질문,<br>하나씩 답해 드립니다.</h1></div>
<div class="fh2-r"><p class="lede">병원 홈페이지와 CRM, AI 상담까지. 병원 운영에 도움이 되는 이야기를 모았습니다.</p></div></div></div></section>
<section class="sec nsec"><div class="wrap"><div class="nlist-w"><div class="nsearch"><input type="search" class="nq" placeholder="제목으로 찾기 (예: 홈페이지, 비용)" aria-label="블로그 검색"><span class="ncount"></span></div>
<div class="nl-head"><span>제목</span><span>등록일</span></div><ul class="mlist">{"".join(rows)}</ul></div>
<p class="nempty" hidden>찾는 글이 없어요. 다른 말로 찾아보세요.</p><div class="nmore-w"><button type="button" class="btn aq-w nmore" hidden>더 보기</button></div></div></section>
<script>(function(){{var r=[].slice.call(document.querySelectorAll('.nl')),q=document.querySelector('.nq'),cnt=document.querySelector('.ncount'),e=document.querySelector('.nempty'),mo=document.querySelector('.nmore'),N=20,Q='';
function draw(){{var n=0;r.forEach(function(x){{var s=!Q||x.dataset.q.indexOf(Q)>=0;if(s)n++;x.hidden=!(s&&n<=N)}});cnt.textContent=(Q?'찾은 글 ':'전체 ')+n+'개';e.hidden=n>0;mo.hidden=n<=N}}
mo.addEventListener('click',function(){{N+=20;draw()}});q.addEventListener('input',function(){{Q=q.value.trim().toLowerCase();N=20;draw()}});draw()}})();</script>
{cta_band()}'''
    page("blog.html", "블로그 — firstCRM", "병원 홈페이지, 클라우드 CRM, AI 상담까지. 원장님이 자주 묻는 질문에 하나씩 답해 드립니다.", "blog", body)
def news():
    tabs = "".join(f'<button type="button" class="nt{" on" if k=="all" else ""}" data-k="{k}">{n}</button>' for k,n in NTABS)
    cards = [ncard("notice", t, l1, l2, d, u, ext=bool(u)) for t, l1, l2, d, u in NOTICES]
    dated = sorted([p for p in NPOSTS if p["date"]], key=lambda p: p["date"], reverse=True)
    rows, brows = [], []
    for p in dated + [p for p in NPOSTS if not p["date"]]:
        t, l1, l2 = NT[p["slug"]]
        if p["kind"] == "manual":
            rows.append(nrow(t, p["date"].replace("-", "."), p["src"] if p.get("yt") else f"{{R}}news/{p['slug']}.html", ext=bool(p.get("yt")), vid=bool(p.get("yt")), aud=p.get("aud", "")))
        elif p["kind"] == "blog":
            brows.append(nrow(t, p["date"].replace("-", "."), p["src"] if p.get("yt") else f"{{R}}news/{p['slug']}.html", ext=bool(p.get("yt")), vid=bool(p.get("yt"))))
        elif p.get("yt"):
            cards.append(ncard(p["kind"], t, l1, l2, "", p["src"], ext=True, vid=True))
        else:
            cards.append(ncard(p["kind"], t, l1, l2, p["date"].replace("-", "."), f"{{R}}news/{p['slug']}.html", ev=nev(p)))
    blog(brows)
    cards = "".join(cards); rows = "".join(rows)
    body = f'''<section class="fh2"><div class="wrap"><div class="fh2-top rise"><div><div class="fh2-crumb"><b>제품소식</b></div><h1 class="h1">병원 일이 쉬워지는 소식,<br>여기서 가장 먼저.</h1></div>
<div class="fh2-r"><p class="lede">새 기능과 바뀐 점, 쓰는 법을 한곳에 모았습니다.</p></div></div></div></section>
<section class="sec nsec"><div class="wrap"><div class="ntabs" role="tablist">{tabs}</div><div class="nlist-w" hidden><div class="naud" role="tablist" aria-label="매뉴얼 종류"><button type="button" class="na on" data-a="staff">직원용 매뉴얼</button><button type="button" class="na" data-a="admin">관리자용 매뉴얼</button></div>
<p class="naud-d" data-a="staff">업무 화면에서 쓰는 기능을 찾아보세요.</p><p class="naud-d" data-a="admin" hidden>병원 관리자(원장님 · 실장님)용 설정 · 보안 · 세무 안내입니다.</p><div class="nsearch"><input type="search" class="nq" placeholder="매뉴얼 제목으로 찾기 (예: 예약, 문자, 수납)" aria-label="매뉴얼 검색"><span class="ncount"></span></div>
<div class="nl-head"><span>제목</span><span>등록일</span></div><ul class="mlist">{rows}</ul></div><div class="ngrid">{cards}</div>
<p class="nempty" hidden>아직 올라온 글이 없어요.</p><div class="nmore-w"><button type="button" class="btn aq-w nmore" hidden>더 보기</button></div></div></section>
<script>(function(){{var b=document.querySelectorAll('.nt'),c=[].slice.call(document.querySelectorAll('.nc')),r=[].slice.call(document.querySelectorAll('.nl')),
lw=document.querySelector('.nlist-w'),g=document.querySelector('.ngrid'),q=document.querySelector('.nq'),cnt=document.querySelector('.ncount'),
e=document.querySelector('.nempty'),mo=document.querySelector('.nmore'),ab=document.querySelectorAll('.na'),ad=document.querySelectorAll('.naud-d'),K='manual',A='staff',N=12,Q='';
function inA(x){{var a=x.dataset.a;return A==='admin'?(a==='admin'||a==='both'):a!=='admin'}}
function per(){{return K==='manual'?20:12}}
function draw(){{var n=0,L=K==='manual';lw.hidden=!L;g.hidden=L;
if(L){{ab.forEach(function(x){{x.classList.toggle('on',x.dataset.a===A)}});ad.forEach(function(x){{x.hidden=x.dataset.a!==A}});
r.forEach(function(x){{var s=inA(x)&&(!Q||x.dataset.q.indexOf(Q)>=0);if(s)n++;x.hidden=!(s&&n<=N)}});cnt.textContent=Q?('찾은 글 '+n+'개'):('전체 '+n+'개');e.textContent=Q?'찾는 매뉴얼이 없어요. 다른 말로 찾아보세요.':'아직 올라온 글이 없어요.'}}
else{{c.forEach(function(x){{var s=x.dataset.k===K;if(s)n++;var v=s&&n<=N;x.hidden=!v;if(v)x.classList.add('in')}});e.textContent='아직 올라온 글이 없어요.'}}
e.hidden=n>0;mo.hidden=n<=N;}}
function go(k){{A=k==='manual-admin'?'admin':'staff';if(k==='manual-admin')k='manual';if(!document.querySelector('.nt[data-k="'+k+'"]'))k='manual';K=k;N=per();b.forEach(function(x){{x.classList.toggle('on',x.dataset.k===k)}});draw();}}
mo.addEventListener('click',function(){{N+=per();draw();}});
ab.forEach(function(x){{x.addEventListener('click',function(){{A=x.dataset.a;N=per();draw();history.replaceState(null,'','#'+(A==='admin'?'manual-admin':'manual'))}})}});
q.addEventListener('input',function(){{Q=q.value.trim().toLowerCase();N=per();draw();}});
b.forEach(function(x){{x.addEventListener('click',function(){{go(x.dataset.k);history.replaceState(null,'','#'+x.dataset.k)}})}});
if(location.hash==='#blog')location.replace('blog.html');
go(location.hash.slice(1));}})();</script>
{cta_band()}'''
    page("news.html", "제품소식 — firstCRM", "firstCRM 사용 매뉴얼 · 세미나.", "news", body)
    news_posts()
    news_redirects()
def news_redirects():
    """옛 enablesoft.co.kr/manual/<글>/ · /archive/<글>/ 주소 → 옮긴 새 글로 넘겨준다(검색 노출 · 북마크 유지)"""
    def stub(path, to):
        f = OUT / path / "index.html"; f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>firstCRM 제품소식으로 옮겼어요</title>'
                     f'<link rel="canonical" href="{SITE}{to}"><meta name="robots" content="noindex,follow"><meta http-equiv="refresh" content="0; url=/{to}">'
                     f'</head><body><p><a href="/{to}">새 주소로 옮겼어요 →</a></p></body></html>', encoding="utf-8")
    moves = []
    for p in NPOSTS:
        if p.get("yt") or not p["src"]: continue
        u = p["src"].split("enablesoft.co.kr/", 1)[1].strip("/")
        stub(u, f"news/{p['slug']}.html"); moves.append((u, f"news/{p['slug']}.html"))
    stub("manual", "news.html#manual"); stub("manual/admin", "news.html#manual-admin"); stub("archive", "blog.html")
    stub("privacy", "privacy.html")
    moves += [("manual", "news.html#manual"), ("manual/admin", "news.html#manual-admin"), ("archive", "blog.html"), ("privacy", "privacy.html")]
    # 12/31 옛 요금(무료버전 · 반값 CRM) 글은 내리고 지금 요금 화면으로 넘긴다 — 원본은 맥의 원본/내린옛요금글_2026-12-31
    for u in ("archive/5439", "archive/5885", "manual/old/5439"):
        stub(u, "pricing.html"); moves.append((u, "pricing.html"))
    # 12/14 서버에서 바로 넘기기(301) — 1stCRM 공지사항에 박힌 옛 매뉴얼 주소용. 위 stub 은 Vercel 밖에서 열 때의 예비.
    vj = ROOT / "vercel.json"
    v = _json.loads(vj.read_text()) if vj.exists() else {}
    v["redirects"] = [{"source": f"/{u}{sl}", "destination": f"/{to}", "permanent": True} for u, to in moves for sl in ("", "/")]
    # 12/18 스튜디오 시안 샘플은 studio.1stcrm.co.kr 에 있는 것을 그대로 보여 준다(파일은 옮기지 않음)
    v["rewrites"] = [{"source": "/studio/templates/:path*", "destination": "https://studio.1stcrm.co.kr/templates/:path*"}]
    vj.write_text(_json.dumps(v, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- roles
RDATA = {
 "director": dict(h="병원 상황을<br>숫자로 먼저 봅니다", lede="고객이 어디서 빠지는지, 비슷한 병원과 견주면 어떤지, 이번 달 매출은 얼마인지. AI가 매주 정리해 둔 화면에서 확인합니다.", mock=m_stats,
   idx=[("AI 현황 분석","매주 월요일 진단 보고서"),("이탈 구간","어디서 빠지는지 인원으로"),("비슷한 병원 비교","중간값 · 반년 전과 나란히"),("매출 통계","기간 · 담당직원별 표")],
   day=[("아침","오늘 예약과 상담실 배치를 한눈에"),("진료 중","접수현황으로 대기와 진행 확인"),("마감 후","통계로 오늘 상담 · 수납 흐름 확인"),("월말","기간별 지표로 운영 점검")],
   uses=["cti","reservation","stats","billing"], care=["매출 정보는 권한 있는 계정만 열람","직원 계정 · 권한 그룹 관리","클라우드라 병원 밖에서도 확인"]),
 "consultant": dict(h="전화 받는 순간부터<br>고객을 알고 상담합니다", lede="누구인지, 지난번에 무슨 이야기를 했는지, 다음 예약은 언제인지. 받기 전에 압니다.", mock=m_call,
   day=[("전화 수신","고객 팝업으로 지난 상담 확인"),("상담","상담차트에 견적 · 관심 시술 기록"),("예약","통화 중 바로 예약 등록"),("마무리","안내 문자 발송 · 다음 연락 메모")],
   uses=["cti","chart","reservation","message"], care=["담당이 바뀌어도 상담 이력이 이어짐","관심 시술 · 성향 메모","놓친 전화는 통화목록에서"]),
 "coordinator": dict(h="예약과 접수가<br>끊기지 않게 잇습니다", lede="여러 경로의 예약을 한 달력에서, 내원한 고객은 접수현황에서. 옮겨 적고 물어보는 일을 줄입니다.", mock=m_app,
   day=[("오픈","오늘 예약 · 외부 예약 확인"),("내원","접수 → 대기 → 상담실 안내"),("변경","변경 · 취소를 예약에 바로 반영"),("마감","수납 확인 · 내일 예약 안내 문자")],
   uses=["reservation","billing","message","cti"], care=["네이버 · 카카오 예약 함께 관리","변경 기록이 남음","예약 안내 문자 바로 발송"]),
 "nurse": dict(h="시술 기록을<br>태블릿에서 바로 남깁니다", lede="펜차트에 그리고, 사진을 찍고, 동의서 서명까지. 종이를 옮겨 적지 않습니다.", mock=m_pen,
   day=[("시술 전","상담차트로 시술 내용 확인"),("동의","동의서 서명을 태블릿으로"),("시술 중","펜차트 · 사진차트 기록"),("관리","관리차트에 회차 · 경과 기록")],
   uses=["chart","reservation"], care=["전후 사진 비교","피부관리 회차 기록","네모닉 프린터로 메모 출력"]),
}

# ---------------------------------------------------------------- 직무별 — KOS 구성(전/후 대비 행) 12/09
RBEN = {
 "director": [
  ("병원 상황을<br>AI가 매주 정리합니다","직원에게 묻고, 엑셀을 모아야 병원 상황이 보입니다","매주 월요일 AI 진단 보고서가 여섯 구간의 상태와 먼저 챙길 곳을 한 문장으로 알려 줍니다", jm_diag),
  ("고객이 어디서 빠지는지<br>숫자로 봅니다","어느 단계에서 고객이 줄어드는지 감으로 짐작합니다","문의 전화부터 재방문까지, 구간별로 예약 · 재방문 없이 떠난 인원을 봅니다", jm_journey),
  ("비슷한 병원과<br>견줘 봅니다","우리 병원이 잘하고 있는지 비교할 기준이 없습니다","비슷한 병원 중간값, 반년 전 우리 병원과 지표를 나란히 놓고 봅니다", jm_bench),
  ("매출은<br>표 한 장으로","마감마다 수납 내역을 엑셀로 모아 더합니다","통계에서 기간 · 담당직원별 매출과 카드 · 현금 · 미수를 바로 봅니다", jm_sales)],
 "consultant": [
  ("전화를 받기 전에<br>고객을 압니다","성함부터 여쭙고 차트를 찾습니다","벨이 울리면 지난 상담 · 담당자 · 다음 예약이 팝업으로 뜹니다", jm_cti),
  ("상담 기록이<br>다음 예약까지 한 번에","상담 메모를 적고 예약 화면에 다시 입력합니다","상담 등록에서 「저장예약생성」 한 번으로 예약까지 만듭니다", jm_counsel),
  ("상담에서 정한 항목이<br>그대로 수납으로","견적을 수납 담당에게 말로 다시 전합니다","서비스유형 그대로 수납 항목이 되고, 카드 · 현금을 나눠 받습니다", jm_bill),
  ("상담 후 연락할 고객을<br>놓치지 않습니다","상담만 하고 간 고객을 따로 메모해 둡니다","시술 후 · 재방문 시기에 맞춰 고객 기록에서 바로 문자를 보냅니다", jm_msg)],
 "coordinator": [
  ("네이버 · 카카오 예약도<br>한 달력에서","예약 경로마다 따로 열어 옮겨 적습니다","온라인 예약이 승인 대기로 들어오고, 수락하면 예약현황에 올라갑니다", jm_resv),
  ("전화 예약은<br>통화하면서 바로","통화를 끊고 메모를 보며 예약을 입력합니다","CTI 팝업에서 「예약생성」을 눌러 통화 중에 잡습니다", jm_cti),
  ("수납은<br>상담에서 정한 그대로","상담 내용을 물어보고 금액을 다시 계산합니다","상담에서 고른 서비스유형이 수납 항목으로 이어집니다", jm_bill),
  ("전날 안내 문자,<br>한 명씩 보내지 않습니다","내일 예약자에게 한 명씩 문자를 보냅니다","확정 · 변경 · 전날 안내를 예약에서 바로 보내고, 보낸 내역은 문자검색에 남습니다", rs_ums)],
 "nurse": [
  ("시술 디자인을<br>태블릿에 바로 그립니다","종이에 그리고 스캔해서 올립니다","펜차트에 그린 그대로 고객 차트에 남고, 고객 서명까지 함께 받습니다", jm_pen),
  ("시술 전에<br>상담 내용부터 확인합니다","상담실에 무엇을 하기로 했는지 다시 묻습니다","상담차트에서 시술 항목 · 메모 · 견적을 바로 봅니다", jm_counsel),
  ("오늘 내 시술 일정을<br>한눈에","데스크에 오늘 순서를 물어봅니다","예약현황에서 시술실별 오늘 일정과 대기를 봅니다", jm_resv),
  ("시술 후 관리 안내까지<br>이어서","관리법을 매번 구두로 설명합니다","시술 후 시점에 맞춰 관리 안내 문자를 보냅니다", jm_msg)],
}
def rben_rows(s):
    out = []
    for i,(h,b,a,mock) in enumerate(RBEN[s]):
        out.append(f'''<div class="rb{' flip' if i%2 else ''} rv"><div class="rb-t"><h2 class="h2">{h}</h2>
<div class="rb-ba"><div class="b"><span>지금까지</span><p>{b}</p></div><div class="a"><span>firstCRM에서는</span><p>{a}</p></div></div></div>
<div class="rb-m">{mock()}</div></div>''')
    return "".join(out)
def role_others(s):
    return "".join(f'<a class="ro rv" href="{{R}}roles/{k}.html"><b>{n}</b><span>{d}</span>{ARR}</a>' for k,n,d in ROLES if k != s)

def role_page(i, s, name):
    d = RDATA[s]
    sub = "".join(f'<a href="{{R}}roles/{k}.html"{" aria-current=page" if k==s else ""}>{n}</a>' for k,n,_ in ROLES)
    day = "".join(f'<li><b>{a}</b><p>{b}</p></li>' for a,b in d["day"])
    pn = {k:(n,ic) for k,n,ic,_ in PRODUCTS}
    uses = "".join(f'<div><b>{pn[u][0]}</b><p>{PDATA[u]["lede"]}</p><p style="margin-top:14px"><a class="link" href="{{R}}product/{u}.html">자세히 {ARR}</a></p></div>' for u in d["uses"])
    kv = {"director": rs_report, "consultant": rs_cti, "coordinator": rs_screen, "nurse": rs_pen}[s]
    pd = {k:(n,dd) for k,n,_,dd in PRODUCTS}
    idx = '<ol class="fidx rv">' + "".join(f'<li><b>{fx_ic(pd[u][0])}{pd[u][0]}</b><span class="d">{pd[u][1]}</span></li>' for u in d["uses"]) + '</ol>'
    if d.get("idx"): idx = '<ol class="fidx rv">' + "".join(f'<li><b>{fx_ic(t)}{t}</b><span class="d">{x}</span></li>' for t,x in d["idx"]) + '</ol>'
    body = f'''<section class="fh2"><div class="wrap">
 <div class="fh2-top rise"><div><div class="fh2-crumb"><a href="{{R}}roles/director.html">직무별 활용</a><span>/</span><b>{name}</b></div><h1 class="h1">{d["h"]}</h1></div>
  <div class="fh2-r"><p class="lede">{d["lede"]}</p><div class="cta"><a class="btn btn-navy" href="{{R}}demo.html">시연 신청 {ARR}</a></div></div></div>
 <div class="fh2-kv rise2"><div class="kv-in">{kv()}</div></div>
 {idx}
</div></section>
<section class="sec rb-sec"><div class="wrap">{rben_rows(s)}</div></section>
<section class="sec tight ro-sec"><div class="wrap"><h2 class="h2 ro-h">다른 직무도 확인해 보세요</h2><div class="ros">{role_others(s)}</div></div></section>
{cta_band()}'''
    page(f"roles/{s}.html", f"{name} — firstCRM", d["lede"], "roles", body)

# ---------------------------------------------------------------- pricing / onboarding / support / demo
def faq(items): return '<div class="faq">' + "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in items) + '</div>'

def pricing():
    steps = [("시연 신청","병원 정보와 연락처를 남겨 주세요."),("상담 · 시연","병원 환경을 듣고 실제 화면으로 보여 드립니다."),("데이터 이관 · 설정","쓰던 CRM에서 데이터를 받으면 일주일 안에 옮기고 계정을 만듭니다."),("교육 · 사용 시작","직무별로 사용법을 안내하고, 매뉴얼로 이어서 돕습니다.")]
    grp = [("front","원무",["예약현황 · 접수현황 · 온라인 예약","전화 · CTI 수신 팝업 · 통화목록","수납 · 처방전 · DUR"]),
           ("clinic","진료",["상담 · 펜 · 사진 · 텍스트 · 관리 차트","전자서명 · 네모닉 출력"]),
           ("marketing","마케팅",["예약 · 시술 후 · 재방문 안내 문자","문자 설정 · 문자 여정 세팅","문자검색 · 수신거부 · 통계"])]
    gi = {"front":"call","clinic":"pen","marketing":"msg"}
    groups = "".join(f'<div class="pg"><a class="pg-h" href="{{R}}product/{k}.html">{fx_ic(n)}<b>{n}</b><span>{ARR}</span></a><ul>' + "".join(f"<li>{CK}{x}</li>" for x in xs) + '</ul></div>' for k,n,xs in grp)
    free = [("call","전화 회선 무제한","CTI 회선 수 제한 없이"),("img","사진 저장 무제한","클라우드에 보관"),("srch","설치 없음","브라우저로 바로 사용"),("card","가입비 없음","월 요금만")]
    fidx = '<ol class="fidx rv">' + "".join(f'<li><b>{fx_ic(n) if n in FX_MAP else ""}{n}</b><span class="d">{d}</span></li>' for _,n,d in free) + '</ol>'
    extra = [("msg","문자 · 알림톡 발송",'발송 건당 실비'),("print","네모닉 메모 프린터","장비 별도 구매"),("ai","홈페이지 · AI 상담봇",'1stSTUDIO 별도 요금 <a class="link" href="/studio/#plans">요금 보기</a>')]
    ex = "".join(f'<div class="px rv"><span class="px-i">{fx_ic(n) if n in FX_MAP else ""}</span><b>{n}</b><p>{d}</p></div>' for _,n,d in extra)
    body = f'''<section class="fh2 ob-top" id="onboarding"><div class="wrap">
 <div class="rise pr-top"><div class="fh2-crumb"><b>요금 · 도입</b></div><h1 class="h1">바꾸는 부담은<br>저희가 덜어 드립니다.</h1><p class="lede">시연부터 데이터 이관, 교육까지. 상담실 업무를 멈추지 않고 옮겨 갑니다.</p></div>
 <ol class="steps rise2">{"".join(f"<li><b>{a}</b><p>{b}</p></li>" for a,b in steps)}</ol>
</div></section>
<section class="fh2 pr-main" id="pricing"><div class="wrap">
 <div class="fh2-kv rv pkv"><div class="pp-l"><div class="pp-k">월 요금제</div><div class="pp-amt">20만원<small>/ 월 · VAT 별도</small></div>
   <div class="pp-tags"><span>가입비 없음</span><span>설치 없음</span><span>기본 기능 모두 포함</span></div></div>
  <div class="pp-r"><div class="pp-rh">월 요금에 모두 들어 있어요</div>{groups}</div></div>
 {fidx}
</div></section>
<section class="sec fsec pr-sec"><div class="wrap"><div class="fs-h rv"><span class="fs-lb">추가 기능</span><h2 class="h2">문자 세팅은 무료,<br>AI 기능만 더해서 쓰세요</h2></div>
 <div class="pai rv"><div class="pai-l"><div class="pai-t">{fx_ic("AI 현황 분석")}<b>AI 고객관리</b><em class="beta">BETA</em></div>
  <p>문자 설정은 직접 하시면 무료예요. AI가 병원 상황을 분석하고, 세팅과 리포트를 대신 만들어 주는 부분만 유료예요.</p>
  <ul><li>{CK}AI 현황 분석 · 이탈 구간 찾기</li><li>{CK}AI 문자 세팅 추천 · A/B 설계 · 문구 추천</li><li>{CK}AI 캠페인 결과 리포트</li></ul>
  <a class="link" href="{{R}}product/marketing.html">기능 자세히 {ARR}</a></div>
  <div class="pai-r"><span class="pai-k">AI 기능만 추가</span><div class="pai-amt">+4만원<small>/ 월 · VAT 별도</small></div>
  <ul class="pai-n"><li>AI 기능을 쓰기 시작한 달부터</li><li>사용량 한도 없음</li><li>문자 설정 · 세팅은 기본 요금에 포함(무료)</li><li>문자 · 알림톡 발송비는 실비 별도</li></ul></div></div>
</div></section>
<section class="sec fsec pr-sec pr-nt"><div class="wrap"><div class="fs-h rv"><span class="fs-lb">별도 비용</span><h2 class="h2">따로 드는 비용은<br>이것뿐이에요</h2></div><div class="pxs">{ex}</div></div></section>
<section class="sec fsec pr-sec"><div class="wrap"><div class="fs-h rv"><span class="fs-lb">자주 묻는 질문</span><h2 class="h2">요금 · 도입 질문</h2></div>
 <div class="rv">{faq([("직원 수나 PC 수에 따라 요금이 달라지나요?","기본 요금으로 ID 20개까지 쓸 수 있습니다. 더 필요하시면 추가 요금은 상담 때 안내해 드립니다."),("가입비나 설치비가 있나요?","가입비는 없습니다. 설치 없이 브라우저로 사용합니다."),("AI 고객관리도 월 요금에 들어 있나요?","문자 설정과 세팅은 기본 요금에 들어 있어 무료입니다. AI 현황 분석 · 세팅 추천 · 결과 리포트 같은 AI 기능을 쓸 때만 월 4만 원(VAT 별도)이 더해집니다. 쓰기 시작한 달부터 청구되고 사용량 한도는 없습니다."),("문자 발송비는 어떻게 계산되나요?","보낸 건수만큼 실비로 청구됩니다. 자세한 내용은 CRM 안에서 확인하실 수 있습니다."),("지금 쓰는 프로그램의 데이터를 옮길 수 있나요?","네. 지금 쓰는 CRM에서 데이터를 받으면 일주일 안에 옮겨 드립니다."),("설치가 필요한가요?","설치 없이 브라우저로 접속합니다. 전화 연동은 시연 때 병원 전화 환경을 확인합니다."),("태블릿은 어떤 걸 써야 하나요?","태블릿 앱은 안드로이드 기기에서만 제공합니다. 안드로이드 태블릿이라면 어떤 기기든 쓰실 수 있습니다."),("직원 교육은 어떻게 하나요?","도입 시 직무별로 사용법을 안내하고, 사용 매뉴얼로 이어서 돕습니다."),("병원 밖에서도 볼 수 있나요?","클라우드라 권한이 있는 계정은 병원 밖에서도 접속할 수 있습니다. 접속 범위는 보안 설정으로 정합니다.")])}</div>
</div></section>{cta_band()}'''
    page("pricing.html", "요금 · 도입 — firstCRM", "월 20만원 단일 요금. 가입비 · 설치 없음. 시연부터 데이터 이관 · 교육까지 도입 과정과 보안 · 연동 안내.", "pricing", body)

def onboarding():
    """12/10 도입 안내는 요금 페이지(요금 · 도입)로 합침 — 옛 주소는 넘겨준다"""
    (OUT / "onboarding.html").write_text('<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>요금 · 도입 — firstCRM</title>'
        f'<link rel="canonical" href="{SITE}pricing.html"><meta name="robots" content="noindex,follow"><meta http-equiv="refresh" content="0; url=pricing.html#onboarding">'
        '</head><body><p><a href="pricing.html#onboarding">요금 · 도입 페이지로 옮겼어요 →</a></p></body></html>', encoding="utf-8")

def support():
    body = f'''<section class="phero"><div class="wrap rise"><div class="kicker">고객지원</div><h1 class="h1">쓰다가 막히면,<br>바로 물어보세요<span class="dot">.</span></h1><p class="lede">이미 firstCRM을 쓰고 계신 병원을 위한 페이지입니다.</p></div></section>
<section class="sec"><div class="wrap"><div class="specs">
<div id="manual"><b>사용 매뉴얼</b><p>화면별 사용법을 찾아보세요.</p><p style="margin-top:14px"><a class="link" href="news.html#manual">매뉴얼 열기 {ARR}</a></p></div>
<div><b>전화 상담</b><p>평일 09:00 ~ 18:00</p><p style="margin-top:14px;font-size:24px;font-weight:800;color:var(--ink)">{TEL}</p></div>
<div><b>원격 지원</b><p>상담원이 화면을 보며 도와드립니다. <span class="todo">방법 확인</span></p></div>
</div></div></section>'''
    page("support.html", "고객지원 — firstCRM", "firstCRM 사용 매뉴얼과 고객지원 연락처.", "support", body)


def legal():
    body = (ROOT / "src/privacy_body.html").read_text(encoding="utf-8")
    page("privacy.html", "개인정보 처리방침 — firstCRM", "(주)인에이블소프트 개인정보 처리방침.", "legal",
      f'<section class="phero"><div class="wrap rise"><h1 class="h1">개인정보 처리방침</h1></div></section><section class="sec"><div class="wrap lg">{body}</div></section>')

def notfound():
    body = f'''<section class="nf"><div class="wrap nf-in rise">
<div class="nf-n" aria-hidden="true">404</div>
<h1 class="h1">찾으시는 페이지가 없어요<span class="dot">.</span></h1>
<p class="lede">주소가 바뀌었거나 없어진 페이지예요.<br>아래에서 원하시는 곳으로 이동해 주세요.</p>
<div class="nf-bt"><a class="btn btn-navy" href="index.html">홈으로 {ARR}</a><a class="btn btn-line" href="news.html">제품소식</a><a class="btn btn-line" href="demo.html">시연 신청</a></div>
<p class="nf-tel">도움이 필요하시면 <a href="tel:{TEL.replace('-','')}">{TEL}</a> (평일 09:00 ~ 18:00)</p>
</div></section>'''
    page("404.html", "페이지를 찾을 수 없어요 — firstCRM", "요청하신 페이지를 찾을 수 없습니다.", "nf", body)
    SITEMAP.remove(SITE + "404.html")
    f = OUT / "404.html"; h = f.read_text(encoding="utf-8")
    h = _re.sub(r'(href|src)="(?!https?:|/|#|mailto:|tel:|data:)', r'\1="/', h)   # 어느 주소에서 떠도 깨지지 않게 절대 경로
    h = h.replace('<head>', '<head><meta name="robots" content="noindex">', 1)
    f.write_text(h, encoding="utf-8")

def webp_images():
    """제품소식 매뉴얼 그림을 WebP로 — 원본(shots/news/img)은 두고 사이트에는 .webp만 낸다. 변환본은 .cache/webp 에 남겨 다시 만들지 않는다."""
    from PIL import Image
    src, cache, dst = ROOT / "shots/news/img", ROOT / ".cache/webp", OUT / "shots/news/img"
    cache.mkdir(parents=True, exist_ok=True)
    n = 0
    for f in sorted(src.iterdir()):
        if f.suffix.lower() not in (".png", ".jpg", ".jpeg"): continue
        w = cache / (f.stem + ".webp")
        if not w.exists() or w.stat().st_mtime < f.stat().st_mtime:
            im = Image.open(f)
            if im.width > 1600: im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
            im.save(w, "WEBP", quality=82, method=6); n += 1
        shutil.copy(w, dst / w.name)
        (dst / f.name).unlink(missing_ok=True)
    return n


def demo():
    req = '<i class="rq" aria-hidden="true"></i>'
    ic_tel = '<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
    ic_scr = '<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M3 5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-6v2h3v2H8v-2h3v-2H5a2 2 0 0 1-2-2z"/></svg>'
    body = f'''<section class="dm"><div class="wrap dm-in">
<div class="dm-l rise"><h1 class="h1">firstCRM 도입을<br>고민 중이신가요?</h1>
 <p class="lede dm-lede">간단한 컨설팅을 받아보세요.</p>
 <p class="dm-note">* 전화 · 방문이 어려우시면 문자나 카카오톡으로도 상담해 드려요.<br>* 성형외과 · 피부과 의원에 맞춰 만들었어요.</p>
 <div class="dm-bt"><a class="dm-kk" href="{KAKAO}" target="_blank" rel="noopener">{KAKAO_ICO} 카카오톡으로 먼저 물어보기</a>
 <a class="dm-call" href="tel:{TEL.replace('-','')}">{ic_tel} 대표전화 {TEL}</a></div>
</div>
<form class="dm-f rv" data-demo>
 <input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0">
 <label class="dfd"><span>성함{req}</span><input required autocomplete="name"></label>
 <label class="dfd"><span>병원명_지역명 (개원 예정인 경우, 개원예정){req}</span><input required autocomplete="organization" placeholder="예: 퍼스트성형외과_강남"></label>
 <div class="dfd"><span>휴대폰 번호{req}</span><div class="ph3"><input required inputmode="numeric" maxlength="3" aria-label="앞자리" value="010"><i>-</i><input required inputmode="numeric" maxlength="4" aria-label="가운데"><i>-</i><input required inputmode="numeric" maxlength="4" aria-label="끝자리"></div></div>
 <label class="dfd"><span>연락(통화) 가능 시간 (예: 모두, 오전 OO시, 오후 OO시){req}</span><input required></label>
 <label class="dfd"><span>이메일 주소{req}</span><input type="email" required autocomplete="email"></label>
 <label class="dfd"><span>직무{req}</span><select required><option value="">(선택)</option><option>대표원장</option><option>상담실장</option><option>코디네이터 · 데스크</option><option>간호 · 피부관리</option><option>기타</option></select></label>
 <label class="dfd"><span>지금 쓰는 프로그램</span><select><option value="">(선택)</option><option>닥터팔레트</option><option>KOS</option><option>베가스CRM</option><option>스마트닥터</option><option>스마트 CRM</option><option>엑셀 · 종이</option><option>개원 준비 중</option><option>기타</option><option>없음</option></select></label>
 <label class="dfd"><span>firstCRM을 알게 된 경로{req}</span><select required><option value="">(선택)</option><option>검색</option><option>지인 추천</option><option>블로그 · SNS</option><option>세미나 · 행사</option><option>1stSTUDIO</option><option>기타</option></select></label>
 <label class="dfd"><span>궁금한 점</span><textarea placeholder="예: 전화 연동, 데이터 이관, AI 고객관리"></textarea></label>
 <label class="cb dm-agree"><input type="checkbox" required><span>개인정보 수집 · 이용에 동의합니다. <a class="link" href="privacy.html" target="_blank" rel="noopener">내용 보기</a></span></label>
 <label class="cb dm-agree"><input type="checkbox" required data-guard><span>로봇이 아닙니다.</span></label>
 <button class="btn btn-blue dm-sub" type="submit">시연 신청하기 {ARR}</button>
</form></div></section><script src="/guard.js?v=1"></script>'''
    page("demo.html", "시연 신청 — firstCRM", "firstCRM 시연 신청. 병원 환경에 맞춰 실제 화면으로 보여 드립니다.", "demo", body)

# ---------------------------------------------------------------- build
def seo_files():
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
    today = time.strftime("%Y-%m-%d")
    urls = "".join(f"<url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in SITEMAP)
    # 12/31 옛 대표 칼럼 — 목록과, 잡지를 찍은 그림이 아니라 글자로 된 글만 넣는다(그림뿐인 글은 검색 · AI가 읽을 것이 없다)
    urls += f"<url><loc>{SITE}column/</loc></url>"
    for f in sorted((OUT / "column").glob("*/index.html")):
        m = _re.search(r"<article>(.*?)</article>", f.read_text(encoding="utf-8"), _re.S)
        if m and len(_txt(m.group(1))) >= 400: urls += f"<url><loc>{SITE}column/{f.parent.name}/</loc></url>"
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding="utf-8")
    if (ROOT / "src/og.png").exists(): shutil.copy(ROOT / "src/og.png", OUT / "og.png")
    (OUT / "llms.txt").write_text(f"""# firstCRM (1stCRM)

> 성형외과 · 피부과 상담실을 위한 클라우드 CRM. 전화(CTI) · 예약 · 접수 · 상담 차트 · 수납 · 문자를 한 화면에서 쓰고, AI 고객관리(베타)가 고객이 빠지는 구간을 찾아 문자 세팅을 추천합니다. 운영사 (주)인에이블소프트.

## 요금
- 요금제는 하나: 월 20만원(VAT 별도). 가입비 없음, 설치 없음(브라우저로 사용), 기본 기능 모두 포함.
- 전화(CTI) 회선 무제한, 사진 저장 무제한. 계정(ID)은 기본 20개까지, 더 필요하면 추가 요금은 상담 때 안내.
- 문자 설정 · 문자 여정 세팅은 기본 요금에 포함. AI 고객관리(베타)의 AI 기능만 월 4만원(VAT 별도) 추가, 쓰기 시작한 달부터, 사용량 한도 없음.
- 별도 비용: 문자 · 알림톡 발송비(건당 실비), 네모닉 메모 프린터(장비 구매), 홈페이지 · AI 상담봇(1stSTUDIO, 별도 요금).

## 주요 기능
- [원무]({SITE}product/front.html): 예약현황 · 접수현황 · 온라인 예약(네이버 · 카카오), 전화 CTI 수신 팝업 · 통화목록, 수납 · 처방전 · DUR
- [진료]({SITE}product/clinic.html): 상담 · 펜 · 사진 · 텍스트 · 관리 차트, 전자서명
- [마케팅]({SITE}product/marketing.html): 예약 · 시술 후 · 재방문 안내 문자, AI 현황 분석 · 이탈 구간 · 문자 세팅 추천(여정 · A/B · 문구) · 결과 리포트

## 직무별 활용
- [대표원장 · 경영]({SITE}roles/director.html)
- [상담실장]({SITE}roles/consultant.html)
- [코디네이터 · 데스크]({SITE}roles/coordinator.html)
- [간호 · 피부관리]({SITE}roles/nurse.html)

## 그 밖에
- [요금 · 도입 안내]({SITE}pricing.html) · [시연 신청]({SITE}demo.html)
- [블로그]({SITE}blog.html): 병원 홈페이지 · 클라우드 CRM · AI 상담에 대해 원장님이 자주 묻는 질문과 답
- [제품소식 · 사용 매뉴얼]({SITE}news.html): 기능별 사용 매뉴얼(글 · 영상), 세미나
- 대표전화 {TEL} · 카카오톡 상담 {KAKAO}
- 사이트 화면 속 이름 · 숫자는 모두 예시입니다.
""", encoding="utf-8")

if __name__ == "__main__":
    if OUT.exists(): shutil.rmtree(OUT)
    # 12/16 옛 enablesoft.co.kr 파일(칼럼 · 옛 자료실 · 그림 · track.js 등)을 먼저 깔고 새 사이트로 덮는다 — 옛 주소가 안 깨지게
    if (ROOT / "legacy").exists():
        shutil.copytree(ROOT / "legacy", OUT, ignore=shutil.ignore_patterns("CNAME", ".nojekyll", "README*"))
    (OUT / "assets").mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT / "src/site.css", OUT / "assets/site.css")
    shutil.copy(ROOT / "src/site.js", OUT / "assets/site.js")
    shutil.copytree(ROOT / "brand", OUT / "brand", dirs_exist_ok=True)
    shutil.copytree(ROOT / "shots", OUT / "shots", dirs_exist_ok=True); webp_images()
    home(); product_index()
    for i,(s,n,_,_) in enumerate(PRODUCTS): product_page(i, s, n)
    for i,(s,n,_) in enumerate(ROLES): role_page(i, s, n)
    roles_index(); news()
    pricing(); onboarding(); demo(); legal(); notfound()
    seo_files()
    print("\n".join(sorted(str(p.relative_to(OUT)) for p in OUT.rglob("*.html"))))
