body = '''<style>.mvb{display:flex;flex-direction:column}.mvb .ds{margin-top:22px;padding-top:18px;border-top:1px solid var(--ln);line-height:1.8}.mvb .more{align-self:flex-start;margin-top:auto;display:inline-flex;align-items:center;height:46px;padding:0 22px;border-radius:4px;background:var(--ch);color:#fff;font-weight:600;font-size:15px}.mvb .more:hover{background:#000}.mvb .ds+.more{margin-top:22px}</style>
<section class="vh sub band">
 <img src="assets/img/meeting-l.jpg" alt="회의 테이블에서 메모하는 장면">
 <div class="wrap">
   <h2 class="bt">시장조사 &amp;<br>사업성 검증</h2>
   <p class="d">창업 전 고객·시장 검증, 기업 사업성 검증</p>
 </div>
</section>

<section class="sec">
 <div class="wrap">
  <h2 class="h2">서비스 구성</h2>
  <div class="cards">
   <article class="box mvb">
    <h3>예비창업자 · MVP 전 시장조사</h3>
    <p class="ds">조사 설계 · 패널 설문 · 결과 리포트 일괄<br>패널 비용 포함 · 7영업일부터</p>
    <a class="more" href="''' + MVP_URL + '''">자세히 보기</a>
   </article>
   <article class="box">
    <h3>기업 · 사업성 검증</h3>
    <dl><dt>구성</dt><dd>시장 규모 바텀업 산정, 경쟁사 분석, 고객 설문·인터뷰</dd><dt>결과물</dt><dd>검증 리포트, 발표용 슬라이드</dd></dl>
   </article>
  </div>
 </div>
</section>
<section class="sec ow">
 <div class="wrap split">
  <div>
   <h2 class="h2">사업성 검증 리포트</h2>
   <p class="lead">기업 대상</p>
   <ul class="ticks">
    <li>시장 규모<span>TAM·SAM·SOM 바텀업 산정, 출처·연도 표기</span></li>
    <li>경쟁사 분석<span>가격·기능·채널 기준 비교</span></li>
    <li>고객 설문·인터뷰<span>설문 설계와 응답 분석, 잠재 고객 1:1 인터뷰</span></li>
    <li>결과물<span>검증 리포트, 발표용 슬라이드</span></li>
   </ul>
  </div>
  ''' + doc('mk','mk-01','검증 리포트 요약') + '''
 </div>
</section>

<section class="sec">
 <div class="wrap">''' + gal('mk', [('mk-02','고객 설문·인터뷰 분석','응답 분포, 핵심 니즈'),('mk-03','경쟁사 비교','가격·기능·채널'),('rp-mk','결과보고서','시장조사·사업성 검증 수행 결과')]).replace('margin-top:72px','margin-top:0') + '''
 </div>
</section>
'''

SECTIONS['market'] = body
