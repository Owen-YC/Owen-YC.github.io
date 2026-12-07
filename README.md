# Owen Research. owen-yc.github.io

글로벌 매크로 · AI 반도체 공급망 · 자산관리 리서치 아카이브.
GitHub Pages(정적 HTML)로 서빙됩니다.

## 구조
- `/` 사이트 루트 (index.html, posts/, category/, about/)
- `/assets/` CSS · JS · 이미지
- `/sitemap.xml`, `/robots.txt`, `/rss.xml`, `/feed.xml`: SEO · RSS
- `/llms.txt`: AI 검색엔진(ChatGPT·Perplexity·Claude·Gemini)용 사이트 요약 + 전체 글 목록 (llmstxt.org 표준, `build.py`가 POSTS에서 자동 생성)
- `/owenyc20261203c4f19a7d8b2e6.txt`: IndexNow 키 파일 (파일명 = 키, 내용 = 키)
- `/_src/` 빌드 소스: `build.py`, `content/*.html`, `static/`

## 새 글 추가
1. `_src/content/<slug>.html` 에 본문 작성
2. `_src/build.py` 의 `POSTS` 에 항목 추가 (tags, faq, related 포함)
3. `python3 _src/build.py` → `output/` 생성 후 사이트 루트로 복사 (`llms.txt`도 함께 갱신된다)
4. 커밋 & 푸시 (main 브랜치 → GitHub Pages 자동 배포)
5. 배포 후 IndexNow 제출 (§IndexNow)

## 수익화 슬롯
각 글에는 AdSense 슬롯이 3개 준비되어 있습니다 (`article-top`, `article-mid`, `article-bottom`).
`build.py` 의 head 주석(AdSense Ready)을 해제하고 `ca-pub-…` 값을 채우면 `ad-slot`이 노출됩니다.
미리보기: 페이지 URL 뒤에 `?ads=preview`.

## SEO / GEO (v3)
- 페이지별 title · description · keywords · canonical · hreflang(ko-KR, x-default)
- OpenGraph(article 포함) · Twitter Card(summary_large_image) · 절대 경로 og:image
- JSON-LD: WebSite, Blog, ItemList, Article+BlogPosting, FAQPage, BreadcrumbList, CollectionPage, AboutPage
- 글마다 상단 목차(앵커) · 예상 읽는 시간 배지 · FAQ 박스 · 함께 읽으면 좋은 글 카드
- `robots.txt`: Googlebot · Bingbot · Yeti · Daumoa · GPTBot · OAI-SearchBot · ClaudeBot · PerplexityBot · Google-Extended 등 검색·AI 크롤러 전면 허용
- `sitemap.xml`: lastmod · changefreq · priority + 이미지 사이트맵
- `rss.xml`: RSS 2.0 전체 피드(content:encoded) · `feed.xml`: Atom
- `llms.txt`: llmstxt.org 표준. 제목·소개·`## Core Research Posts`(전체 글 한 줄 설명)·`## Sections`·`## Feeds & Sitemaps`·`## Optional`. 새 글은 `POSTS`에만 넣으면 자동 반영되고, 설명 문장을 다듬으려면 `build.py`의 `LLMS_LINES`에 slug를 키로 추가한다.
- 수익화 CTA: 트레이딩뷰 파트너 링크(Affiliate ID 1176684) + 표시광고법 제휴 고지

## IndexNow (배포 직후 즉시 색인)
```bash
curl -sS -o /dev/null -w "%{http_code}\n" -X POST https://api.indexnow.org/indexnow \
  -H "Content-Type: application/json; charset=utf-8" \
  -d '{"host":"owen-yc.github.io","key":"owenyc20261203c4f19a7d8b2e6","keyLocation":"https://owen-yc.github.io/owenyc20261203c4f19a7d8b2e6.txt","urlList":["https://owen-yc.github.io/","https://owen-yc.github.io/posts/notice-2026/","https://owen-yc.github.io/posts/year-end-tax-2026/","https://owen-yc.github.io/posts/us-treasury-5pct-semiconductor/"]}'
```
200 또는 202면 접수 완료. 참여 엔진(Bing · Yandex · Naver · Seznam 등)에 전달됩니다.
