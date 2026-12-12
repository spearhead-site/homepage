# 기업 사업성 검증 페이지: business-check.html (주소 /business-check)
# 5_mvp.py의 css, mvjs, ICON, CHECK, KAKAO, EMAIL_TO, foot를 그대로 사용 (같은 실행 공간)

biz_areas = [
    ('상위 시장 차용', '목표 시장보다 큰 상위 산업 규모를 시장으로 제시', '목표 시장 재정의 · 바텀업 재산정'),
    ('예산 총액 = 시장', '정부 예산 · 투자 총액을 매출 가능 시장으로 정의', '실구매 주체 · 지출 항목 기준 재산정'),
    ('시장 계층 혼동', 'TAM · SAM · SOM 기준 불일치 · 계층 간 비율 근거 없음', '계층별 정의 · 비율 산식 명시'),
    ('출처 불일치', '출처 · 기준연도 · 단위 · 환율 누락 또는 불일치', '원문 확인 · 출처 표기 정리'),
]
biz_rows = ''.join(f'<tr><td style="white-space:nowrap;font-weight:600">{a}</td><td class="hide-s">{b}</td><td>{c}</td></tr>' for a, b, c in biz_areas)

biz_toc = [
    ('조사 개요', '목적 · 확정 범위 · 제외 범위'),
    ('핵심 요약', '핵심 수치표 · 과제별 권고 · 추정 신뢰도'),
    ('시장 정의 · 추정 방법', '포함 · 제외 범위, 밸류체인, 산식, 시나리오 기준'),
    ('시장 규모', 'TAM · SAM · SOM 연도별 전망, 시나리오 3개, 민감도, IR · 사업계획서 수치 대조'),
    ('경쟁 구도', '경쟁사 · 대체재 10개 내외, 가격 · 기능 · 채널 · 투자 · 공시 재무'),
    ('시사점 · 판정', '추진 · 조건부 보류(해제 조건) · 보류'),
    ('별첨', '장별 수치 · 단위 · 기준연도 · 출처 일람, 산식 엑셀(TAM · SAM · SOM)'),
    ('분량 · 기간', '20~30p · 약 15영업일'),
]
toc_rows = ''.join(f'<tr><td style="white-space:nowrap;font-weight:600">{a}</td><td>{b}</td></tr>' for a, b in biz_toc)
toc_rows += '<tr class="pr"><td style="white-space:nowrap;font-weight:600">가격</td><td><b>200만 원</b> <span>(VAT 별도)</span></td></tr>'

biz_items = [
    ('mk-01', '검증 리포트 요약', '핵심 수치 · 판정 · 해제 조건'),
    ('mk-04', '시장 규모 산식표', 'TAM · SAM · SOM, 시나리오'),
    ('mk-05', '시장 수치 점검표', '4개 유형 판정'),
    ('mk-03', '경쟁사 비교', '가격 · 기능 · 채널'),
    ('mk-06', 'IR 수치 대조표', 'IR 수치 vs 재산정 수치 배율'),
    ('rp-mk', '결과보고서', '수행 결과 · 검수 확인'),
]
biz_gal = gal('biz', biz_items, title='결과물').replace('style="margin-top:72px"', '', 1)

biz_css = '''<style>
.bz .shot{margin-top:40px}
.bz .gi .im img{object-position:left top}
.bz .shot td{font-size:15px;line-height:1.6;vertical-align:top}
.toc{margin-top:28px;max-width:880px;background:#fff;border:1px solid var(--ln);border-radius:10px;overflow:hidden}
.toc table{width:100%;border-collapse:collapse}
.toc td{padding:14px 22px;border-top:1px solid var(--ln);font-size:15.5px;line-height:1.6;vertical-align:top}
.toc tr:first-child td{border-top:0}
.toc td:first-child{width:200px}
.toc .pr td{background:var(--ow)}
.toc .pr b{font-size:21px}
.toc .pr span{font-size:14px;color:var(--mg)}
.opt{margin-top:16px;font-size:15px}
.bz .prc .btn{margin-top:22px}
@media(max-width:900px){
 .bz .gal{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:14px;margin-right:calc(-1 * clamp(20px,5vw,56px));padding-right:clamp(20px,5vw,56px);padding-bottom:6px}
 .bz .gi{flex:0 0 72%;scroll-snap-align:start}
 .toc td{padding:12px 16px}
 .toc td:first-child{width:auto}
}
@media(max-width:560px){.bz .shot td{font-size:14px}.toc tr{display:grid}.toc td:first-child{padding-bottom:0;border-top:1px solid var(--ln)}.toc td+td{border-top:0;padding-top:4px}.toc tr:first-child td:first-child{border-top:0}}
</style>'''

