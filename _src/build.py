#!/usr/bin/env python3
"""
Owen Research. 정적 사이트 빌더
사용법: python3 build.py
결과물: output/ 폴더 (그대로 GitHub Pages 루트로 배포)
"""
import os, re, html, json, shutil
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "output")
BASE = "https://owen-yc.github.io"
ASSET_V = "20261203a"
SITE = "Owen Research"
AUTHOR = "Owen"
AUTHOR_ROLE = "Global Macro · AI/Semicon Supply Chain · Wealth"
KST = timezone(timedelta(hours=9))

CATEGORIES = [
    ("global-macro", "GLOBAL MACRO", "금리·유가·수급으로 미장을 읽는다", "금리와 유가, CDS, 선물 수급으로 미국증시를 매일 아침 정리한다. 예측보다 순서를 남긴다."),
    ("ai-semicon", "AI·SEMICON", "HBM·파운드리·AI 서버 공급망", "HBM과 파운드리, AI 서버 발주. 공급망 병목과 실적을 숫자로 따라간다."),
    ("analyst", "애널리스트 종목분석", "한 종목 5개년 딥다이브", "재무제표부터 밸류에이션까지 뜯고 결론은 한 줄로 줄인다."),
    ("real-estate", "REAL ESTATE", "청약·줍줍·최소 필요 현금", "생애최초 청약 실전 기록과 최소 필요 현금 계산."),
    ("money-life", "MONEY·LIFE", "절세·연말정산·생활 금융", "통장에서 실제로 오가는 계산만 다룬다."),
]
CAT_MAP = {k: (name, desc, long) for k, name, desc, long in CATEGORIES}

POSTS = [
    dict(
        slug="notice-2026",
        title="[필독] 30대 직장인 오웬의 이중생활, 돈 되는 네 갈래만 골라 읽는 법",
        nav_title="[필독] 30대 직장인 오웬의 이중생활",
        dek="12월에 환급금 계산기만 돌리는 사이 계좌는 조용히 갈린다. 숫자로 돈을 버는 사람이 매일 여는 네 갈래와 읽는 순서를 3분으로 압축했다.",
        category="global-macro",
        date="2026-12-02T23:40:00+09:00",
        hero="hero-notice.jpg",
        hero_alt="NOTICE · SERIES HUB. 오웬 리서치 시리즈 안내 썸네일",
        og="og-notice.jpg",
        body="notice.html",
        tags=["공지", "블로그 안내", "시리즈 허브", "미국증시", "청약"],
        pinned=True,
        notice=True,
        summary="블로그 소개, 네 갈래 시리즈 지도, 읽는 순서, 이웃추가 안내.",
    ),
    dict(
        slug="year-end-tax-2026",
        title="연말정산 148만 원, 12월 31일에 다 갈린다. 30대 직장인이 놓치는 절세 4계명",
        nav_title="연말정산 148만 원, 12월 31일에 다 갈린다",
        dek="연금저축 600 + IRP 300 = 900만 원. 31일 밤에 이체하면 다음 해로 넘어간다. 환급액이 실제로 갈리는 네 지점과 계산식을 그대로 붙였다.",
        category="money-life",
        date="2026-12-02T23:05:00+09:00",
        hero="hero-tax.jpg",
        hero_alt="12월 연말정산 148만 원 환급 절세 4계명 썸네일",
        og="og-tax.jpg",
        body="tax.html",
        tags=["연말정산", "연금저축", "IRP", "세액공제", "월세세액공제", "절세"],
        summary="연금저축·IRP 900만 원, 카드 25% 문턱, 월세 세액공제, ISA 60일 전환.",
    ),
    dict(
        slug="us-treasury-5pct-semiconductor",
        title="미 국채 5% 뚫고 반도체가 뛴 진짜 이유. 프리마켓이 먼저 경고했다",
        nav_title="미 국채 5% 뚫고 반도체가 뛴 이유",
        dek="10년물 5.05%, WTI +4.87%, 필라델피아 반도체 +4.71%. 같은 날 나온 세 숫자. 모순처럼 보인 하루의 연결고리는 텀 프리미엄 하나였다.",
        category="global-macro",
        date="2026-12-02T21:20:00+09:00",
        hero="hero-semicon.jpg",
        hero_alt="미 국채 5%와 반도체 급등을 다룬 리서치 노트 썸네일",
        og="og-macro.jpg",
        body="macro.html",
        tags=["미국증시", "매크로", "반도체", "금리", "호르무즈", "FOMC"],
        summary="금리·유가 급등 속 반도체 급반등. 프리마켓 눌림의 이유와 12월 계좌를 지키는 세 가지 기준.",
    ),
]
POST_MAP = {p["slug"]: p for p in POSTS}
POSTS.sort(key=lambda p: p["date"], reverse=True)

