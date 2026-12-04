#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""삼성전기(009150) 2026-12-04 2회차 애널리스트 리포트용 이미지 생성"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

F = "/workspace/downloads/.fonts"
OUT = "/workspace/work/owen-live/assets/images"
os.makedirs(OUT, exist_ok=True)

def font(name, size):
    return ImageFont.truetype(os.path.join(F, name), size)

XB   = lambda s: font("NanumGothic-ExtraBold.ttf", s)
GB   = lambda s: font("Pretendard-Black.ttf", s)
GM   = lambda s: font("Pretendard-Medium.ttf", s)

INK      = (15, 23, 42)      # #0f172a
INK_SOFT = (71, 85, 105)     # #475569
MUTED    = (138, 138, 138)
LINE     = (226, 232, 240)
BG       = (255, 255, 255)
BG_SOFT  = (247, 249, 252)
CYAN     = (34, 211, 238)
CYAN_DK  = (8, 145, 178)
RED      = (220, 38, 38)
GREEN    = (5, 150, 105)


def center(d, box, text, f, fill):
    x0, y0, x1, y1 = box
    w = d.textlength(text, font=f)
    a = f.getbbox(text)
    h = a[3] - a[1]
    d.text(((x0 + x1 - w) / 2, (y0 + y1 - h) / 2 - a[1]), text, font=f, fill=fill)


# ---------------------------------------------------------------- 01 cover
def cover():
    W = H = 800
    base = Image.open("/workspace/downloads/semco-cover-base-20261204.png").convert("RGB")
    bw, bh = base.size
    # square crop, subject sits low -> keep bottom
    side = bw
    top = bh - side
    base = base.crop((0, top, bw, bh)).resize((W, H), Image.LANCZOS)

    # dark gradient at top for type
    grad = Image.new("L", (1, H), 0)
    for y in range(H):
        t = y / H
        v = int(232 * max(0.0, 1 - (t / 0.62)) ** 1.2)
        grad.putpixel((0, y), v)
    overlay = Image.new("RGB", (W, H), (6, 10, 20))
    base = Image.composite(overlay, base, grad.resize((W, H)))

    # subtle vignette bottom
    vig = Image.new("L", (W, H), 0)
    dv = ImageDraw.Draw(vig)
    dv.rectangle((0, H - 150, W, H), fill=90)
    vig = vig.filter(ImageFilter.GaussianBlur(60))
    base = Image.composite(Image.new("RGB", (W, H), (4, 7, 14)), base, vig)

    d = ImageDraw.Draw(base)

    # top rule + kicker
    d.text((52, 56), "EQUITY RESEARCH", font=XB(21), fill=CYAN)
    d.text((52, 88), "009150 · 2026.12.04", font=GM(21), fill=(148, 163, 184))
    d.line((52, 124, 748, 124), fill=(51, 65, 85), width=2)

    # big stat
    d.text((46, 150), "-59%", font=XB(176), fill=(255, 255, 255))
    d.text((56, 336), "52주 고점 대비", font=GM(27), fill=(148, 163, 184))

    # hook
    d.text((52, 392), "역대 최대 실적 찍고", font=GB(56), fill=(255, 255, 255))
    d.text((52, 462), "주가는 반토막", font=GB(56), fill=(255, 255, 255))

    # chips
    chips = [("3Q 영업익", "6,910억"), ("LTA 누적", "4.3조"), ("FCF", "2,435억")]
    x = 52
    for lab, val in chips:
        w = d.textlength(val, font=XB(30)) + 44
        d.rounded_rectangle((x, 560, x + w, 632), 12, fill=(255, 255, 255), outline=None)
        d.text((x + 22, 574), lab, font=GM(17), fill=INK_SOFT)
        d.text((x + 22, 594), val, font=XB(27), fill=INK)
        x += w + 12

    d.text((52, 700), "AI MLCC · FC-BGA · 이익의 질", font=GM(23), fill=(203, 213, 225))
    d.text((52, 734), "DART 사업보고서 · 3Q 실적발표 · 증권사 리포트", font=GM(18), fill=(120, 132, 148))

    base.save(os.path.join(OUT, "01_thumb-semco.png"), quality=95)
    print("01 ok")


# ---------------------------------------------------------------- table helper
def table(path, title, sub, cols, rows, widths, note, col_align=None, highlight_col=None, fsize=23):
    W = 1180
    pad = 36
    row_h = 63
    head_h = 78
    # wrap note (max ~78 chars per line)
    words = note.split(" ")
    lines, cur = [], ""
    for w_ in words:
        if len(cur) + len(w_) + 1 > 78:
            lines.append(cur); cur = w_
        else:
            cur = (cur + " " + w_).strip()
    if cur: lines.append(cur)
    note_h = 26 * len(lines) + 26
    H = 190 + head_h + row_h * len(rows) + note_h
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 8), fill=INK)

    d.text((pad, 42), title, font=GB(38), fill=INK)
    d.text((pad, 100), sub, font=GM(21), fill=MUTED)

    x = pad
    y = 168
    total_w = sum(widths)
    scale = (W - pad * 2) / total_w
    ws = [w * scale for w in widths]

    # header
    x = pad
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
        bold = row[0].startswith("*")
        label = row[0].lstrip("*")
        if r_i % 2 == 1:
            d.rectangle((pad - 10, y, W - pad + 10, y + row_h), fill=BG_SOFT)
        for i, cell in enumerate(row):
            f = XB(fsize) if (i == 0 or (highlight_col is not None and i == highlight_col)) else GM(fsize)
            fill = INK if i == 0 else (INK if not bold else INK_SOFT)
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