biz_body = css + biz_css + f'''<header class="hd mh" id="hd">
 <div class="in">
  <a class="lg" href="./" aria-label="스피어헤드 컨설팅 홈">{LOGO}SPEARHEAD</a>
  <a class="btn p" href="{KAKAO}" target="_blank" rel="noopener">상담 신청</a>
 </div>
</header>
<main class="mv bz">
<section class="mv-hero">
 <div class="wrap">
  <div>
   <p class="lb2">기업</p>
   <h1>사업성 검증</h1>
   <p class="h1s">기업별 시장 진단 보고서</p>
   <p class="sub">시장 정의 · 바텀업 산정 · IR 수치 대조 · 경쟁 구도 · 판정</p>
   <div class="bdg"><span>투자 심사 기준</span><span>산식 · 출처 명시</span><span>20~30p 보고서</span></div>
   <div class="act"><a class="btn p" href="{KAKAO}" target="_blank" rel="noopener">카카오톡 상담</a><a class="btn o" href="#apply">진행 방식 보기</a></div>
  </div>
  <div class="cover"><img src="assets/rep/mk-01.jpg" alt="검증 리포트 요약 예시" width="1240" height="1754"></div>
 </div>
</section>

<section class="sec">
 <div class="wrap">
  <h2 class="h2">대상</h2>
  <ul class="chk">
   <li>{CHECK}<div><h3>투자 유치 준비</h3><ul><li>IR 시장 장표 수치 근거 보강</li><li>심사 지적 사전 점검</li></ul></div></li>
   <li>{CHECK}<div><h3>지원사업 · R&amp;D 과제 신청</h3><ul><li>사업계획서 시장성 · 사업화 근거</li><li>시장 규모 산식 · 출처</li></ul></div></li>
   <li>{CHECK}<div><h3>신사업 검토</h3><ul><li>진입 시장 규모 · 경쟁 구도</li><li>고객 수요 정량 확인</li></ul></div></li>
  </ul>
 </div>
</section>

<section class="sec ow">
 <div class="wrap">
  <h2 class="h2">진행 단계</h2>
  <div class="steps3">
   <article class="st key"><div class="no">STEP 1{ICON['plan']}</div><h3>검증 범위 설계</h3><p>검증 대상 시장 정의 · 기존 IR · 사업계획서 수치 검토 (1:1 상담)</p></article>
   <span class="ar" aria-hidden="true">→</span>
   <article class="st"><div class="no">STEP 2{ICON['run']}</div><h3>조사 · 산정</h3><p>공공통계 · 공시 · 공개자료 조사, 바텀업 산정, 경쟁 구도 분석 (패널 설문은 옵션)</p></article>
   <span class="ar" aria-hidden="true">→</span>
   <article class="st"><div class="no">STEP 3{ICON['report']}</div><h3>결과보고</h3><p>리포트 · 발표 슬라이드 · 판정 · 결과 설명 미팅</p></article>
  </div>
 </div>
</section>

<section class="sec">
 <div class="wrap">
  <h2 class="h2">검증 기준</h2>
  <figure class="shot" aria-label="시장 수치 점검 4개 유형">
   <div class="bar"><b>시장 수치 점검</b><span>4개 유형</span><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span></div>
   <table>
    <thead><tr><th>점검 유형</th><th class="hide-s">내용</th><th>조치</th></tr></thead>
    <tbody>{biz_rows}</tbody>
   </table>
   <p class="cap">판정: 추진 · 조건부 보류(해제 조건 명시) · 보류</p>
  </figure>
 </div>
</section>

<section class="sec ow">
 <div class="wrap">{biz_gal}
  <button type="button" class="tg" id="tg" aria-expanded="false" aria-controls="prc">보고서 구성 · 비용 보기 <span class="cv">▾</span></button>
  <div class="prc" id="prc" hidden>
   <div class="toc"><table><tbody>{toc_rows}</tbody></table></div>
   <p class="opt">옵션(별도 견적): 고객 패널 설문 · 진출국 비교 · 바이어 후보 리스트(기업 단위)</p>
   <p class="sm">계약서 · 결과보고서 · 검수확인서 · 세금계산서 발행</p>
   <a class="btn p" href="{KAKAO}" target="_blank" rel="noopener">상담 신청</a>
  </div>
 </div>
</section>

<section class="sec" id="apply">
 <div class="wrap ap">
  <div>
   <h2 class="h2">상담 신청</h2>
  </div>
  <div class="apb">
   <ol class="flow"><li>IR 또는 사업계획서 · 희망 일정 전달</li><li>상담</li><li>견적 · 계약</li><li>착수</li></ol>
   <div class="act2"><span class="lb2">이메일</span><a class="em" href="mailto:{EMAIL_TO}">{EMAIL_TO}</a></div>
   <p class="side">권장 일정: 결과 필요일 4주 전 신청</p>
  </div>
 </div>
</section>
<div class="dis"><div class="wrap">투자 유치 · 선정 결과 보장 없음 · 패널 설문은 탐색적 검증 수준 · 사업계획서 대리 작성 없음 · 비밀유지 서약 후 진행</div></div>
</main>
<a class="kk" href="{KAKAO}" target="_blank" rel="noopener" aria-label="카카오톡 1:1 채팅 문의"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3C6.5 3 2 6.6 2 11c0 2.8 1.8 5.3 4.6 6.7l-1 3.6c-.1.3.3.6.6.4l4.2-2.8c.5.1 1 .1 1.6.1 5.5 0 10-3.6 10-8S17.5 3 12 3z" fill="#191919"/></svg>카카오톡 문의</a>
'''

biz_html = (head('기업 사업성 검증 | 스피어헤드 컨설팅', '기업별 시장 진단 보고서. 시장 정의 · 바텀업 산정 · IR 수치 대조 · 경쟁 구도 · 판정.', '/' + BIZ_URL)
            + '</head>\n<body>\n' + biz_body + foot + mvjs + '</body>\n</html>\n')
(OUT / (BIZ_URL + '.html')).write_text(biz_html, encoding='utf-8')