FILE_LABEL = {"global-macro": "GLOBAL MACRO", "ai-semicon": "AI·SEMICON", "analyst": "애널리스트 종목분석",
              "real-estate": "REAL ESTATE", "money-life": "MONEY·LIFE"}


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)


def reading_time(body_html):
    text = strip_tags(body_html)
    chars = len(re.sub(r"\s", "", text))
    return max(2, round(chars / 480))


def fmt_date(iso, with_time=False):
    dt = datetime.fromisoformat(iso)
    if with_time:
        return dt.strftime("%Y년 %m월 %d일 %H:%M")
    return dt.strftime("%Y년 %m월 %d일")


def fmt_date_short(iso):
    dt = datetime.fromisoformat(iso)
    return dt.strftime("%Y.%m.%d")


# ---------------------------------------------------------------- body helpers
def add_heading_ids(body):
    """h2마다 sec-N id 부여 + TOC 반환"""
    items = []

    def repl(m):
        attrs, inner = m.group(1), m.group(2)
        idx = len(items) + 1
        hid = f"sec-{idx}"
        items.append((hid, strip_tags(inner).strip()))
        return f'<h2 id="{hid}"{attrs}>{inner}</h2>'

    new = re.sub(r"<h2([^>]*)>(.*?)</h2>", repl, body, flags=re.S)
    return new, items


def build_toc(items):
    if not items:
        return ""
    lis = "\n".join(f'<li><a href="#{hid}">{html.escape(t)}</a></li>' for hid, t in items)
    return f'<ul class="side__toc">\n{lis}\n</ul>'


# -------------------------------------------------------------------- templates
NAV = [
    ("/", "Home", "home"),
    ("/category/global-macro/", "GLOBAL MACRO", "global-macro"),
    ("/category/ai-semicon/", "AI·SEMICON", "ai-semicon"),
    ("/category/analyst/", "종목분석", "analyst"),
    ("/category/real-estate/", "REAL ESTATE", "real-estate"),
    ("/category/money-life/", "MONEY·LIFE", "money-life"),
]


def header(active=""):
    links = "".join(
        f'<a class="nav__link{" is-active" if key == active else ""}" href="{href}">{label}</a>'
        for href, label, key in NAV
    )
    mlinks = "".join(f'<li><a href="{href}">{label}</a></li>' for href, label, key in NAV)
    mlinks += '<li><a href="/about/">About</a></li>'
    return f"""<a class="skip" href="#main">본문으로 건너뛰기</a>
<header class="site-header">
  <div class="wrap site-header__inner">
    <a class="brand" href="/" aria-label="Owen Research 홈">
      <span class="brand__mark">O</span>
      <span class="brand__text">
        <span class="brand__name">Owen <em>Research</em></span>
        <span class="brand__tag">Global Macro · AI/Semicon · Wealth</span>
      </span>
    </a>
    <nav class="nav" aria-label="주요 메뉴">{links}<a class="header-cta" href="/about/">About</a></nav>
    <button class="nav-toggle" type="button" aria-label="메뉴 열기" aria-expanded="false" aria-controls="mobileNav"><span></span></button>
  </div>
  <div class="mobile-nav" id="mobileNav"><ul>{mlinks}</ul></div>
</header>"""


