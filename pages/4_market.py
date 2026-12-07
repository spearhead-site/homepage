body = '''<section class="vh sub band">
 <img src="assets/img/meeting-l.jpg" alt="회의 테이블에서 메모하는 장면">
 <div class="wrap">
   <h2 class="bt">시장조사 &amp;<br>사업성 검증</h2>
   <p class="d">시장 규모, 경쟁사, 고객 설문·인터뷰로 사업성을 검증합니다.</p>
 </div>
</section>

<section class="sec">
 <div class="wrap split">
  <div>
   <h2 class="h2">사업성 검증 리포트</h2>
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
 <div class="wrap">''' + gal('mk', [('mk-02','고객 설문·인터뷰 분석','응답 분포, 핵심 니즈'),('mk-03','경쟁사 비교','가격·기능·채널'),('rp-mk','결과보고서','시장조사·사업성 검증 수행 결과')]).replace('margin-top:72px','margin-top:0') + '''
 </div>
</section>
'''

SECTIONS['market'] = body
