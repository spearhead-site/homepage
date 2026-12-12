# 예비창업자 전용 페이지: mvp-check.html (주소 /mvp-check)
# 신청 폼 접수처: FORM_ACTION에 접수 주소(예: Formspree https://formspree.io/f/xxxx)를 넣으면 실제 접수됨.
# 비어 있으면 제출 시 카카오톡·이메일 안내만 표시.
FORM_ACTION = ''
KAKAO = 'https://pf.kakao.com/_sYBxmX/chat'
EMAIL_TO = 'ygjung@spearhead.ai.kr'
PDF_URL = ''   # 상세 안내 PDF 주소. 비어 있으면 링크 숨김 (예: files/spearhead_prestartup_market_validation.pdf)

ICON = {
 'plan': '<svg width="28" height="28" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="5" y="3.5" width="18" height="21" rx="2"/><path d="M9.5 10h9M9.5 14.5h9M9.5 19h5"/></svg>',
 'run': '<svg width="28" height="28" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M5 23V13M11.5 23V8M18 23v-7M24 23V5"/><path d="M3 23.5h23"/></svg>',
 'report': '<svg width="28" height="28" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M7 3.5h10l5 5v16H7z"/><path d="M17 3.5v5h5M11 15l2.5 2.5L18 13"/></svg>',
}
CHECK = '<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="10" fill="#2B2B2B"/><path d="M5.8 10.2l2.8 2.8 5.6-5.8" fill="none" stroke="#fff" stroke-width="1.8"/></svg>'

plans = [
 ('라이트', False, ['100명 · 9문항', '공개자료 시장 규모 · 경쟁사 5개', '응답 분포 · 성공 기준 충족 여부', '요약 리포트 + 슬라이드 3장', '결과 설명 미팅 30분', '약 7영업일', '49만 원']),
 ('스탠다드', False, ['200명 · 19문항', '라이트 전체 + 대체재 비교 · 경쟁 서비스 리뷰 분석', '라이트 전체 + 교차분석 · 가격 민감도(PSM) · 주관식 불만 유형화', '리포트 15p + 슬라이드 5장', '결과 설명 미팅 · 수정 1회', '약 10영업일', '99만 원']),
 ('프리미엄', False, ['2회 조사: 1차 200명 탐색 → 아이템 보정 → 2차 300명 검증 (각 19문항 · 타깃 조건 지정)', '스탠다드와 동일', '스탠다드 전체 + 1·2차 검증 전후 비교 · 세그먼트별 첫 고객 정의', '리포트 20p + 슬라이드 7장 (검증 전후 비교 장표 포함)', '결과 설명 미팅 · 수정 2회 · 30일 후속 질의', '약 20영업일', '190만 원']),
]
rowlabels = ['설문', '조사', '분석', '결과물', '지원', '기간', '가격 (VAT 포함)']
plan_html = ''
for name, rec, vals in plans:
    rows = ''.join(f'<div class="r{" pr" if lab.startswith("가격") else ""}"><dt>{lab}</dt><dd>{v}</dd></div>' for lab, v in zip(rowlabels, vals))
    plan_html += f'''<article class="pl{" rec" if rec else ""}">
   <div class="ph2"><h3>{name}</h3>{'<span class="tag">추천</span>' if rec else ''}</div>
   <dl>{rows}</dl>
   <a class="pick" href="{KAKAO}" target="_blank" rel="noopener">이 구성으로 상담</a>
  </article>'''

results = [
 (['mvp-1', 'mvp-5'], '시장검증 리포트', '10~20p'),
 (['mvp-2', 'mvp-6'], '발표용 슬라이드', '3~7장 · 발표자료에 바로 삽입'),
 (['mvp-3', 'mvp-7'], '설문 결과 요약', '문항별 응답 분포 · 교차분석'),
 (['mvp-4', 'mvp-8'], '다음 단계 진단', '추진 · 조건부 보류 · 보류'),
]
res_html = ''.join(f'<div class="rs"><div class="rh"><b>{t}</b><span>{s}</span></div>' + ''.join(f'<a class="im" href="assets/rep/{k}.jpg" data-lb="mvp" data-cap="{t}"><img src="assets/rep/{k}-t.jpg" alt="{t} 예시 {i+1}" loading="lazy"><span class="zoom">크게 보기</span></a>' for i, k in enumerate(ks)) + '</div>' for ks, t, s in results)

pdf_link = f'<a href="{PDF_URL}" target="_blank" rel="noopener">상세 안내 PDF</a> · ' if PDF_URL else ''