def table_5y():
    cols = ["구분", "2022", "2023", "2024", "2025", "2026E"]
    rows = [
        ["매출액", "9조 4,246억", "8조 9,094억", "10조 2,941억", "11조 3,145억", "14조 4,300억"],
        ["영업이익", "1조 1,828억", "6,394억", "7,350억", "9,133억", "2조 2,700억"],
        ["영업이익률", "12.6%", "7.2%", "7.1%", "8.1%", "15.7%"],
        ["당기순이익", "9,935억", "4,505억", "7,032억", "7,310억", "1조 8,210억"],
        ["ROE", "12.9%", "5.6%", "7.8%", "7.5%", "17.2%"],
        ["감가상각비", "-", "-", "7,639억", "8,632억", "-"],
        ["잉여현금흐름", "-", "-", "6,031억", "2,435억", "-"],
    ]
    table(os.path.join(OUT, "04_table-5y-semco.png"),
          "삼성전기 5개년 실적, 이익률이 2배가 된 해",
          "매출은 9조에서 14조로, 영업이익률은 8.1%에서 15.7%로 (연결, K-IFRS)",
          cols, rows, [1.5, 1, 1, 1, 1, 1],
          "출처: DART 사업보고서(2022~2025). 2026E는 12월 4일 컨센서스 19곳 평균(매출·영업이익)과 DS투자증권 순이익 추정, ROE는 자체 계산. 빈칸은 확인 범위 밖.",
          highlight_col=5, fsize=22)


def table_peers():
    cols = ["구분", "삼성전기", "무라타", "이비덴", "대덕전자"]
    rows = [
        ["3분기 영업이익률", "18.4%", "25.1%", "27.6%", "21.0%"],
        ["최근 분기 매출증가율", "+30.3%", "+21.0%", "+26.0%", "+46.1%"],
        ["PER (후행)", "60.7배", "35.7배", "28.7배", "24.5배"],
        ["PBR", "7.27배", "3.96배", "6.13배", "4.37배"],
        ["증설 규모", "6조 7,800억", "1조 엔", "5,000억 엔", "1조 3,250억"],
        ["증설 가동 시점", "2028년", "2027~28년", "2028년", "2030년"],
    ]
    table(os.path.join(OUT, "05_table-peers-semco.png"),
          "경쟁사 4사 비교, 이익률 1위는 삼성전기가 아니다",
          "영업이익률은 무라타와 이비덴이 높고, 밸류에이션은 삼성전기가 가장 비싸다",
          cols, rows, [1.7, 1.15, 1.05, 1.05, 1.05],
          "출처: 각사 실적발표·공시, 네이버금융·야후파이낸스(2026.12.04). 매출증가율은 무라타·대덕전자가 7~9월, 이비덴이 4~6월. 대덕전자 증설은 2027년 7,100억 + 2030년 6,150억 합계.",
          highlight_col=1, fsize=22)


# ---------------------------------------------------------------- 06 cash chart
def chart_cash():
    W, H = 1180, 760
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 8), fill=INK)

    d.text((36, 40), "이익은 1조인데, 손에 남은 현금은 2,400억", font=GB(36), fill=INK)
    d.text((36, 96), "2025년 삼성전기 연결 현금흐름. 영업이익의 94.5%가 감가상각이었습니다.", font=GM(21), fill=MUTED)

    base_y = 560
    maxv = 12000
    items = [("영업이익", 9133, INK, "9,133억"),
             ("감가상각비", 8632, (100, 116, 139), "8,632억"),
             ("설비투자", 11921, (234, 88, 12), "1조 1,921억"),
             ("잉여현금흐름", 2435, CYAN_DK, "2,435억")]
    x0 = 90
    bw = 150
    gap = 95
    for i, (lab, v, color, txt) in enumerate(items):
        h = int((v / maxv) * 370)
        x = x0 + i * (bw + gap)
        d.rectangle((x, base_y - h, x + bw, base_y), fill=color)
        tw = d.textlength(txt, font=XB(30))
        d.text((x + bw / 2 - tw / 2, base_y - h - 46), txt, font=XB(30), fill=INK)
        tw2 = d.textlength(lab, font=GM(21))
        d.text((x + bw / 2 - tw2 / 2, base_y + 16), lab, font=GM(21), fill=INK_SOFT)

    d.line((60, base_y, W - 60, base_y), fill=INK, width=2)
    d.text((60, base_y + 62), "설비투자를 빼면 영업이익의 26.7%만 현금으로 남습니다.", font=XB(22), fill=(234, 88, 12))
    d.text((60, base_y + 98), "2026~2028년 FC-BGA 증설 6조 7,800억 원이 더 집행되면 이 비율은 더 내려갑니다.", font=GM(19), fill=MUTED)
    d.text((60, base_y + 142), "출처: 삼성전기 2025년 연결감사보고서 현금흐름표·부문정보 주석. FCF = 영업활동현금흐름 − 유형·무형자산 취득", font=GM(17), fill=MUTED)
    img.save(os.path.join(OUT, "06_chart-cash-semco.png"))
    print("06 ok", img.size)


if __name__ == "__main__":
    cover()
    table_5y()
    table_peers()
    chart_cash()
