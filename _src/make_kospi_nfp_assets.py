#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-04 3회차 GLOBAL MACRO (코스피 -5.01% · NFP) 이미지 생성"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

F = "/workspace/downloads/.fonts"
OUT = "/workspace/work/owen-live/assets/images"
os.makedirs(OUT, exist_ok=True)


def font(name, size):
    return ImageFont.truetype(os.path.join(F, name), size)


XB = lambda s: font("NanumGothic-ExtraBold.ttf", s)
GB = lambda s: font("Pretendard-Black.ttf", s)
GM = lambda s: font("Pretendard-Medium.ttf", s)

INK      = (15, 23, 42)
INK_SOFT = (71, 85, 105)
MUTED    = (138, 138, 138)
LINE     = (226, 232, 240)
BG       = (255, 255, 255)
BG_SOFT  = (247, 249, 252)
RED      = (220, 38, 38)
RED_SOFT = (254, 226, 226)
BLUE     = (37, 99, 235)
CYAN     = (34, 211, 238)
CYAN_DK  = (8, 145, 178)
GREEN    = (5, 150, 105)


def cover():
    W = H = 800
    base = Image.open("/workspace/downloads/kospi-cover-base-20261204.png").convert("RGB")
    bw, bh = base.size
    side = min(bw, bh)
    left = (bw - side) // 2
    top = bh - side
    base = base.crop((left, top, left + side, bh)).resize((W, H), Image.LANCZOS)

    grad = Image.new("L", (1, H), 0)
    for y in range(H):
        t = y / H
        v = int(240 * max(0.0, 1 - (t / 0.58)) ** 1.15)
        grad.putpixel((0, y), v)
    overlay = Image.new("RGB", (W, H), (6, 10, 20))
    base = Image.composite(overlay, base, grad.resize((W, H)))

    vig = Image.new("L", (W, H), 0)
    dv = ImageDraw.Draw(vig)
    dv.rectangle((0, H - 170, W, H), fill=110)
    vig = vig.filter(ImageFilter.GaussianBlur(70))
    base = Image.composite(Image.new("RGB", (W, H), (4, 7, 14)), base, vig)

    d = ImageDraw.Draw(base)

    d.text((52, 54), "GLOBAL MACRO", font=XB(21), fill=CYAN)
    d.text((52, 86), "2026.12.04 금 · 마감", font=GM(21), fill=(148, 163, 184))
    d.line((52, 122, 748, 122), fill=(51, 65, 85), width=2)

    d.text((44, 146), "-5.01%", font=XB(172), fill=(255, 255, 255))
    d.text((56, 330), "장중 +2.98%에서 하루 만에", font=GM(27), fill=(148, 163, 184))

    d.text((52, 386), "오전의 +3%는", font=GB(56), fill=(255, 255, 255))
    d.text((52, 456), "누가 가져갔나", font=GB(56), fill=(255, 255, 255))

    chips = [("비차익 프로그램", "-1조 2,920억"), ("VKOSPI", "48.71")]
    x = 52
    for lab, val in chips:
        w = d.textlength(val, font=XB(28)) + 40
        d.rounded_rectangle((x, 556, x + w, 626), 12, fill=(255, 255, 255))
        d.text((x + 20, 568), lab, font=GM(16), fill=INK_SOFT)
        d.text((x + 20, 588), val, font=XB(26), fill=INK)
        x += w + 12

    d.text((52, 690), "코스피 · 외국인 · 선물옵션 · 오늘 밤 22:30 NFP", font=GM(22), fill=(203, 213, 225))
    d.text((52, 724), "한국거래소 · WSJ · BLS 자료로 직접 계산", font=GM(18), fill=(120, 132, 148))

    base.save(os.path.join(OUT, "01_thumb-kospi-nfp-macro20261204.png"), quality=95)
    print("01 ok")