FOOTER = """<footer class="site-footer">
  <div class="wrap">
    <div class="footer-top">
      <div class="footer-brand">
        <a class="brand" href="/">
          <span class="brand__mark">O</span>
          <span class="brand__text"><span class="brand__name">Owen <em>Research</em></span></span>
        </a>
        <p>글로벌 매크로 · AI 반도체 공급망 · 자산관리를 숫자로 남기는 개인 리서치 아카이브. 매일 아침 시장을 읽고 결론은 한 줄로 정리한다.</p>
      </div>
      <div class="footer-col">
        <h4>Research</h4>
        <ul>
          <li><a href="/category/global-macro/">GLOBAL MACRO</a></li>
          <li><a href="/category/ai-semicon/">AI·SEMICON</a></li>
          <li><a href="/category/analyst/">애널리스트 종목분석</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Money</h4>
        <ul>
          <li><a href="/category/real-estate/">REAL ESTATE</a></li>
          <li><a href="/category/money-life/">MONEY·LIFE</a></li>
          <li><a href="/posts/year-end-tax-2026/">연말정산 4계명</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Elsewhere</h4>
        <ul>
          <li><a href="https://blog.naver.com/cjfdl41" target="_blank" rel="noopener">네이버 블로그</a></li>
          <li><a href="https://github.com/Owen-YC" target="_blank" rel="noopener">GitHub</a></li>
          <li><a href="/feed.xml">RSS</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© 2026 Owen Research. All rights reserved.</p>
      <p>owen-yc.github.io · Korea</p>
    </div>
    <p class="footer-disclaimer">본 사이트의 모든 글은 개인의 학습·리서치 기록이며 투자 권유가 아닙니다. 언급된 종목·수치는 작성 시점 기준이고 이후 달라질 수 있습니다. 투자 판단과 그 결과는 투자자 본인에게 있습니다.</p>
  </div>
</footer>
<script src="/assets/js/main.js?v={ASSET_V}" defer></script>"""


def page(title, description, path, body, active="", og="og-default.jpg", og_type="website", extra_head="", jsonld=None):
    canonical = BASE + path
    og_url = f"{BASE}/assets/images/{og}"
    ld = ""
    if jsonld:
        ld = '<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False, separators=(",", ":")) + "</script>"
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{canonical}">
<meta name="author" content="Owen">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0f172a">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{SITE}">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_url}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(description)}">
<meta name="twitter:image" content="{og_url}">
<link rel="icon" href="/assets/icon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="Owen Research" href="/feed.xml">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="/assets/css/style.css?v={ASSET_V}">
{extra_head}
<!-- AdSense Ready : 승인 후 아래 주석을 해제하고 ca-pub-XXXX / data-ad-slot 값을 채우세요.
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-XXXXXXXXXXXXXXXX" crossorigin="anonymous"></script>
-->
{ld}
</head>
<body>
{header(active)}
<main id="main">
{body}
</main>
<button class="to-top" type="button" aria-label="맨 위로">↑</button>
{FOOTER}
</body>
</html>
"""


def post_card(p):
    cat = CAT_MAP[p["category"]][0]
    rt = reading_time(read(os.path.join("content", p["body"])))
    badge = '<span class="badge-notice">NOTICE</span>' if p.get("notice") else ""
    return f"""<a class="card" href="/posts/{p['slug']}/">
  <div class="card__media"><img src="/assets/images/{p['hero']}" alt="{html.escape(p['hero_alt'])}" loading="lazy" width="800" height="800"></div>
  <div class="card__body">
    <span class="card__cat"><i></i>{cat}</span>
    <h3 class="card__title">{html.escape(p['title'])}</h3>
    <p class="card__excerpt">{html.escape(p['summary'])}</p>
    <div class="card__foot"><span>{fmt_date_short(p['date'])}</span><span class="dot"></span><span>{rt}분 읽기</span>{badge}</div>
  </div>
</a>"""


# ------------------------------------------------------------------------- home
def build_home():
    featured = POST_MAP["notice-2026"]
    cards = "\n".join(post_card(p) for p in POSTS)
    cat_tiles = ""
    for i, (key, name, desc, long) in enumerate(CATEGORIES, 1):
        n = sum(1 for p in POSTS if p["category"] == key)
        cat_tiles += f"""<a class="cat-tile" href="/category/{key}/">
  <span class="cat-tile__no">0{i}</span>
  <span class="cat-tile__name">{name}</span>
  <p class="cat-tile__desc">{desc}</p>
  <span class="cat-tile__count">{n}편의 노트 →</span>
