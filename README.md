# 스피어헤드 컨설팅 홈페이지

공개 주소: https://spearhead.ai.kr

## 구조
- `docs/` — 실제 공개되는 사이트 (GitHub Pages가 이 폴더를 게시)
  - `index.html` — build.py로 생성되는 파일. 직접 고치지 않음
  - `assets/` — 글꼴, 사진, 결과물 예시 이미지, site.css
  - `CNAME` — 연결 도메인 (spearhead.ai.kr)
  - `robots.txt`, `sitemap.xml` — 검색엔진용. build.py가 생성 (페이지가 늘면 build.py의 PAGES에 주소 추가)
- `build.py`, `pages/` — index.html을 만드는 원본
  - `pages/2_ir.py` IR 컨설팅 / `3_ax.py` AX 컨설팅 / `4_market.py` 시장조사 / `9_index.py` 첫 화면·수행 이력·문의
  - 문의 이메일·전화: `pages/9_index.py` 맨 위 EMAIL, PHONE
  - 네이버 블로그·유튜브 주소: `build.py`의 BLOG, YOUTUBE

## 수정 방법
1. `pages/` 또는 `build.py` 수정
2. `python3 build.py docs` 실행
3. 커밋 후 main에 푸시 → 1~2분 뒤 사이트 반영
