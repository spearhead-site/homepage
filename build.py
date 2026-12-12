"""스피어헤드 홈페이지(B안) 페이지 생성 스크립트. 공통 머리·꼬리를 각 페이지에 붙여 정적 HTML로 저장."""
import pathlib, sys

OUT = pathlib.Path(sys.argv[1])

LOGO = ('<svg viewBox="0 0 40 100" width="12" height="30" aria-hidden="true">'
        '<path d="M20 0 L20 24 L16.76 24 Z" fill="#D7263D"/><path d="M20 0 L23.24 24 L20 24 Z" fill="#9A1A2B"/>'
        '<path class="s2" d="M20 30 L15.95 30 L10 74 L20 100 Z"/><path class="s3" d="M20 30 L24.05 30 L30 74 L20 100 Z"/></svg>')

SITE = 'https://spearhead.ai.kr'

NAV = [("#ir", "IR 컨설팅"), ("#ax", "AX 컨설팅"), ("#market", "시장조사"), ("#team", "수행 이력")]


def head(title, desc, path='/'):
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:locale" content="ko_KR">
<meta property="og:image" content="{SITE}/assets/img/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="스피어헤드 컨설팅 SPEARHEAD">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE}{path}">
<meta name="theme-color" content="#2B2B2B">
<link rel="stylesheet" href="assets/site.css">
'''


def header(cur, ow=False):
    links = ''.join(
        f'<a href="{h}"{" aria-current=page" if h == cur else ""}>{t}</a>' for h, t in NAV)
    return f'''<header class="hd over" id="hd">
 <div class="in">
  <a class="lg" href="#top" aria-label="스피어헤드 컨설팅 홈">{LOGO}SPEARHEAD</a>
  <button class="mb" id="mb" aria-label="메뉴 열기" aria-expanded="false" aria-controls="nav"><svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M2 6h18M2 11h18M2 16h18"/></svg></button>
  <nav class="nav" id="nav" aria-label="주 메뉴">{links}<a class="c" href="#contact">문의하기</a></nav>
 </div>
</header>
'''


CTA = '''<section class="cta">
 <div class="wrap">
  <h2>{t}</h2>
  <a href="index.html#contact">문의하기</a>
 </div>
</section>
'''

# 블로그·유튜브 주소: 확정되면 아래 두 값만 바꾸면 됨
BLOG = 'https://blog.naver.com/spearhead_c'
YOUTUBE = '#youtube-url'

FOOT = '''<footer class="fo">
 <div class="wrap">
  <div>
   <b>SPEARHEAD</b>
   <p>스피어헤드 컨설팅, 대표 이민영, 사업자등록번호 856-17-02919<br>주소 대전광역시 서구 둔지로 60, 4층 455호(둔산동), 이메일 <a href="mailto:ygjung@spearhead.ai.kr">ygjung@spearhead.ai.kr</a></p>
  </div>
  <div class="sns">
   <div class="sl2"><a href="{BLOG}" target="_blank" rel="noopener" aria-label="스피어헤드 네이버 블로그"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><rect width="18" height="18" rx="3" fill="#03C75A"/><path d="M5 4.5h2.6l3 4.6V4.5H13v9h-2.6l-3-4.6v4.6H5z" fill="#fff"/></svg>네이버 블로그</a><a href="{YOUTUBE}" target="_blank" rel="noopener" aria-label="스피어헤드 유튜브"><svg width="20" height="14" viewBox="0 0 20 14" aria-hidden="true"><rect width="20" height="14" rx="3.5" fill="#FF0000"/><path d="M8 4l5 3-5 3z" fill="#fff"/></svg>유튜브</a></div>
   <p>© 2026 SPEARHEAD Consulting</p>
  </div>
 </div>
</footer>
<script>
{
 const hd=document.getElementById('hd'),mb=document.getElementById('mb');
 const onS=()=>hd.classList.toggle('on',scrollY>40);onS();addEventListener('scroll',onS,{passive:true});
 mb.addEventListener('click',()=>{const o=hd.classList.toggle('open');mb.setAttribute('aria-expanded',o);mb.setAttribute('aria-label',o?'메뉴 닫기':'메뉴 열기')});
 document.querySelectorAll('#nav a').forEach(a=>a.addEventListener('click',()=>{hd.classList.remove('open');mb.setAttribute('aria-expanded','false')}));
}
</script>
'''


def page(name, title, desc, cur, body, ow=False, extra_js=''):
    html = head(title, desc) + '</head>\n<body>\n' + header(cur, ow) + body + FOOT.replace('{BLOG}', BLOG).replace('{YOUTUBE}', YOUTUBE) + extra_js + '</body>\n</html>\n'
    (OUT / name).write_text(html, encoding='utf-8')


SECTIONS = {}
MVP_URL = 'mvp-check'   # 예비창업자 전용 페이지 주소 (GitHub Pages가 mvp-check.html을 /mvp-check로 제공)
BIZ_URL = 'business-check'   # 기업 사업성 검증 페이지 주소
NS = {'page': page, 'CTA': CTA, 'SECTIONS': SECTIONS, 'head': head, 'FOOT': FOOT, 'LOGO': LOGO, 'BLOG': BLOG, 'YOUTUBE': YOUTUBE, 'OUT': OUT, 'MVP_URL': MVP_URL, 'BIZ_URL': BIZ_URL}
for f in sorted((pathlib.Path(__file__).parent / 'pages').glob('*.py')):
    exec(f.read_text(encoding='utf-8'), NS)
print('built', sorted(p.name for p in OUT.glob('*.html')))

# GitHub Pages: custom domain + skip Jekyll processing
(OUT / 'CNAME').write_text('spearhead.ai.kr\n', encoding='utf-8')
(OUT / '.nojekyll').write_text('', encoding='utf-8')

# 검색엔진용: robots.txt, sitemap.xml (페이지 추가 시 PAGES에 주소 추가)
import datetime
PAGES = [SITE + '/', SITE + '/mvp-check', SITE + '/business-check']
today = datetime.date.today().isoformat()
(OUT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n', encoding='utf-8')
(OUT / 'sitemap.xml').write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n' for u in PAGES)
    + '</urlset>\n', encoding='utf-8')
