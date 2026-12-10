body = '''<section class="vh sub band">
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
   <article class="box">
    <h3>예비창업자 · MVP 전 시장 검증</h3>
    <dl><dt>구성</dt><dd>문제·고객 정의, 잠재 고객 인터뷰, 경쟁·대체재 조사, 구매 의향·가격 설문, MVP 범위 정리</dd><dt>결과물</dt><dd>시장 검증 리포트, MVP 기능 우선순위</dd></dl>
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
   <h2 class="h2">MVP 전 시장 검증</h2>
   <p class="lead">예비창업자 대상, 제품 제작 전 고객·시장 확인</p>
   <ul class="ticks">
    <li>문제 검증<span>고객이 실제로 겪는 문제 · 현재 해결 방식 · 비용 지불 여부 확인</span></li>
    <li>첫 고객 정의<span>처음 공략할 고객군 선정 · 고객군 규모 추정</span></li>
    <li>잠재 고객 인터뷰<span>1:1 인터뷰 · 반복해서 나오는 문제와 요구 정리</span></li>
    <li>경쟁·대체재 조사<span>같은 문제를 푸는 서비스·대체 수단 · 가격·기능 비교</span></li>
    <li>구매 의향·가격 확인<span>설문으로 구매 의향 · 적정 가격대 확인</span></li>
    <li>MVP 범위 정리<span>첫 버전에 넣을 기능 · 뒤로 미룰 기능 구분</span></li>
    <li>결과물<span>시장 검증 리포트 · MVP 기능 우선순위 · 지원사업 사업계획서의 문제 인식·시장 근거 자료</span></li>
   </ul>
  </div>
  ''' + doc('mk','mk-p1','시장 검증 리포트 요약') + '''
 </div>
</section>
<section class="sec">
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

<section class="sec ow">
 <div class="wrap">''' + gal('mk', [('mk-p2','잠재 고객 조사 정리','반복된 문제, 경쟁·대체재 비교'),('mk-p3','MVP 기능 우선순위','첫 버전 기능, 근거'),('mk-02','고객 설문·인터뷰 분석','응답 분포, 핵심 니즈'),('mk-03','경쟁사 비교','가격·기능·채널'),('rp-mk','결과보고서','시장조사·사업성 검증 수행 결과')]).replace('margin-top:72px','margin-top:0') + '''
 </div>
</section>
'''

SECTIONS['market'] = body