css = '''<style>
.mh .in{height:68px}
.mh .lg{display:flex;align-items:center;gap:10px;font-weight:700;letter-spacing:.18em;font-size:15px}
.mh .lg .s2{fill:#5E5E5E}.mh .lg .s3{fill:#2B2B2B}
.btn{display:inline-flex;align-items:center;justify-content:center;height:52px;padding:0 26px;border-radius:4px;font-weight:600;font-size:16px;border:1.5px solid transparent;cursor:pointer;font-family:inherit}
.btn.p{background:var(--rd);color:#fff}.btn.p:hover{background:#B91F33}
.btn.o{border-color:var(--ch);color:var(--ch);background:transparent}.btn.o:hover{background:var(--ch);color:#fff}
.mh .btn{height:40px;padding:0 18px;font-size:14.5px}
.mv-hero{background:var(--ow);padding:clamp(56px,7vw,96px) 0 clamp(64px,8vw,104px)}
.mv-hero .wrap{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(40px,6vw,88px);align-items:center}
.mv-hero .lb2{font-size:15px;font-weight:600;color:var(--rd)}
.mv-hero h1{margin-top:14px;font-size:clamp(36px,5vw,60px);line-height:1.18;font-weight:700;letter-spacing:-.04em}
.mv-hero .h1s{margin-top:16px;font-size:clamp(21px,2.2vw,27px);font-weight:600;letter-spacing:-.025em}
.mv-hero .sub{margin-top:12px;font-size:clamp(17px,1.6vw,20px);color:#4A4A4A}
.bdg{display:flex;flex-wrap:wrap;gap:8px;margin-top:28px}
.bdg span{font-size:14px;font-weight:600;padding:7px 14px;border:1px solid var(--ch);border-radius:999px;background:#fff}
.mv-hero .act{display:flex;flex-wrap:wrap;gap:12px;margin-top:36px}
.cover{justify-self:center;width:min(100%,380px);box-shadow:0 40px 70px -28px rgba(43,43,43,.45),0 0 0 1px rgba(43,43,43,.06);border-radius:4px;overflow:hidden}
.cover img{display:block;width:100%;height:auto}
.mv .sec{padding:clamp(72px,8vw,104px) 0}
.chk{margin-top:32px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.chk>li{display:flex;align-items:flex-start;gap:14px;padding:24px 22px;background:#fff;border:1px solid var(--ln);border-radius:8px}
.chk svg{flex:none;margin-top:3px}
.chk h3{font-size:18.5px;font-weight:700;line-height:1.4}
.chk ul{margin-top:10px;display:grid;gap:6px}
.chk ul li{position:relative;padding-left:12px;font-size:15px;line-height:1.55;color:#4A4A4A}
.chk ul li::before{content:"";position:absolute;left:0;top:.72em;width:4px;height:4px;border-radius:50%;background:#9A958E}
@media(max-width:900px){.chk{grid-template-columns:minmax(0,1fr)}}
.steps3{display:grid;grid-template-columns:1fr auto 1fr auto 1fr;gap:16px;align-items:stretch;margin-top:40px}
.st{border:1px solid var(--ln);border-radius:10px;padding:28px 26px 30px;background:#fff}
.st .no{display:flex;justify-content:space-between;align-items:center;color:var(--mg);font-size:14px;font-weight:600;letter-spacing:.04em}
.st h3{margin-top:18px;font-size:24px;font-weight:700;letter-spacing:-.02em}
.st p{margin-top:10px;font-size:15.5px;color:#4A4A4A;line-height:1.65}
.st.key{border:2px solid var(--rd);box-shadow:0 18px 40px -24px rgba(215,38,61,.45)}
.st.key .no{color:var(--rd)}
.ar{align-self:center;color:#B4B0AA;font-size:22px}
.note{margin-top:22px;font-size:15.5px;color:#4A4A4A;padding:16px 20px;background:var(--ow);border-radius:6px}
.mv .sec.ow .note{background:#fff}
.rsg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px;margin-top:36px}
.rs{display:block;position:relative;background:var(--ow);border-radius:10px;padding:18px 16px 16px;border-top:3px solid var(--ch)}
.rh{margin-bottom:14px}
.rs .im{display:block;position:relative;aspect-ratio:16/10;border-radius:8px;overflow:hidden;border:1px solid var(--ln);background:#F0EEEA}
.rs .im img{width:100%;height:100%;object-fit:cover;object-position:top;display:block}
.rs .zoom{position:absolute;right:10px;bottom:10px;font-size:12.5px;font-weight:600;background:var(--ch);color:#fff;padding:6px 10px;border-radius:4px;opacity:0;transition:opacity .2s}
.rs .im+.im{margin-top:10px}
.rs .im:hover .zoom,.rs .im:focus-visible .zoom{opacity:1}
.rs .rh b{display:block;font-size:17.5px}
.rs .rh span{display:block;margin-top:2px;font-size:14px;color:var(--mg)}
.exn{margin-top:18px;font-size:13.5px;color:var(--mg)}
.tg{margin-top:40px;background:none;border:0;border-bottom:1.5px solid var(--ch);padding:4px 2px;font-size:16.5px;font-weight:600;color:var(--ch);cursor:pointer;font-family:inherit}
.tg .cv{display:inline-block;transition:transform .2s;margin-left:4px}
.tg[aria-expanded=true] .cv{transform:rotate(180deg)}
.prc{margin-top:28px}
.prc[hidden]{display:none}
.prc .inc{font-size:15px;font-weight:600}
.pls{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:16px}
.pl{border:1px solid var(--ln);border-radius:10px;background:#fff;padding:24px 22px 22px;display:flex;flex-direction:column}
.pl.rec{border:2px solid var(--ch)}
.ph2{display:flex;align-items:center;justify-content:space-between}
.ph2 h3{font-size:21px;font-weight:700}
.tag{font-size:12.5px;font-weight:700;color:#fff;background:var(--rd);padding:4px 10px;border-radius:999px}
.pl dl{margin-top:16px;flex:1}
.pl .r{display:grid;grid-template-columns:92px minmax(0,1fr);gap:10px;padding:10px 0;border-top:1px solid var(--ln);font-size:14.5px;line-height:1.55}
.pl dt{color:var(--mg)}
.pl .pr dd{font-size:20px;font-weight:700}
.pick{margin-top:16px;height:46px;display:flex;align-items:center;justify-content:center;border-radius:4px;border:1.5px solid var(--ch);background:#fff;font-weight:600;font-size:15px;cursor:pointer;font-family:inherit;color:var(--ch)}
.pl.rec .pick,.pick:hover{background:var(--ch);color:#fff}
.sm{margin-top:18px;font-size:13.5px;color:var(--mg);line-height:1.8}
.ap{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(32px,6vw,88px);align-items:start}
.ap .side{font-size:15.5px;color:#4A4A4A;margin-top:18px;line-height:1.9}
.ap .side a{text-decoration:underline;text-underline-offset:4px}

.apb{background:#fff;border:1px solid var(--ln);border-radius:10px;padding:clamp(24px,3vw,36px)}
.flow{display:grid;grid-template-columns:1.7fr 1fr 1fr 1fr;gap:10px;counter-reset:f;list-style:none}
.flow li{counter-increment:f;padding:16px 16px 18px;background:var(--ow);border-radius:6px;font-size:15px;font-weight:600;line-height:1.5}
.flow li::before{content:"0" counter(f);display:block;font-size:12.5px;color:var(--rd);font-weight:700;margin-bottom:6px;letter-spacing:.04em}
@media(max-width:560px){.flow{grid-template-columns:minmax(0,1fr)}.flow li{display:flex;gap:12px;align-items:baseline;padding:12px 14px}.flow li::before{margin:0}}
.act2{display:flex;flex-wrap:wrap;align-items:center;gap:14px 22px;margin-top:28px}
.act2 .lb2{font-size:14.5px;color:var(--mg)}
.act2 .em{font-size:15.5px;text-decoration:underline;text-underline-offset:4px}
.apb .side{margin-top:20px;font-size:14.5px;color:var(--mg)}
form.f{display:grid;gap:18px;background:#fff;border:1px solid var(--ln);border-radius:10px;padding:clamp(24px,3vw,36px)}
.f label{display:grid;gap:8px;font-size:15px;font-weight:600}
.f label em{font-style:normal;font-weight:400;color:var(--mg);font-size:13.5px;margin-left:6px}
.f input[type=text],.f input[type=tel],.f select{height:50px;border:1px solid #CFCBC4;border-radius:4px;padding:0 14px;font:inherit;font-weight:400;font-size:16px;background:#fff;color:var(--ch)}
.f input:focus,.f select:focus{outline:2px solid var(--ch);outline-offset:0;border-color:var(--ch)}
.f .cs{display:flex;gap:10px;align-items:flex-start;font-size:15px;font-weight:600}
.cs input{margin-top:4px;width:18px;height:18px;accent-color:var(--ch)}
.f details{font-size:13.5px;color:var(--mg);margin-top:-8px}
.f details summary{cursor:pointer}
.f details p{margin-top:8px;line-height:1.8}
.f .btn{width:100%}
.ok{display:none;padding:22px;border-radius:8px;background:var(--ow);font-size:16px}
.ok b{display:block;font-size:18px;margin-bottom:6px}
.dis{border-top:1px solid var(--ln);padding:22px 0;font-size:13px;color:var(--mg);background:#fff}
.kk{position:fixed;right:24px;bottom:24px;z-index:60;display:flex;align-items:center;gap:8px;height:52px;padding:0 20px 0 16px;border-radius:26px;background:#FEE500;color:#191919;font-size:15px;font-weight:600;text-decoration:none;box-shadow:0 4px 14px rgba(0,0,0,.18)}
.kk:hover{background:#F5DC00}
@media(max-width:900px){
 .mv-hero .wrap,.ap{grid-template-columns:minmax(0,1fr)}
 .cover{width:min(64%,280px)}
 .steps3{grid-template-columns:minmax(0,1fr)}
 .ar{justify-self:center;transform:rotate(90deg)}
 .pls{grid-template-columns:minmax(0,1fr)}
 .rsg{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:14px;margin-right:calc(-1 * clamp(20px,5vw,56px));padding-right:clamp(20px,5vw,56px);padding-bottom:6px}
 .rs{flex:0 0 68%;scroll-snap-align:start}
 .mh .btn{display:none}
 .kk{right:16px;bottom:16px;height:48px;padding:0 16px 0 13px;font-size:14px}
}
</style>'''

