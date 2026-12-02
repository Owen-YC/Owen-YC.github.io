# Owen Research — owen-yc.github.io

글로벌 매크로 · AI 반도체 공급망 · 자산관리 리서치 아카이브.
GitHub Pages(정적 HTML)로 서빙됩니다.

## 구조
- `/` 사이트 루트 (index.html, posts/, category/, about/)
- `/assets/` CSS · JS · 이미지
- `/sitemap.xml`, `/robots.txt`, `/feed.xml` — SEO · RSS
- `/_src/` 빌드 소스: `build.py`, `content/*.html`, `static/`

## 새 글 추가
1. `_src/content/<slug>.html` 에 본문 작성
2. `_src/build.py` 의 `POSTS` 에 항목 추가
3. `python3 _src/build.py` → `output/` 생성 후 사이트 루트로 복사
4. 커밋 & 푸시 (main 브랜치 → GitHub Pages 자동 배포)

## 수익화 슬롯
각 글에는 AdSense 슬롯이 3개 준비되어 있습니다 (`article-top`, `article-mid`, `article-bottom`).
`build.py` 의 head 주석(AdSense Ready)을 해제하고 `ca-pub-…` 값을 채우면 `ad-slot`이 노출됩니다.
미리보기: 페이지 URL 뒤에 `?ads=preview`.

## SEO
- 페이지별 title/description/canonical/OpenGraph/Twitter Card
- JSON-LD: WebSite, Blog, BlogPosting, BreadcrumbList, CollectionPage
- `sitemap.xml` + `robots.txt` + Atom `feed.xml`