</a>"""

    body = f"""<section class="hero">
  <div class="wrap hero__inner">
    <div>
      <span class="eyebrow">Research Archive · 2026</span>
      <h1>시장은 뉴스로 흔들리고<br><span class="gold">계좌는 숫자로 갈린다</span></h1>
      <p class="hero__sub">금리와 유가, AI 반도체 공급망, 그리고 월급쟁이의 자산관리. 매일 아침 시장을 읽고 판단에 필요한 재료만 남긴다. 예측 대신 순서를 쓴다.</p>
      <div class="hero__meta">
        <span>Global Macro</span><span>AI / Semicon SCM</span><span>Asset &amp; Tax</span>
      </div>
      <div class="hero__actions">
        <a class="btn btn--primary" href="/posts/us-treasury-5pct-semiconductor/">최신 리서치 노트 읽기</a>
        <a class="btn btn--ghost" href="/posts/notice-2026/">블로그 안내 보기</a>
      </div>
    </div>
    <aside class="hero__panel" aria-label="직전 거래일 주요 지표">
      <div class="panel__head">
        <span class="panel__title">Market Snapshot</span>
        <span class="panel__date">2026.12.02 기준</span>
      </div>
      <ul class="panel__list">
        <li><span class="panel__label">미 10년물 국채 금리</span><span class="panel__value up">5.05%</span></li>
        <li><span class="panel__label">WTI 원유</span><span class="panel__value up">+4.87%</span></li>
        <li><span class="panel__label">필라델피아 반도체</span><span class="panel__value up">+4.71%</span></li>
        <li><span class="panel__label">나스닥</span><span class="panel__value up">+1.31%</span></li>
        <li><span class="panel__label">코스피</span><span class="panel__value">5,348</span></li>
        <li><span class="panel__label">VIX</span><span class="panel__value">19.8</span></li>
      </ul>
      <p class="panel__note">직전 노트 기준 값입니다. 실시간 시세가 아니며 투자 판단의 근거로 쓰이지 않습니다.</p>
    </aside>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head">
      <div>
        <span class="section__kicker">Pinned · Start Here</span>
        <h2 class="section__title">3분이면 이 블로그가 뭘 하는 곳인지</h2>
      </div>
    </div>
    <a class="featured" href="/posts/{featured['slug']}/">
      <div class="featured__media"><img src="/assets/images/{featured['hero']}" alt="{html.escape(featured['hero_alt'])}" width="800" height="800"></div>
      <div class="featured__body">
        <span class="card__cat"><i></i>NOTICE · SERIES HUB</span>
        <h3 class="featured__title">{html.escape(featured['nav_title'])}</h3>
        <p class="featured__excerpt">{html.escape(featured['dek'])}</p>
        <div class="featured__foot"><span>{fmt_date(featured['date'])}</span><span>·</span><span>{reading_time(read(os.path.join('content', featured['body'])))}분 읽기</span></div>
      </div>
    </a>
  </div>
</section>

<section class="section section--surface">
  <div class="wrap">
    <div class="section__head">
      <div>
        <span class="section__kicker">Latest Notes</span>
        <h2 class="section__title">최근 리서치</h2>
      </div>
      <a class="section__link" href="/feed.xml">RSS로 구독</a>
    </div>
    <div class="grid grid--3">
      {cards}
    </div>
    <div class="ad-slot" data-ad-slot="home-bottom">
      <span class="ad-slot__label">Advertisement</span>
      <!-- AdSense Ready : 홈 하단 슬롯 -->
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head">
      <div>
        <span class="section__kicker">Sections</span>
        <h2 class="section__title">다섯 갈래. 어디부터 볼지</h2>
      </div>
    </div>
    <div class="cats">
      {cat_tiles}
    </div>
  </div>
</section>

<section class="section section--surface">
  <div class="wrap">
    <div class="grid grid--2" style="align-items:center;gap:48px">
      <div>
        <span class="section__kicker">About the author</span>
        <h2 class="section__title" style="margin-bottom:16px">낮엔 공급망, 밤엔 차트</h2>
        <p style="font-size:15.5px;line-height:1.9;color:#64748b;margin:0 0 14px">수출입과 공급망을 다루는 30대 SCM 실무자다. 회사에서 쓰는 숫자와 시장에서 쓰는 숫자가 결국 같은 언어라는 걸 알게 된 뒤로 매일 한 편씩 기록을 남긴다.</p>
        <p style="font-size:15.5px;line-height:1.9;color:#64748b;margin:0 0 24px">화려한 예측 대신 어떤 지표를 어떤 순서로 확인하면 덜 흔들리는지에 집중한다. 판단은 읽는 사람 몫이고, 내 일은 재료를 깔끔하게 놓는 것까지다.</p>
        <a class="btn btn--ghost" href="/about/">소개 더 보기</a>
      </div>
      <div style="text-align:center">
        <img src="/assets/images/owen-profile.jpg" alt="오웬 프로필 캐릭터" width="600" height="600" style="max-width:300px;margin:0 auto;border-radius:24px;border:1px solid #e6eaf0">
      </div>
    </div>
  </div>
