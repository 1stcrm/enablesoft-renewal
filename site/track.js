/* 방문 분석: 구글 애널리틱스 + 메타 픽셀. 번호를 바꾸려면 이 파일만 고치면 됩니다. */
(function(){
  var GA_ID = "G-PVMB4ZQWED";
  var META_PIXEL_ID = "2410453229727868";
  if (location.hostname !== "enablesoft.co.kr" && location.hostname !== "www.enablesoft.co.kr") return;
  var s = document.createElement("script"); s.async = true;
  s.src = "https://www.googletagmanager.com/gtag/js?id=" + GA_ID;
  document.head.appendChild(s);
  window.dataLayer = window.dataLayer || [];
  window.gtag = function(){ dataLayer.push(arguments); };
  gtag("js", new Date()); gtag("config", GA_ID);
  if (META_PIXEL_ID) {
    !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
    /* 자동 수집(버튼 글자, 신청서에 적은 이메일·전화 매칭)은 끈다: 방문과 신청 완료 횟수만 보낸다 */
    fbq("set", "autoConfig", false, META_PIXEL_ID);
    fbq("init", META_PIXEL_ID); fbq("track", "PageView");
  }
  /* 신청 완료 때 부르는 함수 */
  window.trackLead = function(kind){
    try { gtag("event", "generate_lead", { form_name: kind }); } catch(e){}
    try { if (window.fbq) fbq("track", "Lead", { content_name: kind }); } catch(e){}
  };
})();
