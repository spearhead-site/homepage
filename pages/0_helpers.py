
def gal(group, items, title='결과물 예시'):
    cards=''
    for k,cap,sub in items:
        rp=' rp' if k.startswith('rp-') else ''
        cards+=f'<a class="gi{rp}" href="assets/rep/{k}.jpg" data-lb="{group}" data-cap="{cap}"><div class="im"><img src="assets/rep/{k}-t.jpg" alt="{cap} 예시" loading="lazy"><span class="zoom">크게 보기</span></div><div class="cp"><b>{cap}</b><span>{sub}</span></div></a>'
    return f'''
  <div class="galh" style="margin-top:72px"><h3 class="h2" style="font-size:clamp(24px,2.4vw,30px)">{title}</h3><span class="ex">예시 · 가상 기업 (주)스톡레일</span></div>
  <div class="gal">{cards}</div>'''

def doc(group, k, cap):
    return f'<a class="doc" href="assets/rep/{k}.jpg" data-lb="{group}" data-cap="{cap}"><img src="assets/rep/{k}.jpg" alt="{cap} 예시"><span class="zoom">크게 보기</span></a>'