</section>"""

    jsonld = [
        {"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": BASE,
         "description": "글로벌 매크로 · AI 반도체 공급망 · 자산관리 리서치 아카이브",
         "inLanguage": "ko-KR",
         "publisher": {"@type": "Person", "name": AUTHOR, "url": BASE + "/about/"}},
        {"@context": "https://schema.org", "@type": "Blog", "name": SITE, "url": BASE,
         "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": f"{BASE}/posts/{p['slug']}/",
                       "datePublished": p["date"]} for p in POSTS]},
    ]
    return page(
        "Owen Research | 글로벌 매크로 · AI 반도체 · 자산관리",
        "금리와 유가, AI 반도체 공급망, 연말정산과 청약까지. 30대 직장인이 매일 숫자로 정리하는 리서치 아카이브.",
        "/", body, active="home", jsonld=jsonld,
    )


# ------------------------------------------------------------------- post page
AD_TOP = '''<div class="ad-slot ad-slot--article" data-ad-slot="article-top">
          <span class="ad-slot__label">Advertisement</span>
          <!-- AdSense Ready : 본문 상단(타이틀 직후) 슬롯 -->
        </div>'''
AD_MID = '''<!-- AdSense Ready : 본문 중단 슬롯 -->
        <div class="ad-slot ad-slot--article" data-ad-slot="article-mid">
          <span class="ad-slot__label">Advertisement</span>
        </div>'''
AD_BOTTOM = '''<div class="ad-slot ad-slot--article" data-ad-slot="article-bottom">
          <span class="ad-slot__label">Advertisement</span>
          <!-- AdSense Ready : 결론 직후 슬롯 -->
        </div>'''


def insert_mid_ad(body_html):
    """본문 중단(절반 지점 h2 앞)에 광고 슬롯 삽입"""
    parts = re.split(r'(?=<h2 id="sec-)', body_html)
    if len(parts) < 3:
        return body_html
    cut = max(1, len(parts) // 2)
    return "".join(parts[:cut]) + AD_MID + "".join(parts[cut:])


def build_post(p):
    raw = read(os.path.join("content", p["body"]))
    body_html, toc = add_heading_ids(raw)
    body_html = insert_mid_ad(body_html)
    rt = reading_time(raw)
    cat_key = p["category"]
    cat_name = CAT_MAP[cat_key][0]
    tags = "".join(f'<span class="tag">#{html.escape(t)}</span>' for t in p["tags"])
    others = [q for q in POSTS if q["slug"] != p["slug"]][:2]
    related = "\n".join(post_card(q) for q in others)

    jsonld = [
        {"@context": "https://schema.org", "@type": "BlogPosting",
         "headline": p["title"], "description": p["dek"],
         "datePublished": p["date"], "dateModified": p["date"],
         "inLanguage": "ko-KR",
         "image": [f"{BASE}/assets/images/{p['og']}"],
         "author": {"@type": "Person", "name": AUTHOR, "url": f"{BASE}/about/"},
         "publisher": {"@type": "Organization", "name": SITE, "logo": {"@type": "ImageObject", "url": f"{BASE}/assets/icon.svg"}},
         "mainEntityOfPage": {"@type": "WebPage", "@id": f"{BASE}/posts/{p['slug']}/"},
         "keywords": ", ".join(p["tags"]),
         "articleSection": cat_name},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": cat_name, "item": f"{BASE}/category/{cat_key}/"},
            {"@type": "ListItem", "position": 3, "name": p["title"], "item": f"{BASE}/posts/{p['slug']}/"},
        ]},
    ]

    toc_box = f"""<div class="side__box side__box--toc">
        <div class="side__title">In this note</div>
        {build_toc(toc)}
      </div>""" if toc else ""
    mobile_toc = f"""<details class="toc-mobile" open>
          <summary>이 글의 목차 <span>{len(toc)}개 섹션</span></summary>
          {build_toc(toc)}
        </details>""" if toc else ""
    prev_next = "".join(
        f'<a class="pn__item" href="/posts/{q["slug"]}/"><span class="pn__label">{"다음 글" if i == 0 else "이전 글"}</span><span class="pn__title">{html.escape(q["nav_title"])}</span></a>'
        for i, q in enumerate(others))

    body = f"""<div class="progress" aria-hidden="true"></div>
