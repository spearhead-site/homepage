EMAIL = 'ygjung@spearhead.ai.kr'
body = '''<style>
.hero{background:var(--ow);padding:clamp(56px,7vw,104px) 0 clamp(72px,8vw,112px)}
.hero .g{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(40px,5vw,72px);align-items:center}
.hero h1{font-size:clamp(38px,4.4vw,60px);font-weight:700;line-height:1.22;letter-spacing:-0.04em}
.hero h1 small{display:block;font-size:.5em;font-weight:600;color:var(--mg);letter-spacing:-0.02em;margin-bottom:14px}
.hero .d{margin-top:28px;font-size:17.5px;line-height:1.8;color:#4A4A4A;max-width:480px}
.hero .lk{display:inline-flex;margin-top:36px;height:52px;align-items:center;padding:0 26px;background:var(--ch);color:var(--w);border-radius:4px;font-weight:500;font-size:15.5px}
.svtop{display:flex;justify-content:space-between;align-items:flex-end;gap:16px 24px;flex-wrap:wrap}
.svtop p{font-size:17px;color:var(--mg);max-width:520px}
.svc{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:48px}
.svc a{border:1px solid var(--ln);border-radius:10px;overflow:hidden;background:var(--w);transition:box-shadow .25s}
.svc a:hover{box-shadow:0 18px 40px -18px rgba(43,43,43,.3)}
.svc img{width:100%;aspect-ratio:16/10;object-fit:cover;display:block}
.svc .t{padding:24px 26px 28px}
.svc h3{font-size:21px;font-weight:700;letter-spacing:-0.02em}
.svc p{margin-top:8px;font-size:15.5px;color:#4A4A4A}
.svc .go{display:inline-block;margin-top:18px;font-size:14.5px;font-weight:600;border-bottom:1px solid currentColor}
.exp2{margin-top:48px}
.exp2 .eh,.exp2 .eg{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:8px clamp(32px,5vw,80px)}
.exp2 .eh{font-size:15px;font-weight:600;color:var(--mg);padding-bottom:12px}
.exp2 .eg{border-top:1px solid #CFCBC4;padding:20px 0}
.exp2 .eg:last-of-type{border-bottom:1px solid #CFCBC4}
.exp2 .ec{font-size:18px;font-weight:700;letter-spacing:-0.02em}
.exp2 li{font-size:16.5px;color:#3A3A3A;padding:4px 0 4px 16px;position:relative}
.exp2 li::before{content:"";position:absolute;left:0;top:18px;width:6px;height:1px;background:var(--ch)}
.exp2 .fn{margin-top:14px;font-size:13.5px;color:var(--mg)}
@media(max-width:900px){.exp2 .eh{display:none}.exp2 .eg{grid-template-columns:minmax(0,1fr)}}
.exp{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:40px clamp(32px,5vw,80px);margin-top:48px}
.exp h3{font-size:15px;font-weight:600;color:var(--mg);margin-bottom:12px}
.exp ul li{font-size:17px;padding:14px 0;border-top:1px solid #D9D5CF}
.exp ul li:last-child{border-bottom:1px solid #D9D5CF}
.stg li{display:grid;grid-template-columns:96px minmax(0,1fr);gap:16px;padding:14px 0;border-top:1px solid #D9D5CF}
.stg li:last-child{border-bottom:1px solid #D9D5CF}
.stg b{font-size:17px;font-weight:700}
.stg p{font-size:16.5px;color:#3A3A3A}
.exp .fn{margin-top:14px;font-size:13.5px;color:var(--mg)}
@media(max-width:900px){.exp{grid-template-columns:minmax(0,1fr)}}
@media(max-width:480px){.stg li{grid-template-columns:minmax(0,1fr);gap:2px}}
.people{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:24px;margin-top:48px}
.person{background:var(--w);border:1px solid var(--ln);border-radius:10px;padding:clamp(28px,3vw,40px)}
.person .pic{width:88px;height:88px;border-radius:50%;border:1px dashed #A8A39B;display:grid;place-items:center;font-size:12px;color:#8A857D}
.person .r{margin-top:20px;font-size:14px;color:var(--mg)}
.person .nm{margin-top:4px;font-size:22px;font-weight:700}
.person .cols{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px 40px;margin-top:24px}
.person h4{font-size:14px;font-weight:500;color:var(--mg);margin-bottom:6px}
.person li{font-size:15.5px;padding:8px 0;border-bottom:1px solid var(--ln)}
.person li span{display:block;font-size:14px;color:var(--mg)}
.person .fn{margin-top:14px;font-size:13px;color:var(--mg)}
.ct{background:var(--ch);color:var(--w)}
.kk{position:fixed;right:24px;bottom:24px;z-index:60;display:flex;align-items:center;gap:8px;height:52px;padding:0 20px 0 16px;border-radius:26px;background:#FEE500;color:#191919;font-size:15px;font-weight:600;text-decoration:none;box-shadow:0 4px 14px rgba(0,0,0,.18)}
.kk:hover{background:#F5DC00}
@media(max-width:560px){.kk{right:16px;bottom:16px;height:48px;padding:0 16px 0 13px;font-size:14px}}
.ct .cl{margin-top:48px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:32px clamp(32px,5vw,80px);border-top:1px solid #4A4A4A;padding-top:32px}
.ct dt{font-size:14px;color:#A8A39B}
.ct dd{margin-top:10px;font-size:clamp(18px,1.6vw,22px);font-weight:500;word-break:keep-all}
.ct dd a{color:var(--w);text-decoration:underline;text-underline-offset:5px;text-decoration-thickness:1px}
.ct dd a:hover{text-decoration-thickness:2px}
.ct .tbd{border-color:#6B6B6B;color:#A8A39B;font-size:15px;font-weight:400}
@media(max-width:980px){.hero .g{grid-template-columns:minmax(0,1fr)}}
@media(max-width:900px){.svc,.people,.person .cols,.ct .cl{grid-template-columns:minmax(0,1fr)}}
</style>

<section class="vh" id="top" aria-label="첫 화면">
 <video class="hv" src="assets/video/hero2.mp4" poster="assets/img/hero2-v.jpg" autoplay muted loop playsinline preload="auto" aria-hidden="true"></video>
 <script>(function(){var v=document.querySelector('.hv'),c=navigator.connection;if(c&&c.saveData){v.removeAttribute('autoplay');v.preload='none';v.pause();}})();</script>
 <div class="wrap">
  <h1>See What<br>Investors See</h1>
  <p class="d">스피어헤드 컨설팅은 초기·성장 기업의 투자 유치 준비, AI 전환, 사업성 검증을 돕는 경영 컨설팅 회사입니다.</p>
 </div>
</section>

<section class="sec" id="services">
 <div class="wrap">
  <h2 class="h2">서비스</h2>
  <div class="pcards">
   <a class="pcard" href="#ir"><img src="assets/img/present.jpg" alt=""><div class="t"><h3>IR 컨설팅</h3><p class="en">IR Consulting</p><p class="s">IR 분석 및 고도화, 피치덱 강화</p><span class="go">자세히 보기</span></div></a>
   <a class="pcard" href="#ax"><img src="assets/img/analysis.jpg" alt=""><div class="t"><h3>AX 컨설팅</h3><p class="en">AI Transformation</p><p class="s">AI 활용 진단, 적용 설계, 조직 재설계</p><span class="go">자세히 보기</span></div></a>
   <a class="pcard" href="#market"><img src="assets/img/meeting.jpg" alt=""><div class="t"><h3>시장조사·사업성 검증</h3><p class="en">Market Research</p><p class="s">시장 규모, 경쟁사, 고객 설문·인터뷰</p><span class="go">자세히 보기</span></div></a>
  </div>
 </div>
</section>

''' + '<div id="ir">' + SECTIONS['ir'] + '</div><div id="ax">' + SECTIONS['ax'] + '</div><div id="market">' + SECTIONS['market'] + '</div>' + '''
<section class="sec ow" id="team">
 <div class="wrap">
  <h2 class="h2">주요 수행 이력</h2>
  <div class="exp2">
   <div class="eh"><span>수행 기관</span><span>주요 수행</span></div>
   <div class="eg">
    <p class="ec">경영컨설팅사</p>
    <ul>
     <li>엔젤·시드~시리즈 B·C 단계 IR 자료 다수 검토</li>
     <li>시리즈A 기업 IR 덱 전체 리디자인, 이후 50억 원 유치(2023년 하반기)</li>
     <li>프리IPO 기업 경영 컨설팅, 이후 상장</li>
    </ul>
   </div>
   <div class="eg">
    <p class="ec">대전 소재 액셀러레이터(AC)</p>
    <ul>
     <li>액셀러레이팅 사업 운영</li>
     <li>보육기업 선발</li>
    </ul>
   </div>
   <p class="fn">수행 기업명은 비밀유지 원칙에 따라 비공개</p>
  </div>
 </div>
</section>

<a class="kk" href="https://pf.kakao.com/_sYBxmX/chat" target="_blank" rel="noopener" aria-label="카카오톡 1:1 채팅 문의"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3C6.5 3 2 6.6 2 11c0 2.8 1.8 5.3 4.6 6.7l-1 3.6c-.1.3.3.6.6.4l4.2-2.8c.5.1 1 .1 1.6.1 5.5 0 10-3.6 10-8S17.5 3 12 3z" fill="#191919"/></svg>카카오톡 문의</a>
<section class="sec ct" id="contact">
 <div class="wrap">
  <h2 class="h2">문의</h2>
  <dl class="cl">
   <div><dt>이메일</dt><dd>''' + (f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else '<span class="tbd">미정</span>') + '''</dd></div>
   <div><dt>카카오톡</dt><dd><a href="https://pf.kakao.com/_sYBxmX/chat" target="_blank" rel="noopener">1:1 채팅 문의</a></dd></div>
   <div><dt>주소</dt><dd>대전광역시 서구 둔지로 60, 4층 455호(둔산동)</dd></div>
  </dl>
 </div>
</section>
'''

js = '''<dialog class="lb" id="lb" aria-label="결과물 크게 보기">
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
 document.querySelectorAll('[data-lb]').forEach(a=>a.addEventListener('click',e=>{
  e.preventDefault();list=[...document.querySelectorAll('[data-lb="'+a.dataset.lb+'"]')];k=list.indexOf(a);show();
  if(d.showModal)d.showModal();else window.open(a.href,'_blank');
 }));
 document.getElementById('lbx').addEventListener('click',()=>d.close());
 document.getElementById('lbp').addEventListener('click',()=>{k=(k-1+list.length)%list.length;show()});
 document.getElementById('lbn').addEventListener('click',()=>{k=(k+1)%list.length;show()});
 d.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'){k=(k-1+list.length)%list.length;show()}if(e.key==='ArrowRight'){k=(k+1)%list.length;show()}});
 d.addEventListener('click',e=>{if(e.target.classList.contains('stage'))d.close()});
}
</script>
'''

body = body
page('index.html', '스피어헤드 컨설팅 | SPEARHEAD', '초기·성장 기업 경영 컨설팅. IR 컨설팅, AX 컨설팅, 시장조사·사업성 검증.', 'index.html', body, extra_js=js)
