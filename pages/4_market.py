body = '''<style>#market .more{margin-top:28px;display:inline-flex;align-items:center;height:46px;padding:0 22px;border-radius:4px;background:var(--ch);color:#fff;font-weight:600;font-size:15px}#market .more:hover{background:#000}</style>
<section class="vh sub band">
 <img src="assets/img/meeting-l.jpg" alt="회의 테이블에서 메모하는 장면">
 <div class="wrap">
   <h2 class="bt">시장조사 &amp;<br>사업성 검증</h2>
   <p class="d">창업 전 고객·시장 검증, 기업 사업성 검증</p>
 </div>
</section>

<section class="sec">
 <div class="wrap split">
  <div>
   <h2 class="h2">예비창업자 · 시장조사 패키지</h2>
   <p class="lead">MVP 전 시장조사 일괄 수행 · 패널 비용 포함</p>
   <ul class="ticks">
    <li>시장조사 설계<span>검증 가설 · 조사 대상 · 문항 · 성공 기준</span></li>
    <li>시장조사 수행<span>온라인 패널 설문 100~500명 · 공개자료 시장 · 경쟁 정리</span></li>
    <li>결과 리포트 제공<span>리포트 · 발표용 슬라이드 · 결과 설명 미팅</span></li>
   </ul>
   <a class="more" href="''' + MVP_URL + '''">자세히 보기</a>
  </div>
  ''' + doc('mkp', 'mvp-2', '시장조사 패키지 결과 슬라이드') + '''
 </div>
</section>

<section class="sec ow">
 <div class="wrap split">
  <div>
   <h2 class="h2">기업 · 사업성 검증</h2>
   <p class="lead">기업별 시장 진단 보고서</p>
   <ul class="ticks">
    <li>바텀업 산정<span>TAM·SAM·SOM 산식 · 출처 · 기준연도 명시</span></li>
    <li>IR 수치 대조<span>IR · 사업계획서 시장 수치 점검, 재산정 수치와 대조</span></li>
    <li>경쟁 구도<span>경쟁사 · 대체재 10개 내외 비교</span></li>
   </ul>
   <a class="more" href="''' + BIZ_URL + '''">자세히 보기</a>
  </div>
  ''' + doc('mk', 'mk-01', '검증 리포트 요약') + '''
 </div>
</section>
'''

SECTIONS['market'] = body