<div class="wrap">
  <article>
    <header class="article-head">
      <nav class="breadcrumb" aria-label="위치">
        <a href="/">Home</a><span class="sep">/</span>
        <a href="/category/{cat_key}/">{cat_name}</a><span class="sep">/</span>
        <span>{html.escape(p['nav_title'])}</span>
      </nav>
      <span class="article-cat">{cat_name}</span>
      <h1 class="article-title">{html.escape(p['title'])}</h1>
      <p class="article-dek">{html.escape(p['dek'])}</p>
      <div class="article-meta">
        <div class="article-meta__author">
          <img class="article-meta__avatar" src="/assets/images/owen-profile.jpg" alt="오웬" width="600" height="600">
          <div><span class="article-meta__name">Owen</span><span class="article-meta__role">Global Macro · AI/Semicon SCM</span></div>
        </div>
        <span class="spacer"></span>
        <time datetime="{p['date']}">{fmt_date(p['date'], True)}</time>
        <span>·</span><span>{rt}분 읽기</span>
      </div>
      {AD_TOP}
    </header>
    <div class="article-layout">
      <div class="article-body">
        {mobile_toc}
        {body_html}
        {AD_BOTTOM}
        <footer class="article-foot">
          <div class="tag-list">{tags}</div>
          <div class="share">
            <span class="share__label">Share</span>
            <button type="button" data-share="copy">링크 복사</button>
            <button type="button" data-share="x">X</button>
            <button type="button" data-share="native">공유하기</button>
          </div>
          <div class="author-box">
            <img src="/assets/images/owen-profile.jpg" alt="오웬 프로필" width="600" height="600">
            <div>
              <div class="author-box__name">Owen</div>
              <div class="author-box__role">GLOBAL MACRO · AI/SEMICON SCM · WEALTH</div>
              <p>수출입과 공급망을 다루는 30대 SCM 실무자. 회사의 숫자와 시장의 숫자를 같은 언어로 읽으며 매일 한 편씩 남긴다.</p>
            </div>
          </div>
          <p class="article-foot__note"><strong>투자 유의</strong> · 이 글은 개인의 리서치 기록이며 특정 종목의 매수·매도 권유가 아닙니다. 수치는 작성 시점 기준으로 이후 달라질 수 있고, 투자 판단과 결과는 투자자 본인에게 있습니다.</p>
          <div class="article-tools">
            <div class="fontsize" role="group" aria-label="글자 크기">
              <span>글자 크기</span>
              <button type="button" data-font="down" aria-label="글자 작게">A−</button>
              <button type="button" data-font="reset" aria-label="기본 크기">A</button>
              <button type="button" data-font="up" aria-label="글자 크게">A+</button>
            </div>
            <div class="feedback" data-feedback>
              <span>이 노트가 도움이 되었나요?</span>
              <button type="button" data-vote="up">도움됐어요</button>
              <button type="button" data-vote="down">아쉬워요</button>
            </div>
          </div>
        </footer>
      </div>
      <aside class="side">
        {toc_box}
        <div class="side__box">
          <div class="side__title">About</div>
          <div class="side__profile">
            <img src="/assets/images/owen-profile.jpg" alt="오웬" width="600" height="600">
            <strong>Owen</strong>
            <p class="side__note">글로벌 매크로와 AI 반도체 공급망, 월급쟁이의 자산관리를 숫자로 정리한다.</p>
            <div class="side__links">
              <a href="/posts/notice-2026/">블로그 안내 · 시리즈 지도 →</a>
              <a href="/category/global-macro/">GLOBAL MACRO 전체 →</a>
              <a href="/feed.xml">RSS 구독 →</a>
            </div>
          </div>
        </div>
        <div class="side__box" style="background:#f8fafc">
          <div class="side__title">Research Note</div>
          <p class="side__note">모든 수치는 발행 시점 기준이다. 시장 상황이 바뀌면 결론도 바뀐다.</p>
        </div>
      </aside>
    </div>
  </article>
  <nav class="pn" aria-label="이전·다음 글">{prev_next}</nav>
</div>

<section class="section section--surface">
  <div class="wrap">
    <div class="section__head">
      <div><span class="section__kicker">Keep reading</span><h2 class="section__title">이어서 읽기</h2></div>
    </div>
    <div class="grid grid--2">{related}</div>
  </div>