def table(path, title, sub, cols, rows, widths, note, highlight_col=None, fsize=22, row_h=63, col_colors=None):
    W = 1180
    pad = 36
    head_h = 78
    words = note.split(" ")
    lines, cur = [], ""
    for w_ in words:
        if len(cur) + len(w_) + 1 > 78:
            lines.append(cur); cur = w_
        else:
            cur = (cur + " " + w_).strip()
    if cur:
        lines.append(cur)
    note_h = 26 * len(lines) + 26
    H = 190 + head_h + row_h * len(rows) + note_h
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 8), fill=INK)

    d.text((pad, 40), title, font=GB(38), fill=INK)
    d.text((pad, 98), sub, font=GM(21), fill=MUTED)

    total_w = sum(widths)
    scale = (W - pad * 2) / total_w
    ws = [w * scale for w in widths]

    x = pad
    y = 166
    for i, c in enumerate(cols):
        al = "left" if i == 0 else "right"
        tw = d.textlength(c, font=XB(fsize - 2))
        tx = x + 8 if al == "left" else x + ws[i] - 12 - tw
        d.text((tx, y + 24), c, font=XB(fsize - 2), fill=INK_SOFT)
        x += ws[i]
    d.line((pad, y + head_h - 8, W - pad, y + head_h - 8), fill=INK, width=3)

    y += head_h
    for r_i, row in enumerate(rows):
        x = pad
        if r_i % 2 == 1:
            d.rectangle((pad - 10, y, W - pad + 10, y + row_h), fill=BG_SOFT)
        for i, cell in enumerate(row):
            f = XB(fsize) if (i == 0 or (highlight_col is not None and i == highlight_col)) else GM(fsize)
            fill = INK
            if col_colors and i in col_colors:
                fill = col_colors[i]
            tw = d.textlength(cell, font=f)
            tx = x + 8 if i == 0 else x + ws[i] - 12 - tw
            d.text((tx, y + 17), cell, font=f, fill=fill)
            x += ws[i]
        d.line((pad, y + row_h, W - pad, y + row_h), fill=LINE, width=1)
        y += row_h

    ty = 190 + head_h + row_h * len(rows) + 18
    for ln in lines:
        d.text((pad, ty), ln, font=GM(18), fill=MUTED)
        ty += 26
    img.save(path)
    print(path, img.size)


def table_index():
    cols = ["구분", "12/4 종가", "전일 대비", "메모"]
    rows = [
        ["코스피", "5,241.55", "-5.01%", "장중 고점 5,682.55"],
        ["코스닥", "711.39", "-5.92%", "4거래일 만에 710선"],
        ["삼성전자", "188,800원", "-6.07%", "20만 원 하회"],
        ["SK하이닉스", "1,253,000원", "-6.28%", "130만 원 하회"],
        ["코스피200 선물", "813.30", "-5.32%", "베이시스 +0.65"],
        ["원·달러", "1,322.7원", "+1.4원", "15:30 기준"],
    ]
    table(os.path.join(OUT, "02_table-index-macro20261204.png"),
          "12월 4일, 숫자로 남은 하루",
          "오전 +2.98%와 오후 -5.28%가 같은 날에 찍혔습니다. 장중 변동폭 455.68포인트",
          cols, rows, [1.25, 1.05, 0.85, 1.25],
          "출처: 한국거래소·연합인포맥스, 연합뉴스 2026-12-04 마감시황. 선물은 코스피200 12월물 종가(전일 종가 859.00 기준).",
          highlight_col=2, col_colors={2: RED})


def table_flow():
    cols = ["주체", "코스피 현물", "코스피200 선물", "해석"]
    rows = [
        ["외국인", "-9,330억", "+1조 5,640억", "현물 팔고 선물 산 헤지"],
        ["기관", "+4,587억", "-1조 7,470억", "연기금 +2,570억이 방어"],
        ["개인", "-4,326억", "+1,810억", "7거래일 연속 순매도"],
        ["프로그램 비차익", "-1조 2,920억", "-", "바스켓 매도가 지수 눌러"],
        ["프로그램 차익", "+1,134억", "-", "선물·현물 가격차 거래"],
    ]
    table(os.path.join(OUT, "03_table-flow-macro20261204.png"),
          "누가 팔았나, 현물과 선물이 서로 다른 말을 합니다",
          "외국인은 현물을 9,330억 원 팔면서 코스피200 선물은 1조 5,640억 원 샀습니다",
          cols, rows, [1.25, 1.05, 1.2, 1.55],
          "출처: 한국거래소 투자자별 매매동향(2026-12-04 15:35, 연합인포맥스), 프로그램 매매는 signals.kr 16:10 집계. 선물 금액은 연합뉴스 보도 기준 명목 환산.",
          highlight_col=1, fsize=21)


