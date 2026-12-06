#!/usr/bin/env python3
"""
Owen Research. 정적 사이트 빌더 v3
사용법: python3 build.py
결과물: output/ 폴더 (그대로 GitHub Pages 루트로 배포)

v3 (2026-12-03) 추가
 - robots.txt: 검색봇 + AI 크롤러(GEO) 전면 허용
 - sitemap.xml: lastmod/changefreq/priority + 이미지 사이트맵
 - rss.xml: RSS 2.0 전체 피드(content:encoded) · feed.xml(Atom) 병행
 - 전 페이지 head: canonical·keywords·hreflang·OG article 메타
 - 글마다 JSON-LD Article + FAQPage + BreadcrumbList
 - 상단 TOC·읽는 시간 배지·FAQ 박스·함께 읽을 글 카드
 - 트레이딩뷰 제휴 CTA + 표시광고법 고지
 - IndexNow 키 파일 발행
"""
import os, re, html, json, shutil
from datetime import datetime, timezone, timedelta
from email.utils import format_datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "output")
BASE = "https://owen-yc.github.io"
ASSET_V = "20261203b"
SITE = "Owen Research"
AUTHOR = "Owen"
AUTHOR_ROLE = "Global Macro · AI/Semicon Supply Chain · Wealth"
KST = timezone(timedelta(hours=9))

# IndexNow: 파일명 = 키, 내용 = 키 (Bing·Yandex·Naver 등 참여 엔진 즉시 색인)
INDEXNOW_KEY = "owenyc20261203c4f19a7d8b2e6"