</section>"""

    return page(f"{p['nav_title']} | {SITE}", p["dek"], path=f"/posts/{p['slug']}/",
                body=body, active=cat_key, og=p["og"], og_type="article", jsonld=jsonld)


# --------------------------------------------------------------- category page
def build_category(key):
    name, desc, long = CAT_MAP[key]
    items = [p for p in POSTS if p["category"] == key]
    cards = "\n".join(post_card(p) for p in items)
    if items:
        inner = f'<div class="grid grid--3">{cards}</div>'
    else:
        inner = """<div class="empty">
      <h2 class="empty__title">첫 노트를 준비하고 있습니다</h2>
      <p>이 섹션은 매일 채워진다. 그동안 <a href="/">홈에서 전체 리서치</a>를 보거나 <a href="/feed.xml">RSS</a>로 구독해 두면 첫 글이 올라올 때 바로 받는다.</p>
      <a class="btn btn--primary" href="/">전체 리서치 보기</a>
    </div>"""
    body = f"""<section class="section">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="위치"><a href="/">Home</a><span class="sep">/</span><span>{name}</span></nav>
    <div style="margin-top:26px">
      <span class="article-cat">Section</span>
      <h1 class="article-title" style="font-size:clamp(30px,3.6vw,42px)">{name}</h1>
      <p class="article-dek">{long}</p>
    </div>
    <div style="margin-top:40px">{inner}</div>
    <div class="ad-slot" data-ad-slot="category-bottom"><span class="ad-slot__label">Advertisement</span><!-- AdSense Ready : 카테고리 하단 --></div>
  </div>
</section>"""
    jsonld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": f"{name} | {SITE}",
              "url": f"{BASE}/category/{key}/", "description": long}
    return page(f"{name} | {SITE}", long, path=f"/category/{key}/", body=body, active=key, jsonld=jsonld)


# ------------------------------------------------------------------ about page
def build_about():
    body = f"""<section class="section">
  <div class="wrap" style="max-width:900px">
    <nav class="breadcrumb"><a href="/">Home</a><span class="sep">/</span><span>About</span></nav>
    <div style="margin-top:28px;display:grid;grid-template-columns:200px 1fr;gap:40px;align-items:start" class="about-grid">
      <img src="/assets/images/owen-profile.jpg" alt="오웬 프로필 캐릭터" width="600" height="600" style="border-radius:20px;border:1px solid #e6eaf0">
      <div>
        <span class="article-cat">About</span>
        <h1 class="article-title" style="font-size:clamp(28px,3.4vw,38px);margin-top:12px">낮엔 공급망,<br>밤엔 차트</h1>
        <p class="article-dek" style="margin-top:16px">수출입과 공급망을 다루는 30대 SCM 실무자다. 회사에서 쓰는 숫자와 시장에서 쓰는 숫자가 결국 같은 언어라는 걸 알게 된 뒤로 매일 한 편씩 남긴다.</p>
      </div>
    </div>
    <div class="article-body" style="margin-top:44px;max-width:none">
      <h2>무엇을 쓰나</h2>
      <p>금리와 유가, 수급. HBM과 파운드리, AI 서버 발주. 청약과 절세, 현금흐름. 세 주제는 따로 떨어져 있지 않다. 금리가 오르면 할인율이 바뀌고, 할인율이 바뀌면 반도체 밸류에이션이 흔들리고, 그 흔들림이 월급 통장의 적립식 매수 단가를 바꾼다. 회사에서 보는 공급망 숫자도 결국 같은 시장의 다른 얼굴이다.</p>

      <h2>어떻게 쓰나</h2>
      <p>예측을 자랑하지 않는다. 대신 <strong>어떤 숫자를 어떤 순서로 확인하면 덜 흔들리는지</strong>를 남긴다. 모든 글에는 ① 근거가 된 지표, ② 반대 시나리오, ③ 그래서 무엇을 하지 않을지가 들어간다. 결론은 길게 쓰지 않는다. 맞히는 글보다 틀렸을 때 덜 다치는 글이 오래 간다.</p>

      <blockquote><p>숫자는 차트에 있고 사람은 뉴스와 수급에 있다.<br>이 기록은 그 둘을 매일 한 번씩 맞춰보는 작업이다.</p></blockquote>

      <h2>어디에 있나</h2>
      <ul>
        <li>이 사이트는 검색과 아카이브용 미러다. 모든 글이 카테고리별로 정리된다.</li>
        <li><a href="https://blog.naver.com/cjfdl41" target="_blank" rel="noopener">네이버 블로그</a>는 같은 글을 연재하는 원본 채널이다.</li>
        <li><a href="https://github.com/Owen-YC" target="_blank" rel="noopener">GitHub</a>에는 이 사이트 소스와 사이드 프로젝트가 있다.</li>
      </ul>

      <h2>연락</h2>
      <p>오탈자나 데이터 오류, 다뤄줬으면 하는 종목이 있으면 네이버 블로그 댓글로 남겨 달라. 확인하는 대로 글에 반영하고 정정 이력을 남긴다. 숫자가 틀린 걸 찾아주면 그게 제일 반갑다.</p>

      <p style="margin-top:2em"><a class="btn btn--primary" href="/posts/notice-2026/">블로그 안내 · 시리즈 지도 보기</a></p>
    </div>
  </div>
