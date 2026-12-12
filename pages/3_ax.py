ax_areas = [
    ('경영진 방향', 'AI 도입 목표 · 예산 · 책임자 지정'),
    ('사용 현황', '사용 도구 · 사용자 비율 · 유료 계정 · 사용 빈도'),
    ('업무 적합도', '부서별 반복 · 문서 · 분석 업무 비중'),
    ('자료 · 시스템', '자료 저장 위치 · 디지털화 수준'),
    ('보안 · 규정', '사내 AI 사용 규정 · 민감 정보 기준 · 규제 업종 여부'),
    ('인력 역량', '직원 간 활용 편차 · 교육 이력 · 내부 주도 인력'),
    ('성과 측정', '업무 시간 · 처리량 측정 지표'),
]
ax_rows = ''.join(f'<tr><td style="white-space:nowrap">{a}</td><td>{d}</td></tr>' for a, d in ax_areas)

stages = [
    ('0', '미사용', '회사 차원 사용 없음. 일부 개인만 사용하거나 사용 금지'),
    ('1', '개인 활용', '직원 각자 채팅으로 사용, 사람마다 편차 큼'),
    ('2', '업무 표준화', '반복 업무별 지침·양식·자료를 팀 공통으로 사용'),
    ('3', '시스템 연결', '메일, 드라이브, CRM, 회계 자료를 AI와 연결'),
    ('4', '자동 실행', '사람은 지시와 검토, AI가 여러 단계 수행'),
]
hts = {'0':18,'1':38,'2':72,'3':150,'4':270}
st = ''.join(f'<li class="{"hot" if n in "34" else ""}"><i class="h{n}" style="--h:{hts[n]}"></i><b>{n}단계 {t}</b><p>{d}</p></li>' for n, t, d in stages)