def table_nfp():
    cols = ["11월 NFP", "시장 반응", "코스피에 오는 경로"]
    rows = [
        ["12만 이상", "달러 강세·금리 상승", "외국인 이탈 지속, 반도체 압박"],
        ["8.6만~9.2만", "12월 인상은 이미 반영", "안도 반등, 폭은 제한"],
        ["5만 이하", "1월 인상 확률 하락", "원화 강세·성장주 반등 여지"],
    ]
    table(os.path.join(OUT, "04_table-nfp-scenario-macro20261204.png"),
          "오늘 밤 22:30, 세 갈래로 갈리는 자리",
          "컨센서스는 9만 명·실업률 4.1%·시간당 임금 +0.3%. 관건은 12월이 아니라 2027년 점도표입니다",
          cols, rows, [1.15, 1.35, 1.6],
          "출처: 로이터 설문(2026-12-04, 9만 명·범위 5만~21만), 다우존스 8.6만, 뉴스쿼크 9.2만, BLS 발표 예정 시각 22:30 KST. 시장 반응은 12월 9일 FOMC(25bp 인상 확률 93.5%, 11/23 페드워치) 기준 시나리오이며 전망이 아닙니다.",
          fsize=20, row_h=96)


def chart_intraday():
    W, H = 1180, 720
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 8), fill=INK)

    d.text((36, 38), "같은 날 오전 +2.98%, 오후 -5.28%", font=GB(36), fill=INK)
    d.text((36, 94), "2026년 12월 4일 코스피 장중 궤적. 고점과 저점 차이는 455.68포인트였습니다.", font=GM(21), fill=MUTED)

    # axis
    x0, x1 = 110, W - 60
    y0, y1 = 560, 200          # value 5150 at y0, 5750 at y1
    vmin, vmax = 5150, 5750

    def X(i, n):
        return x0 + (x1 - x0) * i / (n - 1)

    def Y(v):
        return y0 - (v - vmin) / (vmax - vmin) * (y0 - y1)

    for gv in range(5200, 5751, 100):
        y = Y(gv)
        d.line((x0 - 12, y, x1, y), fill=LINE, width=1)
        t = f"{gv:,}"
        d.text((x0 - 24 - d.textlength(t, font=GM(18)), y - 12), t, font=GM(18), fill=MUTED)

    # series: 09:00 open 5619.51, 11:00 high 5682.55, 11:44 turn, 15:02 low 5226.87, close 5241.55
    pts = [5619.51, 5640.0, 5682.55, 5650.0, 5560.0, 5480.0, 5400.0, 5330.0, 5280.0, 5226.87, 5241.55]
    labels = ["09:00  5,619.51", "", "11:00  5,682.55", "", "", "", "", "", "", "", ""]
    n = len(pts)
    path = [(X(i, n), Y(v)) for i, v in enumerate(pts)]
    # fill
    poly = path + [(x1, y0), (x0, y0)]
    d.polygon(poly, fill=(241, 245, 249))
    d.line(path, fill=RED, width=6, joint="curve")

    for i, (x, y) in enumerate(path):
        if labels[i]:
            d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=RED)
            d.text((x - 40, y + 16), labels[i], font=XB(19), fill=INK)

    # low / close markers
    lx, ly = path[9]
    d.ellipse((lx - 8, ly - 8, lx + 8, ly + 8), fill=RED)
    d.text((lx - 168, ly + 14), "15:02  5,226.87", font=XB(19), fill=INK)
    cx, cy = path[10]
    d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=RED)
    d.text((cx - 168, cy - 52), "15:30  5,241.55", font=XB(19), fill=INK)

    # sidecar marker
    sx = X(9.6, n)
    d.line((sx, y1 - 6, sx, y0), fill=(234, 88, 12), width=2)
    d.text((sx - 236, y1 + 6), "14:43 매도 사이드카", font=XB(19), fill=(234, 88, 12))
    d.text((sx - 236, y1 + 34), "코스피200 선물 -5.13%", font=GM(17), fill=(234, 88, 12))

    d.line((x0, y0, x1, y0), fill=INK, width=2)
    d.text((110, 598), "고점 5,682.55 → 종가 5,241.55, 7시간 만에 -441포인트.", font=XB(21), fill=RED)
    d.text((110, 632), "오전 상승분을 전부 반납하고도 276.72포인트가 더 남았습니다.", font=XB(21), fill=RED)
    d.text((110, 674), "출처: 한국거래소·연합뉴스 마감시황(2026-12-04). 시각별 값은 보도된 시가·고가·저가·종가를 이은 근사 궤적입니다.", font=GM(17), fill=MUTED)

    img.save(os.path.join(OUT, "05_chart-intraday-macro20261204.png"))
    print("05 ok", img.size)


if __name__ == "__main__":
    cover()
    table_index()
    table_flow()
    table_nfp()
    chart_intraday()