</section>
<style>@media(max-width:700px){{.about-grid{{grid-template-columns:1fr !important}}.about-grid img{{max-width:180px}}}}</style>"""
    jsonld = {"@context": "https://schema.org", "@type": "AboutPage", "name": f"About | {SITE}",
              "url": BASE + "/about/", "mainEntity": {"@type": "Person", "name": AUTHOR, "jobTitle": "Supply Chain Specialist"}}
    return page(f"About | {SITE}", "Owen Research를 쓰는 사람과 글쓰기 원칙.", "/about/", body, active="about", jsonld=jsonld)


def build_404():
    body = """<section class="err">
  <div class="wrap">
    <p class="err__code">404</p>
    <h1 class="article-title" style="margin:0 auto 14px;font-size:32px">페이지를 찾을 수 없습니다</h1>
    <p style="color:#64748b;margin:0 auto 28px;max-width:32em">주소가 바뀌었거나 아직 발행되지 않은 노트입니다.</p>
    <a class="btn btn--primary" href="/">홈으로</a>
  </div>
</section>"""
    return page(f"페이지를 찾을 수 없습니다 | {SITE}", "404", "/404.html", body)


# ------------------------------------------------------------------ sitemap etc
def build_sitemap():
    urls = [("/", "2026-12-03", "1.0")]
    for key, *_ in CATEGORIES:
        urls.append((f"/category/{key}/", "2026-12-03", "0.7"))
    urls.append(("/about/", "2026-12-03", "0.5"))
    for p in POSTS:
        urls.append((f"/posts/{p['slug']}/", p["date"][:10], "0.9"))
    items = "\n".join(
        f"  <url><loc>{BASE}{u}</loc><lastmod>{m}</lastmod><priority>{pr}</priority></url>" for u, m, pr in urls)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{items}
</urlset>
"""


def build_robots():
    return f"""User-agent: *
Allow: /

Sitemap: {BASE}/sitemap.xml
"""


def build_feed():
    entries = []
    for p in POSTS:
        entries.append(f"""  <entry>
    <title>{html.escape(p['title'])}</title>
    <link href="{BASE}/posts/{p['slug']}/"/>
    <id>{BASE}/posts/{p['slug']}/</id>
    <updated>{p['date']}</updated>
    <summary>{html.escape(p['dek'])}</summary>
    <category term="{CAT_MAP[p['category']][0]}"/>
  </entry>""")
    joined = "\n".join(entries)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="ko">
  <title>{SITE}</title>
  <subtitle>글로벌 매크로 · AI 반도체 · 자산관리 리서치</subtitle>
  <link href="{BASE}/feed.xml" rel="self"/>
  <link href="{BASE}/"/>
  <id>{BASE}/</id>
  <updated>{POSTS[0]['date']}</updated>
  <author><name>Owen</name></author>
{joined}
</feed>
"""


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)

    # static
    shutil.copytree(os.path.join(ROOT, "static", "assets"), os.path.join(OUT, "assets"))

    # pages
    files = {"/": "index.html", "/about/": "about/index.html", "/404.html": "404.html"}
    write = lambda rel, content: (os.makedirs(os.path.dirname(os.path.join(OUT, rel)) or OUT, exist_ok=True),
                                  open(os.path.join(OUT, rel), "w", encoding="utf-8").write(content))
    write("index.html", build_home())
    write("about/index.html", build_about())
    write("404.html", build_404())
    for p in POSTS:
        write(f"posts/{p['slug']}/index.html", build_post(p))
    for key, *_ in CATEGORIES:
        write(f"category/{key}/index.html", build_category(key))
    write("sitemap.xml", build_sitemap())
    write("robots.txt", build_robots())
    write("feed.xml", build_feed())
    write(".nojekyll", "")

    print("built:",
          len([f for _, _, fs in os.walk(OUT) for f in fs]), "files")


if __name__ == "__main__":
    main()