body = f'''<style>
.lvw{{position:relative;margin-top:96px}}
.lvl{{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px;align-items:end;position:relative;z-index:1}}
.lvl li i{{display:block;border-radius:6px;margin-bottom:18px;height:calc(var(--h)*var(--s,1)*1px)}}
.lvl .h0{{background:#E3E0DB}}.lvl .h1{{background:#D6D2CB}}.lvl .h2{{background:#B4AFA7}}.lvl .h3{{background:#4A4A4A}}.lvl .h4{{background:var(--ch)}}
.lvl b{{font-size:16px;font-weight:600;display:block;color:#6B6B6B}}
.lvl p{{font-size:14.5px;color:#8A857D;margin-top:6px;min-height:3.4em}}
.lvl li.hot b{{font-size:20px;font-weight:800;color:var(--ch)}}
.lvl li.hot p{{color:#2B2B2B;font-size:15.5px}}
.lzone{{position:absolute;z-index:0;top:-60px;bottom:-16px;right:-14px;left:calc((100% - 48px)/5*3 + 36px - 14px);border-top:3px solid var(--rd);background:rgba(215,38,61,.06);border-radius:0 0 10px 10px}}
.lzone span{{position:absolute;top:14px;left:14px;font-size:15px;font-weight:700;color:var(--rd)}}
.lvl-note{{margin-top:44px;font-size:15px;color:var(--mg)}}
.steps{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px;margin-top:48px}}
.steps li{{padding-top:20px;border-top:2px solid var(--ch)}}
.steps .n{{font-size:14px;font-weight:600;color:var(--mg)}}
.steps h3{{font-size:19px;font-weight:700;margin-top:10px}}
.steps p{{font-size:15.5px;color:#4A4A4A;margin-top:8px}}
.lv{{display:flex;align-items:center;gap:16px;padding:16px 20px;border-bottom:1px solid var(--ln)}}
.lv span{{font-size:12.5px;color:var(--mg)}}
.lv b{{font-size:18px;font-weight:700}}
.lvb{{display:flex;gap:4px;align-items:flex-end;height:28px}}
.lvb i{{width:14px;background:#E3E0DB;border-radius:2px}}
.lvb i:nth-child(1){{height:30%}}.lvb i:nth-child(2){{height:47%}}.lvb i:nth-child(3){{height:64%}}.lvb i:nth-child(4){{height:82%}}.lvb i:nth-child(5){{height:100%}}
.lvb i.on{{background:var(--ch)}}
@media(max-width:900px){{.lvl{{gap:6px;--s:.62}}.lvl p{{display:none}}.lvl b,.lvl li.hot b{{font-size:13px}}.lzone{{left:calc((100% - 24px)/5*3 + 18px - 6px);right:-6px}}.lzone span{{font-size:12px;left:8px}}.steps{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media(max-width:560px){{
 .steps{{grid-template-columns:minmax(0,1fr)}}
 .lvw{{margin-top:40px}}
 .lzone{{display:none}}
 .lvl{{grid-template-columns:minmax(0,1fr);gap:0}}
 .lvl li{{display:flex;flex-direction:column;padding:16px 16px 18px;border-bottom:1px solid var(--ln)}}
 .lvl li i{{order:2;height:10px;width:calc(var(--h) / 270 * 100%);margin:10px 0 0;border-radius:3px}}
 .lvl b,.lvl li.hot b{{order:1;font-size:16px}}
 .lvl li.hot b{{font-size:17px}}
 .lvl p{{order:3;display:block;min-height:0;margin-top:10px;font-size:14px}}
 .lvl li.hot p{{font-size:14.5px}}
 .lvl li.hot{{background:rgba(215,38,61,.06);border-bottom-color:rgba(215,38,61,.15)}}
 .lvl li:nth-child(4){{border-top:3px solid var(--rd);margin-top:12px}}
 .lvl li:nth-child(4)::before{{content:"생산성 변화가 큰 구간";order:0;font-size:14px;font-weight:700;color:var(--rd);margin-bottom:12px}}
 .lvl li:nth-child(5){{border-bottom:0;border-radius:0 0 10px 10px}}
}}
</style>
<section class="vh sub band">
 <img src="assets/img/analysis-l.jpg" alt="노트북과 업무 자료를 검토하는 장면">
 <div class="wrap">
   <h2 class="bt">AX 컨설팅</h2>
   <p class="tg">AI 전환과 조직 재설계</p>
   <p class="d">현재 기업의 AI 활용 수준을 정밀하게 진단하고, 적용 업무와 조직 구성을 설계합니다.</p>
 </div>
</section>

<section class="sec">
 <div class="wrap split">
  <div>
   <h2 class="h2">AI 활용 진단</h2>
   <p class="lead">7개 영역 진단, 우선 적용 업무 선정</p>
   <ul class="ticks">
    <li>경영진 인터뷰<span>AI 도입 목적·예산·책임자 확인 · 우선 개선이 필요한 업무 파악</span></li>
    <li>직원 설문<span>부서별 AI 사용 현황 · 개인별 활용 수준 · 사내 자료 보안 인식 확인</span></li>
    <li>업무 목록 수집<span>부서별 반복·문서 업무 정리 · 업무별 주당 소요 시간 파악</span></li>
    <li>결과물<span>현재 활용 단계 · 7개 영역별 진단 · 우선 적용 업무 5개 · 3~6개월 로드맵</span></li>
   </ul>
  </div>
  {doc('ax','ax-01','AI 활용 진단 결과')}
 </div>
 <div class="wrap" style="margin-top:56px">
  <figure class="shot" aria-label="AI 활용 진단 기준 7개 영역">
   <div class="bar"><b>AI 활용 진단 기준</b><span>7개 영역</span><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span></div>
   <table>
    <thead><tr><th>진단 영역</th><th>주요 점검 항목</th></tr></thead>
    <tbody>{ax_rows}</tbody>
   </table>
   <p class="cap">진단: 강점 · 보완 · 미흡 / 현재 활용 단계(0~4단계) 산정</p>
  </figure>
 </div>
</section>

<section class="sec ow">
 <div class="wrap">
  <h2 class="h2">AI 활용 단계</h2>
  <div class="lvw">
   <div class="lzone" aria-hidden="true"><span>생산성 변화가 큰 구간</span></div>
   <ol class="lvl">{st}</ol>
  </div>
  
 </div>
</section>

<section class="sec">
 <div class="wrap">
  <h2 class="h2">진행 순서</h2>
  <ol class="steps">
   <li><p class="n">01</p><h3>AI 활용 진단</h3><p>현재 단계·영역별 진단, 우선 적용 업무 5개, 3~6개월 로드맵</p></li>
   <li><p class="n">02</p><h3>AI 적용 설계</h3><p>AI 적용 맵, 업무 표준(지침·양식) 세트</p></li>
   <li><p class="n">03</p><h3>조직·인력 재설계</h3><p>조직·인력 구성안, 전환 로드맵</p></li>
   <li><p class="n">04</p><h3>실행 지원</h3><p>사내 AI 운영 가이드, 효과 측정표</p></li>
  </ol>
  <div class="cards">
   <article class="box"><h3>스타트업</h3><p class="ds">채용 전, AI 기반 소규모 조직 설계</p></article>
   <article class="box"><h3>중소기업</h3><p class="ds">기존 업무 전환·직무 재설계</p></article>
  </div>{gal('ax', [('ax-02','AI 적용 맵','반복 업무 대체·보조 구분'),('ax-03','6개월 전환 로드맵','표준화 → 연결 → 자동 실행'),('rp-ax','결과보고서','AX 컨설팅 수행 결과')])}
 </div>
</section>
'''

SECTIONS['ax'] = body
