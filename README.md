# firstCRM 랜딩 리뉴얼

(주)인에이블소프트 firstCRM 소개 사이트. 정적 사이트이며 `build.py`가 `site/`를 만든다.

## 이 저장소(1stcrm/enablesoft-renewal)에서
- `legacy/` : 옛 enablesoft.co.kr 파일 그대로(칼럼 · 옛 자료실 · 옛 매뉴얼 묶음 · 그림 · track.js 등). 빌드가 이것을 먼저 깔고 새 사이트로 덮는다. 옛 주소가 안 깨지게 지우지 말 것.
- 배포는 Vercel. `main`에 합치기 전까지 GitHub Pages가 옛 사이트를 계속 보여 준다. **도메인을 Vercel로 옮긴 뒤에** `main`에 합친다(먼저 합치면 Pages 화면이 깨진다).
- 매뉴얼 · 글은 `src/news/posts.json`과 `src/news/titles.py`에서 고치고 `python3 build.py`로 다시 만든다. `site/`나 `legacy/manual/`을 직접 고치지 않는다.

- 저장소 맨 위 `index.html` · `404.html` · `.nojekyll` 은 옛 GitHub Pages 주소(`1stcrm.github.io/enablesoft-renewal/…`)로 들어온 사람을 `enablesoft.co.kr`의 같은 자리로 넘긴다. 1stCRM 공지에 그 주소가 남아 있을 수 있으니 지우지 말 것. Vercel 배포(site/)와는 상관없다.

## 만들기
```
python3 build.py      # site/ 생성 (Pillow 필요: pip install pillow)
cd site && python3 -m http.server 4322
```
- `src/` : site.css, site.js, 개인정보 처리방침 본문(privacy_body.html), 제품소식 글(news/)
- `shots/` : 화면 이미지 (shots/news/img 는 원본, 빌드 때 WebP로 변환되어 site에 들어감)
- `brand/` : 로고·파비콘
- `site/` : 빌드 결과(배포 대상). 직접 고치지 말고 src/·build.py를 고친 뒤 다시 빌드한다.

## 배포 (Vercel)
- `vercel.json` 이 `site/` 를 정적 사이트로 올리고, `api/demo.mjs` 가 `/api/demo` 함수가 된다. 빌드 단계는 없다(`site/` 는 미리 만들어 커밋).
- 시연 신청 폼(`demo.html`)은 같은 도메인의 `/api/demo` 로 보내고, 함수가 어시미 “외부 알림” 봇(#39) postback 으로 전달한다.
- **환경 변수**(Vercel › Project › Settings › Environment Variables): `ASSIMI_POSTBACK_TOKEN` = 어시미 봇 #39 의 postback 연결 코드(`pb_…`).
  넣은 뒤 다시 배포해야 적용된다. 없으면 신청은 실패(503)로 돌려준다. 브라우저 코드 · 저장소에는 넣지 않는다.
  - 선택: `ASSIMI_POSTBACK_URL`(기본 `https://assimi.cofoundary.com/v1/bots/39/postback`) · `ALLOWED_ORIGINS`(다른 도메인에서도 받을 때 · 쉼표로 구분)
- 허용 출처는 함수가 떠 있는 바로 그 도메인이다. Vercel 이 주는 주소를 그대로 쓴다. 자체 도메인 연결은 선택(Vercel › Domains 에 붙이면 코드 변경 없이 동작).
- **옛 매뉴얼 주소**(`/manual/<글>/` · `/archive/<글>/`)는 새 글(`/news/…`)로 301 이동한다. 1stCRM 공지사항에 옛 주소가 박혀 있어서 꼭 지킨다. 목록은 `build.py`가 `src/news/posts.json`의 `src`를 보고 `vercel.json`의 `redirects`에 자동으로 쓴다(직접 고치지 말 것). 그러려면 이 사이트가 `enablesoft.co.kr` 도메인에 붙어 있어야 한다.
- 시험: `node test/demo.selftest.mjs` (가짜 어시미를 띄워 함수가 맞게 보내는지 확인)