# 트레이딩뷰 파트너 (표시광고법 고지 문구와 함께 노출)
TV_AFF = "https://www.tradingview.com/?aff_id=1176684"
NAVER_BLOG = "https://blog.naver.com/cjfdl41"
GITHUB_URL = "https://github.com/Owen-YC"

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
        slug="oracle-orcl-lease-288b-20261206",
        title="오라클 수주잔고 6,640억 달러, 그 반대편에 380조 원 리스가 있습니다",
        nav_title="오라클 6,640억 잔고와 380조 원 리스",
        dek="12월 4일 오라클은 9.44% 빠진 97.52달러로 마감했습니다. 5년 CDS는 384.87bp로 사상 최고입니다. 분기 매출은 30% 늘었는데 잉여현금흐름은 -54억 달러, 장부 밖 리스는 2,880억 달러입니다. 청구서가 매출보다 먼저 오는 구조를 공시로 뜯었습니다.",
        category="analyst",
        date="2026-12-06T15:30:00+09:00",
        updated="2026-12-06T15:30:00+09:00",
        hero="01_thumb-orcl20261206.png",
        hero_alt="오라클 52주 고점 대비 61% 하락, 장부 밖 리스 380조 원 리서치 카드",
        og="og-orcl-20261206.jpg",
        body="orcl20261206.html",
        tags=["오라클", "ORCL", "AI데이터센터", "수주잔고", "CDS", "오픈AI", "데이터센터리스", "클라우드인프라", "미국주식", "종목분석"],
        summary="오라클 2026년 12월 4일 9.44% 급락과 5년 CDS 384.87bp 사상 최고. 2027회계연도 1분기 매출 193억 달러(+30%), 클라우드 인프라 74억 달러(+121%), 수주잔고 6,640억 달러, 설비투자 285억 달러. 10-Q 주석 6번의 미개시 리스 2,880억 달러와 15~19년 계약, 매출 기준 고객 집중 10% 미만과 잔고 기준 오픈AI 추정 45%, 전력·메모리 병목, 2028회계연도 Bull·Base·Bear 시나리오.",
        faq=[
            ("오라클 주가가 12월 4일 9.44% 빠진 이유는 무엇인가요?",
             "실적이 아니라 고객 뉴스였습니다. 월스트리트저널이 오픈AI의 11월 말 연환산 매출이 500억 달러로 내부 4분기 목표보다 20% 낮다고 보도했습니다. 오라클은 오픈AI의 1차 컴퓨팅 공급사이고, 수주잔고의 상당 부분이 이 계약입니다. 같은 날 5년 CDS가 384.87bp로 사상 최고를 찍었고 2031년물 수익률도 8.47%까지 올랐습니다."),
            ("2,880억 달러 리스는 부채인가요?",
             "회계상 부채로 잡히지 않습니다. 미국 기준은 사용이 시작되는 날 자산과 부채를 인식하는데, 이 리스는 2027회계연도 2분기부터 2029회계연도 사이에 개시됩니다. 그래서 8월 31일 재무상태표와 리스 만기표에 없습니다. 경제적으로는 15~19년치 지급 의무라서 빚과 같은 성격입니다."),
            ("수주잔고 6,640억 달러는 언제 매출이 되나요?",
             "1년 안에 13%인 866억 달러, 3년 안에 50%가 매출로 인식됩니다. 5년 안에 84%입니다. 오픈AI 계약 매출은 회계연도 2028년부터 본격화되는데, 리스는 그보다 먼저 개시됩니다. 이 시차가 2027회계연도 이익 증가율을 6%대로 묶는 이유입니다."),
            ("CDS 384.87bp는 부도 확률인가요?",
             "아닙니다. 5년간 명목 1,000만 달러를 보호하는 비용을 연간으로 환산한 값입니다. 시장이 오라클 위험을 투기등급 지수와 비슷한 수준으로 값 매겼다는 뜻이고, 단기 유동성 위기와는 다른 이야기입니다. 8월 말 현금 364억 달러는 1년 내 만기 차입금의 4.7배였습니다."),
        ],
        related=[("broadcom-avgo-20261205", "AI 매출 4배인데 총이익률이 73%로 내려간 회사"),
                 ("ai-margin-memory-20261203", "AI 이익이 반도체 안에서 옮겨간 자리")],
    ),
    dict(
        slug="bitcoin-quantum-panic-20261205",
        title="비트코인 -17% 폭락, 실제 해킹은 0건입니다. 남은 건 금리와 ETF였습니다",
        nav_title="비트코인 -17%, 실제 해킹은 0건",
        dek="48시간 만에 5만 달러가 무너졌고 지갑에서 사라진 코인은 0개입니다. 미국 정부 성명은 '즉각적 위협 아님'이었고 증명도 논문도 나오지 않았습니다. 대신 12월 9일 금리 인상 확률 99%, ETF 순유출 12억 5천만 달러, 청산 22억 달러가 겹쳐 있었습니다.",
        category="global-macro",
        date="2026-12-05T21:40:00+09:00",
        updated="2026-12-05T21:40:00+09:00",
        hero="01_thumb-crypto20261205.png",
        hero_alt="비트코인 17% 급락과 양자컴퓨터 해킹 루머, 실제 해킹 0건 팩트체크 카드",
        og="og-crypto-20261205.jpg",
        body="crypto20261205.html",
        tags=["비트코인", "양자컴퓨터", "양자내성암호", "PQC", "비트코인ETF", "IBIT", "MVRV", "12월FOMC", "크립토", "미국증시"],
        summary="비트코인 12월 3~5일 급락 팩트체크. NSA·CISA·백악관 공동성명, 앤트로픽 격자 문제 발표, 슈크렐리 P=BQP 루머와 오픈AI 부인, secp256k1과 P-256 차이, ML-DSA 서명 2,420바이트, IBIT 평균 매입가 80,909달러와 45.8% 손실, ETF 순유출 12억 5천만 달러, MVRV 0.86과 200주선, 12월 9일 FOMC와 10일 CPI 일정.",
        faq=[
            ("비트코인이 양자컴퓨터에 해킹당한 건가요?",
             "아닙니다. 2026년 12월 5일까지 공개된 해킹 사례도 증명도 논문도 없습니다. 미국 국가안보국과 CISA, 백악관 국가사이버국장실은 공동 성명에서 AI 기업들이 알려 온 발견이 '즉각적이고 광범위한 위협은 아니다'라고 명시했습니다. 오픈AI 연구원 댄 로버츠도 12월 4일 '우리는 이런 결과를 갖고 있지 않다'고 밝혔습니다."),
            ("그럼 왜 17%나 떨어졌나요?",
             "12월 9일 FOMC에서 25bp 인상을 99~100% 확률로 반영한 금리 부담, 12월 3~4일 이틀간 12억 5천만 달러의 비트코인 현물 ETF 순유출, 24시간 22억 달러 규모 선물 청산이 겹쳤습니다. 여기에 오픈AI 매출 부진과 엔비디아 10-Q 지연 보도로 나스닥이 2.37% 빠지며 위험자산 전반이 눌렸습니다."),
            ("비트코인이 쓰는 암호는 뭔가요?",
             "서명에 secp256k1 타원곡선을 씁니다. 마틴 슈크렐리가 지목한 P-256은 패스키와 애플 기기 보안 칩에 쓰이는 다른 곡선입니다. 같은 타원곡선 계열이지만 같은 문은 아니어서 P-256 관련 주장만으로 비트코인 지갑이 열리지는 않습니다."),
            ("온체인 지표는 지금 어떤가요?",
             "12월 5일 실현가격 5만 2,030달러 대비 가격이 4만 3,287달러로 MVRV 0.86입니다. 2023년 이후 처음으로 1 아래로 내려왔습니다. 200주 이동평균 6만 8,466달러보다 37% 아래이고 푸엘 멀티플 0.60, 공포탐욕지수 9입니다. 지표는 바닥 구간을 가리키지만 반등 시점을 보장하지는 않습니다."),
        ],
        related=[("kospi-crash-nfp-20261204", "5,241.55로 끝난 금요일의 수급"),
                 ("ai-margin-memory-20261203", "AI 이익이 반도체 안에서 옮겨간 자리")],
    ),
    dict(
        slug="broadcom-avgo-20261205",
        title="브로드컴 AI 매출은 4배가 되는데 총이익률은 78%에서 73%로 내려갑니다",
        nav_title="브로드컴, AI 매출 4배와 총이익률 73%",
        dek="2027년 AI 매출 1,150억, 2028년 2,300억 달러. 회사는 공급까지 확보했다고 말합니다. 그런데 총이익률은 78%에서 75.0%, 73%로 세 번 연속 내려갑니다. SEC 10-K와 3분기 콜로 원가 구조와 고객 집중, 보증 430억 달러를 뜯었습니다.",
        category="analyst",
        date="2026-12-05T17:20:00+09:00",
        updated="2026-12-05T17:20:00+09:00",
        hero="01_thumb-avgo20261205b.png",
        hero_alt="브로드컴 AI 매출 4배인데 총이익률 73%, 12월 10일 실적 D-4 카드",
        og="og-avgo-20261205b.jpg",
        body="avgo20261205.html",
        tags=["브로드컴", "AVGO", "AI반도체", "커스텀ASIC", "총이익률", "HBM", "CoWoS", "구글TPU", "미디어텍", "종목분석"],
        summary="브로드컴 2026회계연도 3분기 실적과 4분기 가이던스, SEC 10-K 5개년 재무, 단일 유통사 매출 32%, 경쟁사 4사 밸류에이션, CoWoS 병목, 630억 달러 외부 금융과 430억 달러 잔존가치 보증, 2027년 Bull/Base/Bear 시나리오.",
        faq=[
            ("브로드컴이 2026년 12월 4일 7.82% 빠진 이유는 무엇인가요?",
             "실적이 아니라 뉴스였습니다. 월스트리트저널이 오픈AI의 11월 말 연환산 매출이 500억 달러로 두 달 전과 비슷하고 내부 4분기 목표보다 20% 낮다고 보도했습니다. 브로드컴은 오픈AI와 10기가와트 규모 맞춤형 가속기 공급 계약을 맺고 있어 고객의 지불 능력이 매출 일정과 직결됩니다. 같은 날 구글이 TPU 두 번째 공급사로 미디어텍을 추가했다는 보도와 목표주가 하향도 겹쳤습니다."),
            ("AI 매출이 두 배가 되는데 총이익률은 왜 내려가나요?",
             "XPU 매출 비중이 커지고 XPU에 탑재되는 HBM 용량이 늘어나기 때문입니다. 브로드컴이 직접 사서 넣는 메모리와 기판 원가가 매출로 통과되면서 부가가치 비율이 낮아집니다. 실제로 Non-GAAP 총이익률은 2025회계연도 4분기 78%에서 2026회계연도 3분기 75.0%, 4분기 가이던스 73%로 내려갔습니다."),
            ("브로드컴의 고객 집중도는 어느 정도인가요?",
             "2025회계연도 사업보고서 기준으로 반도체 고객 한 곳이 매출의 32%를 차지했고 이 고객은 유통사입니다. 매출채권에서는 같은 고객이 44%입니다. 최종 고객 기준 상위 5곳이 매출의 약 40%이고 중국·홍콩 비중은 16.7%입니다."),
            ("잔존가치 보증 430억 달러는 어떤 의미인가요?",
             "고객이 칩을 살 돈을 외부 금융으로 조달하고, 브로드컴이 그 칩의 잔존가치를 보증하는 구조입니다. 2026년 10월 말 공시에서 특수목적법인에 대한 보증 한도가 최대 430억 달러로 드러났습니다. 이 보증은 부채로 잡히지 않아 부채비율 지표에 나타나지 않습니다. 지금까지 실제 지급액은 없지만 고객이 칩값을 치르지 못하거나 칩 가치가 떨어지면 손실이 브로드컴으로 넘어옵니다."),
        ],
    ),
    dict(
        slug="notice-2026",
        title="[필독] 30대 직장인 오웬의 이중생활, 돈 되는 네 갈래만 골라 읽는 법",
        nav_title="[필독] 30대 직장인 오웬의 이중생활",
        dek="12월에 환급금 계산기만 돌리는 사이 계좌는 조용히 갈린다. 숫자로 돈을 버는 사람이 매일 여는 네 갈래와 읽는 순서를 3분으로 압축했다.",
        category="global-macro",
        date="2026-12-02T23:40:00+09:00",
        updated="2026-12-03T09:00:00+09:00",
        hero="hero-notice.jpg",
        hero_alt="NOTICE · SERIES HUB. 오웬 리서치 시리즈 안내 썸네일",
        og="og-notice.jpg",
        body="notice.html",
        tags=["공지", "블로그 안내", "시리즈 허브", "미국증시", "청약", "연말정산"],
        pinned=True,
        notice=True,
        summary="블로그 소개, 네 갈래 시리즈 지도, 읽는 순서, 이웃추가 안내.",
        faq=[
            ("이 블로그는 어떤 글을 올리나요?",
             "네 갈래다. 한 종목을 5년으로 뜯는 종목분석, 금리·유가·수급으로 미장을 읽는 GLOBAL MACRO와 AI·SEMICON, 생애최초 청약과 최소 필요 현금을 계산하는 REAL ESTATE, 연말정산과 절세·카드·생활 금융을 다루는 MONEY·LIFE. 예측보다 어떤 숫자를 어떤 순서로 확인하면 덜 흔들리는지를 남긴다."),
            ("처음 왔다면 어떤 글부터 읽어야 하나요?",
             "공지 다음에 미 국채 5%와 반도체 급등을 다룬 미장 리서치 노트, 그다음 12월 연말정산 4계명 순서다. 세 편이면 이 블로그가 무엇을 하는 곳인지 감이 온다. 그 뒤에는 관심 카테고리 하나만 골라 매일 아침 열어 보면 된다."),
            ("새 글은 어떻게 받나요?",
             "RSS 리더에서 owen-yc.github.io/feed.xml 을 구독하면 새 글이 올라올 때 바로 받는다. 네이버 블로그(blog.naver.com/cjfdl41)에서도 같은 글을 연재하며, 이웃추가를 해두면 알림으로 온다."),
            ("광고나 제휴 링크가 들어 있나요?",
             "일부 글에는 트레이딩뷰 제휴 링크가 포함된다. 링크를 통한 유료 가입 시 수수료를 받지만 이용 가격은 달라지지 않는다. 어떤 글에도 특정 종목의 매수·매도 권유는 쓰지 않는다."),
        ],
        related=[("year-end-tax-2026", "12월 31일 전에 넣어야 하는 돈의 계산"),
                 ("us-treasury-5pct-semiconductor", "금리와 반도체를 같은 날 숫자로 읽는 법")],
    ),
    dict(
        slug="year-end-tax-2026",
        title="연말정산 148만 원, 12월 31일에 다 갈린다. 30대 직장인이 놓치는 절세 4계명",
        nav_title="연말정산 148만 원, 12월 31일에 다 갈린다",
        dek="연금저축 600 + IRP 300 = 900만 원. 31일 밤에 이체하면 다음 해로 넘어간다. 환급액이 실제로 갈리는 네 지점과 계산식을 그대로 붙였다.",
        category="money-life",
        date="2026-12-02T23:05:00+09:00",
        updated="2026-12-02T23:05:00+09:00",
        hero="hero-tax.jpg",
        hero_alt="12월 연말정산 148만 원 환급 절세 4계명 썸네일",
        og="og-tax.jpg",
        body="tax.html",
        tags=["연말정산", "연금저축", "IRP", "세액공제", "월세세액공제", "ISA", "절세"],
        summary="연금저축·IRP 900만 원, 카드 25% 문턱, 월세 세액공제, ISA 60일 전환.",
        faq=[
            ("IRP에 900만 원을 몰아넣어도 세액공제가 되나요?",
             "공제는 된다. 다만 IRP는 위험자산을 70%까지만 담을 수 있고 중도 인출이 주택 구입이나 6개월 이상 요양 같은 법정 사유로 묶인다. 연금저축 600만 원을 먼저 채우고 남은 300만 원만 IRP로 넣는 순서가 유리하다."),
            ("카드 공제 25% 문턱은 어떻게 채우나요?",
             "총급여의 25%를 넘게 쓴 금액부터 공제가 시작되고, 최저사용금액은 공제율이 낮은 신용카드 사용분부터 채워진다. 그래서 25%까지는 신용카드로 쓰고, 문턱을 넘긴 뒤 남은 결제를 체크카드와 현금영수증(공제율 30%)으로 바꾸는 순서가 맞다."),
            ("월세 세액공제는 어떻게 받나요?",
             "무주택 세대주이고 총급여 8,000만 원 이하면 월세의 17%(5,500만 원 초과는 15%)를 세액공제 받는다. 한도는 연 1,000만 원이다. 계약서 주소와 주민등록 주소가 같아야 하고 주민등록등본, 임대차계약서 사본, 계좌이체 내역을 회사에 내야 한다. 간소화 서비스에 자동으로 뜨지 않는 경우가 많다."),
            ("ISA 만기 자금은 어떻게 해야 하나요?",
             "만기 후 60일 안에 연금계좌로 옮기면 전환금액의 10%, 최대 300만 원까지 세액공제 대상이 추가된다. 300만 원이면 16.5% 구간에서 49만 5천 원이 더 돌아온다. 단순 이체가 아니라 금융사에 ISA 만기 전환으로 신청해야 인정된다."),
            ("IRP 입금 마감은 언제인가요?",
             "금융사 영업 마감 때문에 보통 12월 30일 오후 4시에 끊긴다. 31일 밤에 이체하면 다음 해 납입으로 넘어가 900만 원 한도가 사라진다. 29~30일에 넣고 입금 알림까지 확인하는 게 안전하다."),
        ],
        related=[("us-treasury-5pct-semiconductor", "금리가 오르면 내 계좌가 어떻게 흔들리는지"),
                 ("notice-2026", "이 블로그 네 갈래 시리즈 지도")],
    ),
    dict(
        slug="us-treasury-5pct-semiconductor",
        title="미 국채 5% 뚫고 반도체가 뛴 진짜 이유. 프리마켓이 먼저 경고했다",
        nav_title="미 국채 5% 뚫고 반도체가 뛴 이유",
        dek="10년물 5.05%, WTI +4.87%, 필라델피아 반도체 +4.71%. 같은 날 나온 세 숫자. 모순처럼 보인 하루의 연결고리는 텀 프리미엄 하나였다.",
        category="global-macro",
        date="2026-12-02T21:20:00+09:00",
        updated="2026-12-02T21:20:00+09:00",
        hero="hero-semicon.jpg",
        hero_alt="미 국채 5%와 반도체 급등을 다룬 리서치 노트 썸네일",
        og="og-macro.jpg",
        body="macro.html",
        tags=["미국증시", "매크로", "반도체", "금리", "호르무즈", "FOMC", "HBM"],
        summary="금리·유가 급등 속 반도체 급반등. 프리마켓 눌림의 이유와 12월 계좌를 지키는 세 가지 기준.",
        faq=[
            ("금리가 5%를 뚫었는데 반도체가 오른 이유는 무엇인가요?",
             "이날 금리 상승은 물가형이 아니라 성장형이었다. 10년물 5.05%는 텀 프리미엄이 먼저 반응한 결과이고, ISM 제조업 55.4와 JOLTS 구인 773만 건이 경기 버팀을 확인시켰다. HBM 수율 개선과 D램 고정가 인상이 12월 분기 협상에 힘을 실어 이익 증가율이 할인율 상승을 이겼다."),
            ("프리마켓에서 반도체가 다시 밀린 이유는 무엇인가요?",
             "두 가지다. AI 반도체 수출 규제를 다루는 하원 청문회가 매파 신호로 읽히면 밸류에이션 멀티플이 아니라 성장률 자체가 깎인다. 다른 하나는 실적 재료 소화다. 마벨과 크레도가 좋은 실적을 냈는데도 차익실현이 먼저 나왔다. 좋은 뉴스에 안 오르면 기대가 이미 가격에 들어갔다는 신호다."),
            ("12월 계좌를 지키는 기준은 무엇인가요?",
             "세 가지다. 10년물 5.1% 위에서는 3배 레버리지를 담지 않고, 12월 4일 고용과 8~9일 FOMC 앞에서는 현금 20~30%를 남기고, 좋은 뉴스에도 안 오르면 비중부터 줄인다. 수익률 1%p보다 계좌가 살아 있는 게 먼저다."),
            ("이번 주에 무엇을 확인해야 하나요?",
             "12월 2일 ADP 민간고용, 3일 젠슨 황 CEO 상원 청문회, 4일 비농업 고용, 8~9일 FOMC다. 시장 기본값은 25bp 인하이고 50bp 확률은 10%다. 점도표가 매파로 기울면 금리가 5% 위에 고착되고 레버리지와 성장주 변동성이 같이 커진다."),
        ],
        related=[("year-end-tax-2026", "12월에 실제로 환급받는 금액 계산"),
                 ("notice-2026", "처음이라면 읽는 순서")],
    ),
    dict(
        slug="ria-2026-12-31",
        title="RIA 2026년 12월 31일 종료: 5,000만 원 한도와 50% 공제 계산",
        nav_title="RIA 12월 31일 종료, 50% 공제 계산",
        dek="2025년 12월 23일 이전에 산 해외주식만 대상이다. 매도 결제일이 12월 31일을 넘으면 50% 공제는 사라지고, RIA 밖에서 다시 사면 공제율이 깎인다. 차익 2,000만 원 기준으로 220만 원이 갈리는 계산을 그대로 붙였다.",
        category="money-life",
        date="2026-12-03T10:54:00+09:00",
        updated="2026-12-03T10:54:00+09:00",
        hero="cover-ria.png",
        hero_alt="RIA 12월 31일 종료, 5,000만 원 감면 마지막 계산 썸네일",
        og="og-ria.jpg",
        body="ria2026.html",
        tags=["RIA", "국내시장복귀계좌", "해외주식양도세", "절세", "양도소득세", "12월31일", "재테크"],
        summary="RIA 12월 31일 종료. 50% 공제 계산과 결제일 함정, 재매수 페널티, 1년 인출 제한.",
        faq=[
            ("RIA 계좌는 언제까지 만들 수 있나요?", "2026년 12월 31일까지입니다. 계좌 개설과 해외주식 매도 결제가 모두 12월 31일 안에 끝나야 50% 공제를 받습니다."),
            ("RIA 5,000만 원은 수익 기준인가요?", "아닙니다. 매도대금 기준입니다. 5,000만 원어치를 팔아 2,000만 원을 벌었다면 2,000만 원에 공제율을 적용합니다."),
            ("RIA 공제율은 언제 기준인가요?", "매도 체결일이 아니라 매도결제일입니다. 5월까지 100%, 6~7월 80%, 8~12월 50%입니다."),
        ],
        related=[("us-stock-tax-dec30-2026", "12월 30일 매도 마감과 250만 원 공제 계산"),
                 ("year-end-preview-2026", "연말정산 미리보기 12월 18일 마감")],
    ),
    dict(
        slug="us-stock-tax-dec30-2026",
        title="미국주식 양도소득세 2026: 12월 30일 매도와 T+1 결제, 250만 원 공제",
        nav_title="미국주식 12월 30일 매도, T+1 결제",
        dek="양도소득세는 판 날이 아니라 결제된 날로 연도가 갈린다. 미국은 T+1이라 12월 30일 미장이 실질 마지노선이다. 250만 원 공제와 22%, 손익통산, 재매수 함정까지 숫자로 정리했다.",
        category="global-macro",
        date="2026-12-03T10:57:00+09:00",
        updated="2026-12-03T10:57:00+09:00",
        hero="cover-ustax.png",
        hero_alt="미국주식 12월 30일 매도 마감과 T+1 결제 썸네일",
        og="og-ustax.jpg",
        body="ustax2026.html",
        tags=["미국주식양도세", "양도소득세", "손익통산", "해외주식세금", "12월30일", "T+1결제", "절세"],
        summary="2026년 귀속 마지막 매도일 계산. T+1 결제, 250만 원 공제, 22%, 손익통산과 재매수 함정.",
        faq=[
            ("미국주식 양도세 마지막 매도일은 언제인가요?", "2026년 귀속은 12월 31일 결제분까지입니다. 미국 T+1 기준으로 12월 30일 미장 매도가 12월 31일 결제로 들어갑니다. 증권사 국내 결제 처리에 따라 12월 29일을 안전선으로 보는 곳도 있습니다."),
            ("해외주식 세율은 얼마인가요?", "양도차익에서 250만 원을 공제한 뒤 20%와 지방소득세 2%를 더해 22%입니다. 3억 원 초과 구간은 없습니다."),
            ("손실 종목을 팔고 다시 사도 세금이 줄어드나요?", "한국에는 워시세일 규정이 없어 손실 인정이 됩니다. 다만 RIA 계좌를 쓰는 경우 RIA 밖 재매수가 공제율을 깎습니다."),
        ],
        related=[("ria-2026-12-31", "RIA 50% 공제와 결제일 함정"),
                 ("us-treasury-5pct-semiconductor", "금리가 오르면 계좌가 흔들리는 순서")],
    ),
    dict(
        slug="year-end-preview-2026",
        title="2026년 귀속 연말정산 미리보기 12월 18일 마감: 환급액 계산 4단계",
        nav_title="연말정산 미리보기 12월 18일 마감",
        dek="미리보기는 12월 18일에 닫히지만 공제 요건은 12월 31일 기준이다. 남은 2주에 숫자를 바꾸는 네 개의 스위치와 2026년에 달라진 공제 세 가지를 순서대로 정리했다.",
        category="money-life",
        date="2026-12-03T11:01:00+09:00",
        updated="2026-12-03T11:01:00+09:00",
        hero="cover-yearend.png",
        hero_alt="연말정산 미리보기 12월 18일 마감 캘린더 썸네일",
        og="og-yearend.jpg",
        body="yearend2026.html",
        tags=["연말정산", "연말정산미리보기", "연금저축", "IRP", "세액공제", "월세세액공제", "ISA"],
        summary="연말정산 미리보기 12월 18일 마감. 연금계좌 900만, 카드 문턱, 월세 배우자 공제, ISA 전환.",
        faq=[
            ("연말정산 미리보기는 언제까지인가요?", "2026년 10월 28일부터 12월 18일까지입니다. 홈택스에서 장려금·연말정산·기부금, 편리한 연말정산, 연말정산 미리보기 순으로 들어갑니다."),
            ("12월 18일 이후 지출은 공제 못 받나요?", "아닙니다. 12월 18일은 미리보기 종료일이고 공제 요건은 12월 31일 기준입니다. 31일까지 쓴 금액이 2026년 귀속입니다."),
            ("2026년 연말정산에서 달라진 공제는 무엇인가요?", "카드 공제 한도가 자녀 수에 따라 350만 원, 400만 원으로 늘었고, 주소지가 다른 배우자도 월세 세액공제를 받을 수 있습니다. 자녀세액공제 대상은 9세 이상으로 올라갔습니다."),
        ],
        related=[("ria-2026-12-31", "RIA 12월 31일 종료, 50% 공제 계산"),
                 ("year-end-tax-2026", "12월 31일 전에 넣어야 하는 돈의 계산")],
    ),
    dict(
        slug="hdelectric-267260-3q26",
        title="HD현대일렉트릭 20% 급등: 수주잔고 88억 달러에 가린 북미 -40.9%",
        nav_title="HD현대일렉트릭 20% 급등, 잔고에 가린 -40.9%",
        dek="BAAJA 법안 하나로 하루에 20%가 올랐습니다. 그런데 3분기 북미 신규 수주는 40.9% 줄었고 AI 데이터센터 매출 비중은 5~10%입니다. 5개년 재무와 2027년 세 시나리오로 오늘 가격의 가정을 뜯었습니다.",
        category="analyst",
        date="2026-12-03T15:55:00+09:00",
        updated="2026-12-03T15:55:00+09:00",
        hero="01_cover-hde.png",
        hero_alt="HD현대일렉트릭 수주잔고 88억 달러와 북미 신규수주 -40.9% 리서치 카드",
        og="og-hde.jpg",
        body="hdelectric267260.html",
        tags=["HD현대일렉트릭", "267260", "전력기기", "수주잔고", "BAAJA", "변압기", "AI데이터센터", "종목분석"],
        summary="BAAJA 통과로 20% 급등. 5개년 재무, 3사 비교, 공급망 병목, 2027년 3대 시나리오와 북미 신규수주 -40.9%의 의미.",
        faq=[
            ("BAAJA가 통과하면 수주가 바로 늘어나나요?",
             "법은 절차를 줄이는 법입니다. 발주는 설계와 인허가를 다시 거쳐 2027~2029년에 나옵니다. 회사도 3분기 북미 신규 수주가 40.9% 줄었다고 공시했습니다."),
            ("수주잔고가 3년치면 안전한 것 아닌가요?",
             "잔고가 매출이 되는 속도는 생산능력에 묶여 있습니다. 증설은 2027년 하반기부터 순차적으로 들어옵니다. 그 사이 성장률은 분기 신규 수주가 결정합니다."),
            ("AI 데이터센터 수혜주로 봐도 되나요?",
             "노출은 커지고 있지만 아직 작습니다. 2026년 하이퍼스케일러 비중은 5~10%이고, 배전변압기 매출은 연 1,000~1,200억 원에서 2027년 최대 3,000억 원으로 늘어나는 그림입니다."),
        ],
        related=[("us-treasury-5pct-semiconductor", "금리와 반도체를 같은 날 숫자로 읽는 법"),
                 ("ria-2026-12-31", "연말 계좌를 지키는 절세 계산")],
    ),
    dict(
        slug="ai-margin-memory-20261203",
        title="밤 12시 젠슨 황 청문회, 엔비디아 마진 71% vs 메모리 87%",
        nav_title="젠슨 황 청문회, 엔비디아 71% vs 메모리 87%",
        dek="상원 청문회를 앞둔 밤, 뉴욕은 이미 다른 숫자를 봤습니다. 엔비디아 4분기 마진 71~72%, 마이크론 87%, 세일즈포스 -10.9%. AI 이익이 어디로 옮겨가는지 공시와 가이던스로 계산했습니다.",
        category="ai-semicon",
        date="2026-12-03T20:10:00+09:00",
        updated="2026-12-03T20:10:00+09:00",
        hero="01_ai-margin-cover.png",
        hero_alt="젠슨 황 청문회 전야, 엔비디아 4분기 마진 71%와 마이크론 87% 비교 카드",
        og="og-ai-margin.jpg",
        body="aimargin2026.html",
        tags=["미국증시", "젠슨황청문회", "엔비디아", "마이크론", "HBM", "MATCH법", "삼성전자", "SK하이닉스", "반도체수출통제", "12월FOMC"],
        summary="엔비디아 4분기 마진 71~72%, 마이크론 87%, 세일즈포스 -10.9%. 12월 11일 국방수권법과 MATCH 법, FOMC 점도표까지 한 번에 정리.",
        faq=[
            ("청문회에서 무슨 말이 나오면 시장에 좋은가요?",
             "재발 방지책을 구체적으로 내놓는지, 신규 제재 법안을 예고하는지, 중국 데이터센터 매출 재개 조건을 언급하는지입니다. 엔비디아 4분기 가이던스에는 중국 데이터센터 매출이 0으로 들어가 있어서 조건이 열리면 위쪽 여지가 됩니다."),
            ("마이크론 마진 87%면 지금 사도 되나요?",
             "그 숫자는 사이클 정점의 성적표입니다. 2027년 물량 75%가 계약되고 선수금이 320억 달러라 하방은 두껍습니다. 다만 87%가 유지된다는 가정이 공급 부족에 기대고 있습니다. 확인할 것은 내년 1월 계약 가격 리셋과 HBM4 수율입니다."),
            ("한국 반도체에는 어느 쪽이 더 큰가요?",
             "두 방향이 겹칩니다. 중국 공장 장비 허가가 막히면 증설이 느려지고, 중국 메모리가 막히면 가격이 오릅니다. 숫자만 보면 가격이 유리하지만 중국 공장 비중이 큰 낸드와 범용 D램은 물량을 잃습니다."),
        ],
        related=[("us-treasury-5pct-semiconductor", "금리와 반도체를 같은 날 숫자로 읽는 법"),
                 ("hdelectric-267260-3q26", "전력기기로 본 AI 인프라 병목")],
    ),
    dict(
        slug="cheongnyangni-jupjup-20261204",
        title="청량리 줍줍 44,669대 1, 계약금 8,414만 원과 30일 뒤 7억 5,724만 원",
        nav_title="청량리 줍줍 44,669대 1, 계약금 뒤의 잔금",
        dek="4만 4,669명이 1가구에 몰렸습니다. 계약금 8,414만 원은 입장료이고, 30일 뒤 잔금 7억 5,724만 원이 청구됩니다. 서울 규제지역 LTV 40%면 필요 현금은 5억 2,153만 원, 등기가 막히면 8억 5,808만 원입니다.",
        category="real-estate",
        date="2026-12-04T11:05:00+09:00",
        updated="2026-12-04T11:05:00+09:00",
        hero="01_thumb-jupjup.png",
        hero_alt="청량리 롯데캐슬 하이루체 줍줍 계약금 8,414만 원과 30일 뒤 잔금 7억 5,724만 원 카드",
        og="og-jupjup.jpg",
        body="jupjup20261204.html",
        tags=["청량리줍줍", "무순위청약", "청량리롯데캐슬하이루체", "잔금30일", "LTV40%", "취득세", "청약통장소득공제", "무주택확인서", "전세대출", "스트레스DSR"],
        summary="44,669대 1 청량리 줍줍의 계약 구조. 계약금 8,414만 원, 30일 뒤 잔금 7억 5,724만 원, 규제지역 LTV 40%와 스트레스 DSR, 취득세 1,670만 원, 12월 31일 청약통장 소득공제 120만 원까지 계산했습니다.",
        faq=[
            ("무순위 청약에 당첨되면 계약금만 있으면 되나요?",
             "아닙니다. 청량리 롯데캐슬 하이루체 59㎡B는 계약금 8,414만 원을 낸 뒤 30일 안에 잔금 7억 5,724만 원을 내야 합니다. 중도금이 없고, 취득세 1,670만 원과 등기 비용이 따로 붙습니다."),
            ("등기가 안 된 단지도 잔금대출이 되나요?",
             "소유권보존등기가 끝나기 전에는 은행이 담보를 잡을 수 없어 실행이 어렵습니다. 세입자 전세대출도 소유권이전등기부가 없으면 막히기 때문에, 잔금을 보증금으로 메우려면 전세대출을 쓰지 않는 현금 세입자가 필요합니다."),
            ("서울에서 잔금대출은 얼마까지 나오나요?",
             "서울은 2025년 10월 16일부터 규제지역입니다. 무주택 LTV 40%, 주택가격 15억 원 이하 6억 원 한도, 변동금리 스트레스 3.0%포인트가 함께 걸립니다. 8억 4,138만 원이면 LTV 상한이 3억 3,655만 원이고, 연소득 7,000만 원이면 DSR에서 3억 1,900만 원으로 더 줄어듭니다."),
            ("청약통장 120만 원은 환급금인가요?",
             "소득공제입니다. 연 납입액 300만 원의 40%인 120만 원을 근로소득에서 빼주는 구조라, 실제로 줄어드는 소득세는 과세표준 구간에 따라 7만 2,000원에서 28만 8,000원입니다."),
        ],
        related=[("ria-2026-12-31", "12월 31일 전에 정리해야 하는 세금 계산"),
                 ("year-end-preview-2026", "12월 18일 마감, 환급액이 갈리는 지점")],
    ),
    dict(
        slug="semco-009150-3q26",
        title="삼성전기 3분기 영업이익 6,910억, 그런데 남은 현금은 2,435억입니다",
        nav_title="삼성전기, 이익은 1조인데 현금은 2,435억",
        dek="3분기 영업이익이 165% 늘어 분기 사상 최대를 찍었습니다. 그런데 2025년 현금흐름표를 보면 영업이익의 94.5%가 감가상각으로 사라지고 잉여현금흐름은 2,435억 원만 남습니다. 2027년 시나리오와 함께 계산했습니다.",
        category="analyst",
        date="2026-12-04T14:45:00+09:00",
        updated="2026-12-04T14:45:00+09:00",
        hero="01_thumb-semco.png",
        hero_alt="삼성전기 3분기 영업이익 6,910억과 잉여현금흐름 2,435억, 52주 고점 대비 -59% 카드",
        og="og-semco.jpg",
        body="semco009150.html",
        tags=["삼성전기", "009150", "MLCC", "FCBGA", "AI서버부품", "영업이익률", "잉여현금흐름", "감가상각", "고객사비중", "종목분석"],
        summary="삼성전기 2026년 3분기 매출 3조 7,633억·영업이익 6,910억, 5개년 재무, 삼성전자 27%와 미주 39.3%, 무라타·이비덴·대덕전자 비교, 2027년 Bull·Base·Bear 시나리오, 그리고 이익의 질(감가상각 8,632억·FCF 2,435억)까지.",
        faq=[
            ("삼성전기 3분기 영업이익이 왜 이렇게 늘었나요?",
             "AI 데이터센터용 MLCC와 FC-BGA 판매가 늘고 단가가 올랐기 때문입니다. 컴포넌트 매출이 36%, 패키지솔루션이 58% 늘었고 MLCC 평균판매가는 전분기보다 두 자릿수 상승했습니다. 영업이익 6,910억 원은 전년 동기보다 165% 많은 분기 사상 최대입니다."),
            ("실적은 최대인데 주가는 왜 고점 대비 -59%인가요?",
             "6월 고점 241만 7,000원이 2027년 이익을 58배 PER로 미리 담은 가격이었기 때문입니다. 12월 4일 98만 원대는 2027년 추정 EPS 4만 8,000~5만 2,000원 기준 19~20배로, 무라타의 선행 PER 22.3배보다 낮습니다."),
            ("삼성전기의 고객사 비중은 얼마나 되나요?",
             "2025년 사업보고서 기준 삼성전자와 그 종속기업이 27.4%(3조 938억 원)입니다. 2016년 56.8%에서 꾸준히 내려왔습니다. 대신 미주 매출이 4조 4,418억 원으로 39.3%까지 올라와, AI 자본지출을 결정하는 소수 하이퍼스케일러에 매출이 걸려 있습니다."),
            ("이익의 질에서 무엇을 봐야 하나요?",
             "2025년 영업이익 9,133억 원에 감가상각비가 8,632억 원이었고 잉여현금흐름은 2,435억 원입니다. 매출채권이 같은 기간 25% 늘어 매출 증가율 9.9%를 앞질렀습니다. 분기 영업이익률 20% 돌파, 매출채권 회전, 잉여현금흐름 플러스 전환 세 가지를 확인하면 됩니다."),
        ],
        related=[("hdelectric-267260-3q26", "수주잔고 뒤에 가린 신규 수주 -40.9%"),
                 ("ai-margin-memory-20261203", "AI 이익이 반도체 안에서 옮겨간 자리")],
    ),
    dict(
        slug="kospi-crash-nfp-20261204",
        title="코스피 5,241.55, 오전의 +2.98%는 점심에 사라졌습니다",
        nav_title="코스피 -5.01%, 오전 +2.98%는 누가 가져갔나",
        dek="장 초반 5,682.55(+2.98%)와 종가 5,241.55(-5.01%)가 같은 날 찍혔습니다. 외국인은 현물 9,330억 원을 팔면서 선물 1조 5,640억 원을 샀고, 비차익 프로그램은 1조 2,920억 원을 내다 팔았습니다. 오늘 밤 22:30 미국 고용보고서를 앞두고 오늘 숫자만 뜯었습니다.",
        category="global-macro",
        date="2026-12-04T17:20:00+09:00",
        updated="2026-12-04T17:20:00+09:00",
        hero="01_thumb-kospi-nfp-macro20261204.png",
        hero_alt="코스피 5,241.55 -5.01%, 오전 +2.98%에서 뒤집힌 하루와 비차익 프로그램 1조 2,920억 매도 카드",
        og="og-kospi-nfp.jpg",
        body="kospi_nfp_20261204.html",
        tags=["코스피", "코스피급락", "오픈AI", "미국고용보고서", "NFP", "외국인수급", "비차익프로그램", "사이드카", "VKOSPI", "12월FOMC"],
        summary="코스피 5,241.55(-5.01%) 급락 해부. 장중 고점 5,682.55에서 441포인트 반납, 외국인 현물 -9,330억과 선물 +1조 5,640억의 엇갈린 수급, 비차익 프로그램 -1조 2,920억, VKOSPI 48.71과 음(-)감마 -918억, 오픈AI 매출 500억 대 컴퓨팅 약정 7,500억, 12월 9일 FOMC 점도표와 11월 NFP 3개 시나리오까지.",
        faq=[
            ("2026년 12월 4일 코스피가 왜 5% 급락했나요?",
             "방아쇠는 월스트리트저널의 오픈AI 매출 보도였습니다. 11월 말 기준 연환산 매출이 500억 달러로 두 달 전과 비슷하고 내부 4분기 목표보다 20% 낮다는 내용입니다. 여기에 최근 6거래일 상승으로 쌓인 차익실현 물량과 12월 9일 FOMC 경계감이 겹쳤습니다. 코스피는 5,241.55로 276.72포인트(5.01%) 내렸고 코스닥은 711.39로 5.92% 하락했습니다."),
            ("외국인은 순매도인가요, 순매수인가요?",
             "현물은 순매도, 선물은 순매수였습니다. 유가증권시장에서 외국인은 9,330억 원을 순매도했고 코스피200 선물시장에서는 1조 5,640억 원 매수 우위였습니다. 현물 노출을 줄이고 선물과 풋옵션으로 헤지를 건 구조입니다. 60거래일 누적으로는 현물 50조 9,000억 원 매도, 선물 3만 4,685계약 매수, 풋옵션 2만 9,581계약 매수입니다."),
            ("비차익 프로그램 매도 1조 2,920억은 무슨 뜻인가요?",
             "종목을 고르지 않고 지수 바스켓을 통째로 파는 거래입니다. 차익거래는 1,134억 원 순매수였지만 비차익이 1조 2,920억 원 순매도로 합계 1조 1,786억 원 매도가 됐습니다. 특정 종목 악재가 지수 전체 하락으로 번지는 통로이고, 이날 코스피와 코스닥 양 시장에 매도 사이드카가 발동한 배경입니다."),
            ("오늘 밤 미국 고용보고서가 좋으면 주식이 오르나요?",
             "12월 금리 인상은 이미 반영돼 있습니다. 11월 23일 페드워치 기준 25bp 인상 확률이 93.5%였습니다. 그래서 고용보고서 헤드라인보다 임금 상승률과 12월 9일 점도표가 중요합니다. 9월 점도표의 2027년 말 중앙값은 4.25%이고 18명 중 8명이 4.50%를 찍었습니다. 두 명만 바뀌면 중앙값이 올라갑니다."),
        ],
        related=[("ai-margin-memory-20261203", "AI 이익이 반도체 안에서 옮겨간 자리"),
                 ("semco-009150-3q26", "삼성전기, 이익은 1조인데 현금은 2,435억")],
    ),
    dict(
        slug="wolse-tax-credit-20261205",
        title="월세 1,200만 원 내도 환급은 187만 원, 12월 31일이 기준입니다",
        nav_title="월세 187만 원 환급, 12월 31일이 기준",
        dek="2026년 귀속 월세 세액공제는 연 1,000만 원 한도에 15~17%입니다. 12월 31일 현재 집이 있으면 그해 월세 전부가 빠집니다. 소득 구간별 실제 환급액과 12월 2일 국회가 바꾼 내년 한도 1,400만 원까지 숫자로 계산했습니다.",
        category="money-life",
        date="2026-12-05T10:30:00+09:00",
        updated="2026-12-05T10:30:00+09:00",
        hero="01_thumb-wolse-20261205.png",
        hero_alt="월세 1,200만 원의 실제 환급 187만 원, 12월 31일 집 사면 0원 카드",
        og="og-wolse-20261205.jpg",
        body="wolse20261205.html",
        tags=["월세세액공제", "연말정산", "월세공제", "무주택세대주", "전입신고", "지방소득세", "연말정산환급", "조특법95조의2", "주말부부", "절세"],
        summary="2026년 귀속 월세 세액공제 실전 계산. 총급여 8,000만 원 이하 무주택 세대주, 15~17%, 연 1,000만 원 한도, 12월 31일 유주택이면 0원, 배우자·다자녀 신설 기준, 2027년 1,400만 원 한도까지.",
        faq=[
            ("총급여가 8,000만 원을 넘으면 아예 못 받나요?",
             "네, 근로소득자 본인의 총급여가 8,000만 원을 넘으면 대상이 아닙니다. 총급여가 8,000만 원 이하라도 근로소득 외 사업·이자·배당 소득을 합한 종합소득금액이 7,000만 원을 넘으면 빠집니다. 맞벌이라도 부부 합산이 아니라 공제받는 사람 본인의 총급여만 봅니다."),
            ("연중에 이사를 했으면 두 집 월세를 합쳐서 신청할 수 있나요?",
             "지급한 월세를 합쳐서 신청할 수 있습니다. 대신 각 임대차계약서 주소로 전입한 이력이 주민등록표등본에 남아 있어야 하고, 두 계약서 주소와 등본 주소가 각각 맞아야 합니다. 한도는 합쳐서 연 1,000만 원이라 두 집 월세가 1,000만 원을 넘으면 초과분은 빠집니다."),
            ("반전세라 전세대출 이자도 내고 월세도 냅니다. 둘 다 받을 수 있나요?",
             "국세청 홈택스 상담 사례에는 주택임차차입금 원리금 상환액 공제와 월세 세액공제 요건을 모두 갖추면 각각 적용받을 수 있다고 답한 예가 있습니다. 다만 회사 연말정산 담당자나 국세상담센터(126)에서 본인 계약으로 한 번 더 확인하시길 권합니다. 실무 처리 방식이 회사마다 다를 수 있습니다."),
            ("집주인 동의나 확정일자가 필요한가요?",
             "둘 다 필요하지 않습니다. 계좌이체 내역이나 무통장입금증처럼 월세를 지급했다는 증빙만 있으면 임대인 협조 없이 신청할 수 있습니다. 확정일자는 보증금 보호를 위한 장치이고 월세 세액공제 요건은 아닙니다."),
        ],
        no_cta=True,
        related=[("year-end-preview-2026", "12월 18일 마감, 환급액을 바꾸는 순서"),
                 ("cheongnyangni-jupjup-20261204", "12월 31일이 걸린 청약통장 소득공제")],
    ),
    dict(
        slug="pension-irp-isa-20261206",
        title="연금저축 900만 원 환급 148만 원, ISA 3,000만 원을 옮기면 198만 원입니다",
        nav_title="연금저축 900만 원, ISA까지 채우면 198만 원",
        dek="2026년 귀속 연금저축 600만 원과 IRP 300만 원을 채우면 148만 5,000원, 만기 ISA 3,000만 원을 60일 안에 옮기면 49만 5,000원이 더 붙어 198만 원입니다. 다만 IRP는 12월 31일 오후 4시 언저리에 마감하고, 결정세액이 0원인 해에는 이 숫자가 종이 위에만 남습니다.",
        category="money-life",
        date="2026-12-06T10:00:00+09:00",
        updated="2026-12-06T10:00:00+09:00",
        hero="01_thumb-pension-20261206.png",
        hero_alt="연금저축 900만 원과 ISA 전환 300만 원으로 198만 원 환급, 12월 31일 지나면 0원 카드",
        og="og-pension-20261206.jpg",
        body="pension20261206.html",
        tags=["연금저축", "IRP", "ISA만기", "연금계좌세액공제", "148만원", "연말정산", "절세", "중도해지", "IRP납입마감", "13월의월급"],
        summary="2026년 귀속 연금계좌 세액공제 실전 계산. 연금저축 600만 원과 IRP 300만 원 합산 900만 원, 16.5%면 148만 5,000원, ISA 만기 후 60일 내 전환으로 추가 300만 원 한도, 1,200만 원이면 198만 원, 계좌별 마감 시각과 결정세액 0원 함정, 중도해지 16.5%까지.",
        faq=[
            ("연금저축과 IRP에 각각 900만 원씩 넣으면 1,800만 원까지 공제되나요?",
             "아닙니다. 세액공제 한도는 두 계좌를 합쳐 연 900만 원입니다. 연금저축 단독으로는 600만 원까지만 인정되고, IRP는 단독으로 900만 원까지 채울 수 있습니다. 연금저축 600만 원과 IRP 300만 원이 가장 흔한 조합이고, 실제 납입한도는 두 계좌를 합쳐 연 1,800만 원(ISA 전환금액은 별도)이라 한도를 넘긴 금액도 계좌에는 들어갑니다."),
            ("12월 31일에 이체만 해 두면 세액공제를 받을 수 있나요?",
             "기준은 이체한 시점이 아니라 연금계좌에 납입으로 기록된 시점입니다. 은행 앱에 12월 31일로 찍혀도 연금계좌 입금일이 1월로 넘어가면 다음 해 몫이 됩니다. IRP는 오후 3시에서 4시 30분 사이에 마감하는 금융사가 많고 연금저축은 밤 11시 언저리까지 받습니다. IRP는 입금 뒤 추가납입 신청을 해야 반영되는 회사도 있어서, 넣은 뒤 납입내역에서 날짜를 직접 확인하셔야 합니다."),
            ("ISA 만기 자금은 얼마까지 옮겨야 공제 한도가 늘어나나요?",
             "추가 한도는 전환금액의 10%와 300만 원 중 적은 금액입니다. 300만 원을 모두 채우려면 3,000만 원 이상을 옮겨야 하고, 그 위로는 1억 원을 옮겨도 300만 원에서 멈춥니다. 이 한도는 기본 900만 원과 별개로 적용되어 공제 대상이 최대 1,200만 원이 됩니다. 만기 후 60일 안에 넣어야 하고, 올해 공제를 받으려면 12월 31일이 실제 마감입니다."),
            ("중도에 해지하면 세금을 얼마나 토해내나요?",
             "세액공제를 받은 납입액에 기타소득세 16.5%(지방소득세 포함)가 붙고 분리과세로 종결됩니다. 13.2% 구간에서 900만 원을 넣어 118만 8,000원을 돌려받은 경우, 해지하면 148만 5,000원을 내게 되어 29만 7,000원을 더 부담합니다. 천재지변, 사망, 해외이주, 질병, 파산 같은 사유는 연금소득으로 보아 5%나 4%, 3%가 적용됩니다."),
        ],
        no_cta=True,
        related=[("wolse-tax-credit-20261205", "12월 31일이 기준인 월세 세액공제 187만 원"),
                 ("year-end-preview-2026", "12월 18일 마감, 환급액을 바꾸는 순서")],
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


def word_count(body_html):
    return len(re.findall(r"[0-9A-Za-z가-힣]+", strip_tags(body_html)))


def fmt_date(iso, with_time=False):
    dt = datetime.fromisoformat(iso)
    if with_time:
        return dt.strftime("%Y년 %m월 %d일 %H:%M")
    return dt.strftime("%Y년 %m월 %d일")


def fmt_date_short(iso):
    dt = datetime.fromisoformat(iso)
    return dt.strftime("%Y.%m.%d")


def rfc822(iso):
    return format_datetime(datetime.fromisoformat(iso))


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


def build_toc(items, cls="side__toc", ordered=False):
    if not items:
        return ""
    lis = "\n".join(f'<li><a href="#{hid}">{html.escape(t)}</a></li>' for hid, t in items)
    tag = "ol" if ordered else "ul"
    return f'<{tag} class="{cls}">\n{lis}\n</{tag}>'


def insert_cta(body_html):
    """첫 섹션 뒤에 트레이딩뷰 제휴 CTA 삽입 (표시광고법 고지 동봉)"""
    cta = f'''<aside class="cta-tv" aria-label="트레이딩뷰 제휴 안내">
  <span class="cta-tv__label">Chart Tool · 제휴</span>
  <p class="cta-tv__title">글에서 쓴 지표, 차트로 직접 띄워보기</p>
  <p class="cta-tv__text">10년물 금리와 반도체 지수, 유가와 변동성까지 한 화면에 놓고 보면 기사보다 판단이 빨라진다. 무료 플랜으로 시작할 수 있고, 매물대와 지표는 직접 그려야 내 것이 된다.</p>
  <a class="cta-tv__btn" href="{TV_AFF}" target="_blank" rel="sponsored nofollow noopener">트레이딩뷰에서 차트 열기 →</a>
  <p class="cta-tv__disc">이 글에는 트레이딩뷰(TradingView) 제휴 링크가 포함되어 있습니다. 링크를 통해 유료 서비스를 이용하면 일정 수수료를 받을 수 있으며, 이용 가격은 달라지지 않습니다.</p>
</aside>'''
    parts = re.split(r'(?=<h2 id="sec-)', body_html)
    if len(parts) >= 3:
        return "".join(parts[:2]) + cta + "".join(parts[2:])
    return body_html + cta


def insert_mid_ad(body_html):
    """본문 중단(절반 지점 h2 앞)에 광고 슬롯 삽입"""
    parts = re.split(r'(?=<h2 id="sec-)', body_html)
    if len(parts) < 3:
        return body_html
    cut = max(1, len(parts) // 2)
    return "".join(parts[:cut]) + AD_MID + "".join(parts[cut:])


def build_faq_box(p):
    if not p.get("faq"):
        return ""
    items = "".join(
        f'''<details class="faq__item">
    <summary>{html.escape(q)}</summary>
    <div class="faq__a"><p>{html.escape(a)}</p></div>
  </details>''' for q, a in p["faq"])
    return f'''<section class="faq" aria-labelledby="faq">
  <h2 class="faq__title" id="faq">자주 묻는 질문</h2>
  <p class="faq__lead">이 글을 읽고 가장 많이 나온 질문만 모았습니다. 접으면 답이 열립니다.</p>
  {items}
</section>'''


def build_related(p):
    others = p.get("related") or [(q["slug"], q["summary"]) for q in POSTS if q["slug"] != p["slug"]]
    cards = ""
    for slug, why in others[:2]:
        q = POST_MAP[slug]
        rt = reading_time(read(os.path.join("content", q["body"])))
        cards += f'''<a class="rel__card" href="/posts/{q['slug']}/">
    <span class="rel__cat">{CAT_MAP[q['category']][0]}</span>
    <span class="rel__title">{html.escape(q['nav_title'])}</span>
    <span class="rel__why">{html.escape(why)}</span>
    <span class="rel__meta">{fmt_date_short(q['date'])} · {rt}분 읽기</span>
  </a>'''
    cat_key = p["category"]
    cat_name, cat_desc, _ = CAT_MAP[cat_key]
    cards += f'''<a class="rel__card rel__card--hub" href="/category/{cat_key}/">
    <span class="rel__cat">SECTION</span>
    <span class="rel__title">{cat_name} 전체 글</span>
    <span class="rel__why">{html.escape(cat_desc)}</span>
    <span class="rel__meta">카테고리로 모아 보기 →</span>
  </a>'''
    return f'''<section class="rel" aria-labelledby="rel-title">
  <h2 class="rel__title" id="rel-title">함께 읽으면 좋은 글</h2>
  <div class="rel__grid">{cards}</div>
</section>'''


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


FOOTER = f"""<footer class="site-footer">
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
          <li><a href="{NAVER_BLOG}" target="_blank" rel="noopener">네이버 블로그</a></li>
          <li><a href="{GITHUB_URL}" target="_blank" rel="noopener">GitHub</a></li>
          <li><a href="{TV_AFF}" target="_blank" rel="sponsored nofollow noopener">트레이딩뷰 (제휴)</a></li>
          <li><a href="/feed.xml">RSS (Atom)</a></li>
          <li><a href="/rss.xml">RSS 2.0</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© 2026 Owen Research. All rights reserved.</p>
      <p>owen-yc.github.io · Korea</p>
    </div>
    <p class="footer-disclaimer">본 사이트의 모든 글은 개인의 학습·리서치 기록이며 투자 권유가 아닙니다. 언급된 종목·수치는 작성 시점 기준이고 이후 달라질 수 있습니다. 투자 판단과 그 결과는 투자자 본인에게 있습니다.</p>
    <p class="footer-disclaimer">제휴 고지: 이 사이트는 트레이딩뷰(TradingView) 파트너 프로그램에 참여하고 있으며, 제휴 링크를 통한 유료 가입 시 일정 수수료를 지급받습니다. 링크를 통한 이용 가격은 달라지지 않습니다.</p>
  </div>
</footer>
<script src="/assets/js/main.js?v={ASSET_V}" defer></script>"""


def page(title, description, path, body, active="", og="og-default.jpg", og_type="website",
         extra_head="", jsonld=None, keywords="", article_meta=""):
    canonical = BASE + path
    og_url = f"{BASE}/assets/images/{og}"
    ld = ""
    if jsonld:
        data = jsonld if isinstance(jsonld, list) else [jsonld]
        ld = "\n".join('<script type="application/ld+json">' +
                       json.dumps(node, ensure_ascii=False, separators=(",", ":")) + "</script>"
                       for node in data)
    kw = f'\n<meta name="keywords" content="{html.escape(keywords)}">' if keywords else ""
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">{kw}
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="ko-KR" href="{canonical}">
<link rel="alternate" hreflang="x-default" href="{canonical}">
<meta name="author" content="Owen">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta name="googlebot" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="theme-color" content="#0f172a">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{SITE}">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_url}">
<meta property="og:image:secure_url" content="{og_url}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{html.escape(title)}">{article_meta}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(description)}">
<meta name="twitter:image" content="{og_url}">
<meta name="twitter:image:alt" content="{html.escape(title)}">
<link rel="icon" href="/assets/icon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="Owen Research (Atom)" href="/feed.xml">
<link rel="alternate" type="application/rss+xml" title="Owen Research (RSS 2.0)" href="/rss.xml">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="/assets/css/style.css?v={ASSET_V}">
<meta name="google-site-verification" content="2Pl3ad7CPvpgrVinwBqh-pzr6mOvsdpL43MWLqXJ1Eo" />
<meta name="naver-site-verification" content="57b816941fe70c7ab2275f8553a9a2671ac0565d" />
{extra_head}
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5651900488317668" crossorigin="anonymous"></script>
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

<section class="section section--surface">
  <div class="wrap">
    <div class="sub-strip">
      <div>
        <span class="section__kicker">Never miss a note</span>
        <p class="sub-strip__title">새 글은 RSS와 네이버 블로그로 동시에 올라간다</p>
        <p class="sub-strip__text">검색으로 다시 찾아오는 대신 구독해 두면 아침에 한 번에 받는다. 차트는 트레이딩뷰에서 직접 띄워 보면 판단이 빨라진다.</p>
      </div>
      <div class="sub-strip__actions">
        <a class="btn btn--primary" href="/feed.xml">RSS 구독</a>
        <a class="btn btn--ghost" href="/rss.xml">RSS 2.0</a>
        <a class="btn btn--ghost" href="{TV_AFF}" target="_blank" rel="sponsored nofollow noopener">트레이딩뷰</a>
      </div>
    </div>
    <p class="sub-strip__disc">트레이딩뷰 링크는 제휴 링크이며, 유료 가입 시 일정 수수료를 받습니다. 이용 가격은 달라지지 않습니다.</p>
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
         "alternateName": ["오웬 리서치", "Owen Research Blog"],
         "description": "글로벌 매크로 · AI 반도체 공급망 · 자산관리 리서치 아카이브",
         "inLanguage": "ko-KR",
         "publisher": {"@type": "Person", "name": AUTHOR, "url": BASE + "/about/",
                       "sameAs": [GITHUB_URL, NAVER_BLOG]}},
        {"@context": "https://schema.org", "@type": "Blog", "name": SITE, "url": BASE,
         "description": "매일 아침 미국증시와 공급망, 절세와 청약을 숫자로 정리하는 리서치 아카이브.",
         "inLanguage": "ko-KR",
         "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": f"{BASE}/posts/{p['slug']}/",
                       "datePublished": p["date"]} for p in POSTS]},
        {"@context": "https://schema.org", "@type": "ItemList",
         "itemListElement": [{"@type": "ListItem", "position": i, "url": f"{BASE}/posts/{p['slug']}/",
                              "name": p["title"]} for i, p in enumerate(POSTS, 1)]},
    ]
    return page(
        "Owen Research | 글로벌 매크로 · AI 반도체 · 자산관리 리서치",
        "금리와 유가, AI 반도체 공급망, 연말정산과 청약까지. 30대 직장인이 매일 숫자로 정리하는 리서치 아카이브. 매일 아침 한 편.",
        "/", body, active="home", jsonld=jsonld,
        keywords="미국증시, 매크로, 금리, 반도체, HBM, 공급망, 연말정산, 절세, 청약, 자산관리, 리서치",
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


def build_post(p):
    raw = read(os.path.join("content", p["body"]))
    body_html, toc = add_heading_ids(raw)
    if p.get("faq"):
        toc = toc + [("faq", "자주 묻는 질문")]
    if not p.get("no_cta") and "aff_id=1176684" not in body_html:
        body_html = insert_cta(body_html)
    body_html = insert_mid_ad(body_html)
    rt = reading_time(raw)
    wc = word_count(raw)
    cat_key = p["category"]
    cat_name = CAT_MAP[cat_key][0]
    tags = "".join(f'<span class="tag">#{html.escape(t)}</span>' for t in p["tags"])
    others = [q for q in POSTS if q["slug"] != p["slug"]][:2]
    prev_next = "".join(
        f'<a class="pn__item" href="/posts/{q["slug"]}/"><span class="pn__label">{"다음 글" if i == 0 else "이전 글"}</span><span class="pn__title">{html.escape(q["nav_title"])}</span></a>'
        for i, q in enumerate(others))

    url = f"{BASE}/posts/{p['slug']}/"
    updated = p.get("updated", p["date"])
    jsonld = [
        {"@context": "https://schema.org", "@type": ["Article", "BlogPosting"],
         "headline": p["title"][:110], "description": p["dek"],
         "datePublished": p["date"], "dateModified": updated,
         "inLanguage": "ko-KR",
         "image": {"@type": "ImageObject", "url": f"{BASE}/assets/images/{p['og']}",
                   "width": 1200, "height": 630},
         "author": {"@type": "Person", "name": AUTHOR, "url": f"{BASE}/about/",
                    "sameAs": [GITHUB_URL, NAVER_BLOG]},
         "publisher": {"@type": "Organization", "name": SITE, "url": BASE,
                       "logo": {"@type": "ImageObject", "url": f"{BASE}/assets/icon.svg",
                                "width": 512, "height": 512}},
         "mainEntityOfPage": {"@type": "WebPage", "@id": url},
         "keywords": ", ".join(p["tags"] + [cat_name, "Owen Research"]),
         "articleSection": cat_name,
         "wordCount": wc,
         "timeRequired": f"PT{rt}M",
         "isAccessibleForFree": True,
         "copyrightHolder": {"@type": "Person", "name": AUTHOR},
         "speakable": {"@type": "SpeakableSpecification",
                       "cssSelector": [".article-dek", ".article-body > p"]}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": cat_name, "item": f"{BASE}/category/{cat_key}/"},
            {"@type": "ListItem", "position": 3, "name": p["nav_title"], "item": url},
        ]},
    ]
    if p.get("faq"):
        jsonld.append({"@context": "https://schema.org", "@type": "FAQPage", "@id": url + "#faq",
                       "mainEntity": [{"@type": "Question", "name": q,
                                       "acceptedAnswer": {"@type": "Answer", "text": a}}
                                      for q, a in p["faq"]]})

    AFF_NOTE = ("이 글에는 제휴 링크가 포함되어 있으며, 링크를 통한 구매나 신청 시 일정 수수료를 지급받습니다. 이용 조건과 비용은 달라지지 않습니다."
                if p.get("no_cta") else
                "이 글에는 트레이딩뷰(TradingView) 제휴 링크가 포함되어 있으며, 링크를 통한 유료 가입 시 일정 수수료를 지급받습니다. 이용 가격은 달라지지 않습니다.")

    toc_top = f"""<nav class="toc-top" aria-label="이 글의 목차">
        <div class="toc-top__head">
          <span class="toc-top__label">이 글의 목차</span>
          <span class="toc-top__meta">{len(toc)}개 섹션 · 약 {rt}분</span>
        </div>
        {build_toc(toc, cls="toc-top__list", ordered=True)}
      </nav>"""

    toc_box = f"""<div class="side__box side__box--toc">
        <div class="side__title">In this note</div>
        {build_toc(toc)}
      </div>""" if toc else ""

    article_meta = f"""
<meta property="article:published_time" content="{p['date']}">
<meta property="article:modified_time" content="{updated}">
<meta property="article:section" content="{html.escape(cat_name)}">
<meta property="article:author" content="Owen">
""" + "".join(f'<meta property="article:tag" content="{html.escape(t)}">\n' for t in p["tags"])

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
      <div class="read-badge">
        <span class="read-badge__item">약 {rt}분 분량</span>
        <span class="read-badge__item">{wc:,}단어</span>
        <span class="read-badge__item">{fmt_date_short(p['date'])} 발행</span>
        <span class="read-badge__item">FAQ {len(p.get('faq', []))}문항</span>
      </div>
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
        {toc_top}
        {body_html}
        {AD_BOTTOM}
        {build_faq_box(p)}
        {build_related(p)}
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
          <p class="article-foot__note"><strong>제휴 고지</strong> · {AFF_NOTE}</p>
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
</div>"""

    return page(f"{p['nav_title']} | {SITE}", p["dek"], path=f"/posts/{p['slug']}/",
                body=body, active=cat_key, og=p["og"], og_type="article",
                jsonld=jsonld, keywords=", ".join(p["tags"] + [cat_name]),
                article_meta=article_meta)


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
    jsonld = [
        {"@context": "https://schema.org", "@type": "CollectionPage", "name": f"{name} | {SITE}",
         "url": f"{BASE}/category/{key}/", "description": long, "inLanguage": "ko-KR"},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": name, "item": f"{BASE}/category/{key}/"}]},
        {"@context": "https://schema.org", "@type": "ItemList",
         "itemListElement": [{"@type": "ListItem", "position": i, "url": f"{BASE}/posts/{p['slug']}/",
                              "name": p["title"]} for i, p in enumerate(items, 1)]},
    ]
    return page(f"{name} | {SITE}", long, path=f"/category/{key}/", body=body, active=key,
                jsonld=jsonld, keywords=f"{name}, {desc}, Owen Research")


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
        <li><a href="{NAVER_BLOG}" target="_blank" rel="noopener">네이버 블로그</a>는 같은 글을 연재하는 원본 채널이다.</li>
        <li><a href="{GITHUB_URL}" target="_blank" rel="noopener">GitHub</a>에는 이 사이트 소스와 사이드 프로젝트가 있다.</li>
      </ul>

      <h2>연락</h2>
      <p>오탈자나 데이터 오류, 다뤄줬으면 하는 종목이 있으면 네이버 블로그 댓글로 남겨 달라. 확인하는 대로 글에 반영하고 정정 이력을 남긴다. 숫자가 틀린 걸 찾아주면 그게 제일 반갑다.</p>

      <p style="margin-top:2em"><a class="btn btn--primary" href="/posts/notice-2026/">블로그 안내 · 시리즈 지도 보기</a></p>

      <h2>제휴 고지</h2>
      <p>이 사이트는 트레이딩뷰(TradingView) 파트너 프로그램에 참여하고 있다. 제휴 링크를 통해 유료 서비스를 이용하면 일정 수수료를 받지만, 이용 가격은 달라지지 않는다. 어떤 글에도 특정 종목의 매수·매도 권유는 쓰지 않는다.</p>
    </div>
  </div>
</section>
<style>@media(max-width:700px){{.about-grid{{grid-template-columns:1fr !important}}.about-grid img{{max-width:180px}}}}</style>"""
    jsonld = [
        {"@context": "https://schema.org", "@type": "AboutPage", "name": f"About | {SITE}",
         "url": BASE + "/about/", "inLanguage": "ko-KR",
         "mainEntity": {"@type": "Person", "name": AUTHOR, "url": BASE + "/about/",
                        "jobTitle": "Supply Chain Specialist",
                        "description": "글로벌 매크로와 AI 반도체 공급망, 직장인 자산관리를 숫자로 기록한다.",
                        "sameAs": [GITHUB_URL, NAVER_BLOG]}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "About", "item": BASE + "/about/"}]},
    ]
    return page(f"About | {SITE}", "Owen Research를 쓰는 사람과 글쓰기 원칙. 글로벌 매크로와 AI 반도체 공급망, 직장인 자산관리를 숫자로 기록한다.",
                "/about/", body, active="about", jsonld=jsonld,
                keywords="Owen Research 소개, 리서치 블로그, 매크로, 공급망")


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
    today = datetime.now(KST).strftime("%Y-%m-%d")
    rows = [("/", POSTS[0]["updated"][:10], "daily", "1.0", None)]
    for key, *_ in CATEGORIES:
        rows.append((f"/category/{key}/", today, "weekly", "0.7", None))
    rows.append(("/about/", today, "monthly", "0.5", None))
    rows.append(("/toolkit/", today, "weekly", "0.8", None))
    rows.append(("/en/toolkit/", today, "weekly", "0.9", None))
    for p in POSTS:
        rows.append((f"/posts/{p['slug']}/", p.get("updated", p["date"])[:10], "weekly", "0.9",
                     f"{BASE}/assets/images/{p['og']}"))
    items = ""
    for u, m, cf, pr, img in rows:
        image = f"\n    <image:image><image:loc>{img}</image:loc></image:image>" if img else ""
        items += (f"  <url>\n    <loc>{BASE}{u}</loc>\n    <lastmod>{m}</lastmod>\n"
                  f"    <changefreq>{cf}</changefreq>\n    <priority>{pr}</priority>{image}\n  </url>\n")
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">
{items}</urlset>
"""


def build_robots():
    bots = [
        ("Googlebot", "검색"), ("Googlebot-Image", "이미지 검색"), ("Bingbot", "빙·야후"),
        ("Yeti", "네이버"), ("Daumoa", "다음"), ("YandexBot", "얀덱스"),
        ("GPTBot", "OpenAI 학습·검색"), ("OAI-SearchBot", "ChatGPT 검색"),
        ("ChatGPT-User", "ChatGPT 방문"), ("ClaudeBot", "Anthropic"),
        ("Claude-SearchBot", "Claude 검색"), ("PerplexityBot", "퍼플렉시티"),
        ("Perplexity-User", "퍼플렉시티 방문"), ("Google-Extended", "Gemini"),
        ("Applebot", "Apple 검색"), ("Applebot-Extended", "Apple Intelligence"),
        ("CCBot", "Common Crawl"), ("cohere-ai", "Cohere"),
    ]
    lines = ["# Owen Research · owen-yc.github.io", "# 검색엔진과 AI 검색 모두 허용 (SEO + GEO)", "",
             "User-agent: *", "Allow: /", "Disallow: /_src/", ""]
    for agent, why in bots:
        lines += [f"# {why}", f"User-agent: {agent}", "Allow: /", ""]
    lines += [f"Sitemap: {BASE}/sitemap.xml", f"Host: owen-yc.github.io", ""]
    return "\n".join(lines)


def build_rss():
    """RSS 2.0 · 네이버 서치어드바이저·RSS 리더·자동 배포 연동용 전체 피드"""
    items = []
    for p in POSTS:
        raw = read(os.path.join("content", p["body"]))
        body_html, _ = add_heading_ids(raw)
        body_html = body_html.replace('src="/assets/', f'src="{BASE}/assets/')
        body_html = body_html.replace('href="/', f'href="{BASE}/')
        url = f"{BASE}/posts/{p['slug']}/"
        cats = "".join(f"\n      <category>{html.escape(c)}</category>"
                       for c in [CAT_MAP[p["category"]][0]] + p["tags"])
        items.append(f"""    <item>
      <title>{html.escape(p['title'])}</title>
      <link>{url}</link>
      <guid isPermaLink="true">{url}</guid>
      <pubDate>{rfc822(p['date'])}</pubDate>
      <dc:creator>Owen</dc:creator>{cats}
      <description>{html.escape(p['dek'])}</description>
      <content:encoded><![CDATA[{body_html}]]></content:encoded>
    </item>""")
    joined = "\n".join(items)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"
     xmlns:atom="http://www.w3.org/2005/Atom"
     xmlns:content="http://purl.org/rss/1.0/modules/content/"
     xmlns:dc="http://purl.org/dc/elements/1.1/">
  <channel>
    <title>{SITE}</title>
    <link>{BASE}/</link>
    <description>글로벌 매크로 · AI 반도체 공급망 · 자산관리 리서치. 매일 아침 숫자로 정리한다.</description>
    <language>ko</language>
    <copyright>© 2026 Owen Research</copyright>
    <managingEditor>owen@owen-yc.github.io (Owen)</managingEditor>
    <webMaster>owen@owen-yc.github.io (Owen)</webMaster>
    <lastBuildDate>{rfc822(POSTS[0]['updated'])}</lastBuildDate>
    <generator>Owen Research build.py</generator>
    <ttl>120</ttl>
    <atom:link href="{BASE}/rss.xml" rel="self" type="application/rss+xml"/>
{joined}
  </channel>
</rss>
"""