body = css + f'''<header class="hd mh" id="hd">
 <div class="in">
  <a class="lg" href="./" aria-label="스피어헤드 컨설팅 홈">{LOGO}SPEARHEAD</a>
  <a class="btn p" href="{KAKAO}" target="_blank" rel="noopener">상담 신청</a>
 </div>
</header>
<main class="mv">
<section class="mv-hero">
 <div class="wrap">
  <div>
   <p class="lb2">예비창업자</p>
   <h1>시장조사 패키지</h1>
   <p class="h1s">MVP 전 시장조사 일괄 수행</p>
   <p class="sub">조사 설계 · 패널 설문 · 결과 리포트</p>
   <div class="bdg"><span>시장조사 설계</span><span>시장조사 수행</span><span>결과 리포트 제공</span></div>
   <div class="act"><a class="btn p" href="{KAKAO}" target="_blank" rel="noopener">무료 상담 신청</a><a class="btn o" href="#apply">신청 방법 보기</a></div>
  </div>
  <div class="cover"><img src="assets/rep/mvp-1.jpg" alt="시장검증 리포트 표지 예시" width="1240" height="1754"></div>
 </div>
</section>

<section class="sec">
 <div class="wrap">
  <h2 class="h2">이런 분께</h2>
  <ul class="chk">
   <li>{CHECK}<div><h3>아이템 수요 미확인</h3><ul><li>설문으로 실제 수요 확인</li><li>성공 기준 충족 여부 판단</li></ul></div></li>
   <li>{CHECK}<div><h3>판매 가격 근거 없음</h3><ul><li>지불 의향과 적정 가격대 확인</li><li>응답 데이터 기반 가격 결정</li></ul></div></li>
   <li>{CHECK}<div><h3>첫 고객 · MVP 범위 미정</h3><ul><li>첫 구매 고객층 특정</li><li>필수 기능과 덜어낼 기능 구분</li></ul></div></li>
  </ul>
 </div>
</section>

<section class="sec ow">
 <div class="wrap">
  <h2 class="h2">진행 단계</h2>
  <div class="steps3">
   <article class="st key"><div class="no">STEP 1{ICON['plan']}</div><h3>조사 설계</h3><p>검증 가설 · 조사 대상 · 문항 · 성공 기준 전부 설계 (1:1 상담)</p></article>
   <span class="ar" aria-hidden="true">→</span>
   <article class="st"><div class="no">STEP 2{ICON['run']}</div><h3>실행</h3><p>온라인 패널 설문 100~500명 · 공개자료 시장 · 경쟁 정리</p></article>
   <span class="ar" aria-hidden="true">→</span>
   <article class="st"><div class="no">STEP 3{ICON['report']}</div><h3>결과보고</h3><p>리포트 · 발표 슬라이드 · 결과 설명 미팅</p></article>
  </div>
  <p class="note">고객 준비물은 아이템 한 줄 · 상담 1회. 설계 · 패널 집행 · 분석 전부 스피어헤드</p>
 </div>
</section>

<section class="sec">
 <div class="wrap">
  <h2 class="h2">결과물</h2>
  <div class="rsg">{res_html}</div>
  <p class="exn">가상 아이템 기준 예시</p>
  <button type="button" class="tg" id="tg" aria-expanded="false" aria-controls="prc">구성 · 비용 보기 <span class="cv">▾</span></button>
  <div class="prc" id="prc" hidden>
   <p class="inc">전 구성 패널 설문 비용 포함</p>
   <div class="pls">{plan_html}</div>
   <p class="sm">계약서 · 결과보고서 · 검수확인서 · 세금계산서 또는 카드 매출전표</p>
  </div>
 </div>
</section>

<section class="sec ow" id="apply">
 <div class="wrap ap">
  <div>
   <h2 class="h2">상담 신청</h2>
  </div>
  <div class="apb">
   <ol class="flow"><li>아이템 한 줄 · 희망 구성 · 희망 일정 전달</li><li>상담</li><li>결제 안내</li><li>착수</li></ol>
   <div class="act2"><span class="lb2">이메일</span><a class="em" href="mailto:{EMAIL_TO}">{EMAIL_TO}</a></div>
   <p class="side">권장 일정: 결과 필요일 3주 전 신청{('<br>' + pdf_link.rstrip(' · ')) if PDF_URL else ''}</p>
  </div>
 </div>
</section>
<div class="dis"><div class="wrap">선정 · 투자 결과 보장 없음 · 패널 설문은 탐색적 검증 수준 · 사업계획서 대리 작성 없음 · 비밀유지 서약 후 진행</div></div>
</main>
<a class="kk" href="{KAKAO}" target="_blank" rel="noopener" aria-label="카카오톡 1:1 채팅 문의"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3C6.5 3 2 6.6 2 11c0 2.8 1.8 5.3 4.6 6.7l-1 3.6c-.1.3.3.6.6.4l4.2-2.8c.5.1 1 .1 1.6.1 5.5 0 10-3.6 10-8S17.5 3 12 3z" fill="#191919"/></svg>카카오톡 문의</a>
'''

