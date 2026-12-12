areas = [
    ('팀', '핵심 인력 경력·성과, 역할 공백, 실행 이력, 외부 협력', 4),
    ('문제·고객', '타깃 고객 정의, 문제 정량 근거, 니즈 검증, 기존 대안 한계', 4),
    ('시장', '바텀업 산정, 출처·연도, Why now, 초기 진입 시장', 4),
    ('제품·차별성', '구현 단계, 정량 차별점, IP·인증, 진입장벽', 4),
    ('경쟁', '경쟁사·대체재 구도, 비교 객관성, 대기업 진입 대응', 3),
    ('BM·트랙션', '과금·가격, 반복 매출·채널, 지표 추이, 유닛 이코노믹스', 4),
    ('재무·투자계획', '매출 산식, 자금 사용처, 마일스톤 연계, 지분·투자 이력', 4),
    ('전달력', '요약 장표, 장표당 메시지, 순서, 수치 일관성, 출처, 가독성', 6),
]
rows = ''.join(f'<tr><td>{a}</td><td class="hide-s">{d}</td><td class="n">{n}</td></tr>' for a, d, n in areas)

body = f'''<section class="vh sub band">
 <img src="assets/img/present-l.jpg" alt="회의실에서 자료를 발표하는 장면">
 <div class="wrap">
   <h2 class="bt">IR 컨설팅</h2>
   <p class="tg">강점은 있는데, 보이지 않습니다</p>
   <p class="d">투자 심사 기준을 반영한 33개 항목으로 IR을 분석하고, 강점이 먼저 보이도록 IR과 피치덱 재구성.</p>
 </div>
</section>

<section class="sec">
 <div class="wrap">
  <h2 class="h2">서비스 구성</h2>
  <div class="cards">
   <article class="box">
    <h3>IR 분석 및 고도화</h3>
    <dl><dt>구성</dt><dd>IR 자료 분석, 대표 면담, IR 리빌딩 또는 신규 제작</dd><dt>결과물</dt><dd>IR 분석표, 분석 리포트, 개선 IR</dd></dl>
   </article>
   <article class="box">
    <h3>피치덱 강화</h3>
    <dl><dt>구성</dt><dd>5·10·15분 발표별 장표 구성, 스크립트, 리허설 2회 이상</dd><dt>결과물</dt><dd>피치덱, 발표 스크립트, 평가표</dd></dl>
   </article>
  </div>
 </div>
</section>

<section class="sec ow">
 <div class="wrap split">
  <div>
   <h2 class="h2">IR 분석</h2>
   <p class="lead">투자자가 실제로 보는 8개 영역·33개 항목으로 IR 점검</p>
   <ul class="ticks">
    <li>개선 방향<span>점검 항목에 따른 약점 파악</span></li>
    <li>심사 기준에 따른 보완 우선순위 정리<span>투자 단계별 우선 보완 과제 3가지 제시</span></li>
    <li>심사 지적 사항 사전 점검<span>시장 과대 추정 · 근거 없는 성장 전망 · 수치 불일치</span></li>
    <li>최종 리포트<span>대표 면담 후 IR 분석표 · 분석 리포트 제공</span></li>
   </ul>
  </div>
  {doc('ir','ir-01','IR 분석표')}
 </div>
</section>

<section class="sec">
 <div class="wrap">
  <h2 class="h2">분석 기준</h2>
  <div style="margin-top:40px">
   <figure class="shot" aria-label="IR 분석 기준 8개 영역">
   <div class="bar"><b>IR 분석 기준</b><span>8개 영역 · 33개 항목</span><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span></div>
   <table>
    <thead><tr><th>분석 영역</th><th class="hide-s">주요 점검 항목</th><th class="n">항목</th></tr></thead>
    <tbody>{rows}</tbody>
   </table>
   <p class="cap">판정: 강점 · 보완 · 미흡 / 투자 단계별 영역 비중 차등 적용</p>
  </figure>
  </div>
 </div>
</section>
<section class="sec ow">
 <div class="wrap">{gal('ir', [('ir-02','강점·약점 분석 리포트','IR 분석 결과 요약, 보완 과제'),('ir-03-after','IR 리빌딩','장표 재구성 예시'),('ir-04-script','발표 스크립트','5분 피칭, 결론→근거→연결'),('ir-04-eval','리허설 평가표','8개 항목, 회차별 채점'),('rp-ir','결과보고서','IR 컨설팅 수행 결과')]).replace('style="margin-top:72px"', '', 1).replace('<h3 class="h2" style="font-size:clamp(24px,2.4vw,30px)">', '<h2 class="h2">', 1).replace('</h3>', '</h2>', 1)}
 </div>
</section>
'''

SECTIONS['ir'] = body