def build_feed():
    entries = []
    for p in POSTS:
        entries.append(f"""  <entry>
    <title>{html.escape(p['title'])}</title>
    <link href="{BASE}/posts/{p['slug']}/"/>
    <id>{BASE}/posts/{p['slug']}/</id>
    <updated>{p.get('updated', p['date'])}</updated>
    <published>{p['date']}</published>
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
  <updated>{POSTS[0].get('updated', POSTS[0]['date'])}</updated>
  <author><name>Owen</name><uri>{BASE}/about/</uri></author>
{joined}
</feed>
"""


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)

    # static
    shutil.copytree(os.path.join(ROOT, "static", "assets"), os.path.join(OUT, "assets"))
    # 툴킷 랜딩 페이지 (2026-12-05) — static/toolkit 를 /toolkit/ 으로 복사
    toolkit_src = os.path.join(ROOT, "static", "toolkit")
    if os.path.isdir(toolkit_src):
        shutil.copytree(toolkit_src, os.path.join(OUT, "toolkit"))
    # English landing page (2026-12-05) — static/en 를 /en/ 으로 복사
    en_src = os.path.join(ROOT, "static", "en")
    if os.path.isdir(en_src):
        shutil.copytree(en_src, os.path.join(OUT, "en"))

    def write(rel, content):
        path = os.path.join(OUT, rel)
        os.makedirs(os.path.dirname(path) or OUT, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)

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
    write("rss.xml", build_rss())
    write(f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY)
    write(".nojekyll", "")

    print("built:", len([f for _, _, fs in os.walk(OUT) for f in fs]), "files")


if __name__ == "__main__":
    main()