mvjs = '''<dialog class="lb" id="lb" aria-label="결과물 크게 보기">
 <div class="in">
  <div class="top"><span id="lbc"></span><div class="nav2"><button type="button" id="lbp" aria-label="이전">이전</button><button type="button" id="lbn" aria-label="다음">다음</button><button type="button" id="lbx" aria-label="닫기">닫기</button></div></div>
  <div class="stage"><img id="lbi" alt=""></div>
 </div>
</dialog>
<script>
{
 const d=document.getElementById('lb'),img=document.getElementById('lbi'),cap=document.getElementById('lbc');
 let list=[],k=0;
 const show=()=>{const a=list[k];img.src=a.getAttribute('href');img.alt=a.dataset.cap+' 예시';cap.textContent=a.dataset.cap+'  ('+(k+1)+'/'+list.length+')';d.querySelector('.stage').scrollTop=0};
 document.querySelectorAll('[data-lb]').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();list=[...document.querySelectorAll('[data-lb="'+a.dataset.lb+'"]')];k=list.indexOf(a);show();if(d.showModal)d.showModal();else window.open(a.href,'_blank')}));
 document.getElementById('lbx').addEventListener('click',()=>d.close());
 document.getElementById('lbp').addEventListener('click',()=>{k=(k-1+list.length)%list.length;show()});
 document.getElementById('lbn').addEventListener('click',()=>{k=(k+1)%list.length;show()});
 d.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'){k=(k-1+list.length)%list.length;show()}if(e.key==='ArrowRight'){k=(k+1)%list.length;show()}});
 d.addEventListener('click',e=>{if(e.target.classList.contains('stage'))d.close()});

 const tg=document.getElementById('tg'),prc=document.getElementById('prc');
 tg.addEventListener('click',()=>{const o=prc.hidden;prc.hidden=!o;tg.setAttribute('aria-expanded',o)});
}
</script>
'''

foot = FOOT.split('<script>')[0].replace('{BLOG}', BLOG).replace('{YOUTUBE}', YOUTUBE)
html = (head('예비창업자 시장조사 | 스피어헤드 컨설팅', '예비창업자 MVP 전 시장조사. 조사 설계 · 온라인 패널 설문 · 결과 리포트 일괄 수행.', '/mvp-check')
        + '</head>\n<body>\n' + body + foot + mvjs + '</body>\n</html>\n')
(OUT / 'mvp-check.html').write_text(html, encoding='utf-8')
