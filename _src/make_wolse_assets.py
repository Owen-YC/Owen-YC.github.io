#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-05 1회차 MONEY·LIFE (월세 세액공제 2026 귀속) 이미지 생성"""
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
GS = lambda s: font("Pretendard-SemiBold.ttf", s) if os.path.exists(os.path.join(F, "Pretendard-SemiBold.ttf")) else font("Pretendard-Medium.ttf", s)

INK      = (15, 23, 42)
INK_SOFT = (71, 85, 105)
MUTED    = (138, 138, 138)
LINE     = (226, 232, 240)
BG_SOFT  = (248, 250, 252)
AMBER    = (194, 65, 12)
AMBER_LT = (255, 237, 213)
GREEN    = (5, 120, 87)
GREEN_LT = (209, 250, 229)


# ---------------------------------------------------------------- 01 썸네일
def cover():
    W = H = 800
    base = Image.open("/workspace/downloads/wolse-cover-base-20261205.png").convert("RGB")
    bw, bh = base.size
    side = min(bw, bh)
    left = (bw - side) // 2
    top = bh - side                      # 아래쪽(영수증·계약서) 살리기
    base = base.crop((left, top, left + side, bh)).resize((W, H), Image.LANCZOS)

    # 상단 그라데이션으로 타이포 자리 확보
    grad = Image.new("L", (1, H), 0)
    for y in range(H):
        t = y / H
        v = int(246 * max(0.0, 1 - (t / 0.60)) ** 1.20)
        grad.putpixel((0, y), v)
    overlay = Image.new("RGB", (W, H), (8, 9, 12))
    base = Image.composite(overlay, base, grad.resize((W, H)))

    # 하단 비네트
    vig = Image.new("L", (W, H), 0)
    dv = ImageDraw.Draw(vig)
    dv.rectangle((0, H - 190, W, H), fill=115)
    vig = vig.filter(ImageFilter.GaussianBlur(72))
    base = Image.composite(Image.new("RGB", (W, H), (5, 6, 8)), base, vig)

    d = ImageDraw.Draw(base)

    d.text((52, 50), "MONEY · LIFE", font=XB(21), fill=(251, 146, 60))
    d.text((52, 82), "2026.12.05 · 연말정산", font=GM(21), fill=(148, 163, 184))
    d.line((52, 118, 748, 118), fill=(60, 55, 48), width=2)

    d.text((44, 142), "187만", font=XB(158), fill=(255, 255, 255))
    d.text((50, 322), "월세 1,200만 원의 실제 환급액", font=GM(24), fill=(214, 211, 209))

    d.text((52, 384), "12월 31일", font=GB(62), fill=(255, 255, 255))
    d.text((52, 458), "집 사면 0원", font=GB(62), fill=(251, 146, 60))

    # 하단 한 줄만 (영수증 위에 겹치지 않게 어두운 구간에)
    d.text((52, 590), "한도 1,000만 · 15~17%", font=XB(27), fill=(255, 255, 255))

    base.save(os.path.join(OUT, "01_thumb-wolse-20261205.png"), quality=95)
    print("ok 01_thumb")


# ---------------------------------------------------------------- og 1200x630
def og():
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), (12, 14, 20))
    base = Image.open("/workspace/downloads/wolse-cover-base-20261205.png").convert("RGB")
    bw, bh = base.size
    side = min(bw, bh)
    base = base.crop((bw - side, bh - side, bw, bh)).resize((H, H), Image.LANCZOS)
    img.paste(base, (W - H, 0))
    mask = Image.new("L", (600, H), 0)
    dm = ImageDraw.Draw(mask)
    for x in range(600):
        dm.line((x, 0, x, H), fill=int(255 * min(1.0, x / 520)))
    img.paste(base, (W - H, 0), Image.new("L", (H, H), 255).crop((0, 0, H, H)))

    # 왼쪽 어두운 판
    panel = Image.new("RGB", (760, H), (12, 14, 20))
    img.paste(panel, (0, 0))

    d = ImageDraw.Draw(img)
    d.text((70, 84), "MONEY · LIFE", font=XB(24), fill=(251, 146, 60))
    d.text((70, 128), "2026년 귀속 연말정산 · 12월 5일", font=GM(24), fill=(148, 163, 184))
    d.text((62, 196), "187만", font=XB(140), fill=(255, 255, 255))
    d.text((70, 360), "월세 1,200만 원 냈을 때", font=GM(30), fill=(212, 212, 216))
    d.text((70, 408), "12월 31일 집 사면 0원", font=GB(52), fill=(251, 146, 60))
    d.text((70, 492), "한도 1,000만 · 공제율 15~17%", font=GM(26), fill=(176, 178, 186))
    d.text((70, 536), "국세청 연말정산 안내 · 조특법 제95조의2", font=GM(22), fill=(120, 126, 138))

    img.save(os.path.join(OUT, "og-wolse-20261205.jpg"), quality=92)
    print("ok og")


# ---------------------------------------------------------------- 표 공통
def table_frame(w, h, title, sub):
    img = Image.new("RGB", (w, h), (255, 255, 255))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, w, 8), fill=AMBER)
    d.text((48, 44), title, font=XB(40), fill=INK)
    d.text((48, 100), sub, font=GM(22), fill=MUTED)
    return img, d


def pill(d, x, y, text, fg=AMBER, bg=AMBER_LT, fs=22):
    f = XB(fs)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle((x, y, x + tw + 32, y + fs + 20), (fs + 20) // 2, fill=bg)
    d.text((x + 16, y + 9), text, font=f, fill=fg)
    return x + tw + 44


# ---------------------------------------------------------------- 04 환급액 표
def table_refund():
    W, H = 1240, 860
    img, d = table_frame(W, H, "월세 얼마 냈을 때 얼마 돌아오나",
                          "2026년 귀속 기준 · 연간 월세 × 공제율, 한도 1,000만 원 · 지방소득세 10% 포함")
    rows = [
        ("40만 원", "480만", "81만 6,000", "72만", "89만 7,600", "79만 2,000"),
        ("50만 원", "600만", "102만", "90만", "112만 2,000", "99만"),
        ("60만 원", "720만", "122만 4,000", "108만", "134만 6,400", "118만 8,000"),
        ("70만 원", "840만", "142만 8,000", "126만", "157만 800", "138만 6,000"),
        ("80만 원", "960만", "163만 2,000", "144만", "179만 5,200", "158만 4,000"),
        ("90만 원", "1,080만 → 1,000만", "170만", "150만", "187만", "165만"),
        ("120만 원", "1,440만 → 1,000만", "170만", "150만", "187만", "165만"),
    ]
    x0, y0 = 48, 156
    colw = [130, 300, 190, 150, 210, 150]
    heads = ["월세", "연간 월세", "17% 공제", "15% 공제", "17% + 지방세", "15% + 지방세"]
    d.rounded_rectangle((x0, y0, W - 48, y0 + 62), 10, fill=(15, 23, 42))
    x = x0
    for i, hh in enumerate(heads):
        d.text((x + 14, y0 + 17), hh, font=XB(21), fill=(255, 255, 255))
        x += colw[i]

    rh = 74
    for r, row in enumerate(rows):
        yy = y0 + 62 + r * rh
        if r % 2 == 0:
            d.rectangle((x0, yy, W - 48, yy + rh), fill=(250, 250, 251))
        if r >= 5:
            d.rectangle((x0, yy, W - 48, yy + rh), fill=AMBER_LT)
        x = x0
        for i, cell in enumerate(row):
            f = XB(23) if i in (0, 2, 3, 4, 5) else GM(22)
            col = INK if i != 4 else AMBER
            d.text((x + 14, yy + 24), cell, font=f, fill=col)
            x += colw[i]
        d.line((x0, yy + rh, W - 48, yy + rh), fill=LINE, width=1)

    d.text((48, 742), "* 공제 전 결정세액이 공제액보다 적으면 실제 환급은 결정세액까지만입니다.",
           font=GM(20), fill=MUTED)
    d.text((48, 776), "* 지방소득세는 결정세액의 10%라, 세액공제액의 10%가 함께 줄어듭니다.",
           font=GM(20), fill=MUTED)
    d.text((48, 812), "자료: 국세청 연말정산 안내 · 조세특례제한법 제95조의2 (2026.12.05 확인)",
           font=GM(18), fill=(160, 160, 160))
    img.save(os.path.join(OUT, "04_table-refund-wolse-20261205.png"))
    print("ok 04")


# ---------------------------------------------------------------- 05 2027 한도 표
def table_2027():
    W, H = 1240, 700
    img, d = table_frame(W, H, "12월 2일 국회가 바꾼 내년 한도",
                          "2027년 1월 1일 이후 지급하는 월세부터 적용 · 2026년 귀속은 아직 1,000만 원")
    y0 = 176
    bars = [
        ("지금 (2026년 귀속)", 1000, "150만", "170만", (148, 163, 184), (241, 245, 249)),
        ("정부 원안", 1200, "180만", "204만", (100, 116, 139), (241, 245, 249)),
        ("본회의 통과", 1400, "210만", "238만", AMBER, AMBER_LT),
    ]
    maxw = 520
    for i, (label, limit, a15, a17, col, bg) in enumerate(bars):
        yy = y0 + i * 150
        d.rounded_rectangle((48, yy, W - 48, yy + 128), 14, fill=bg)
        d.text((76, yy + 22), label, font=XB(28), fill=INK)
        d.text((76, yy + 66), f"한도 연 {limit:,}만 원", font=GM(22), fill=INK_SOFT)
        wbar = int(maxw * limit / 1400)
        d.rounded_rectangle((600, yy + 26, 600 + wbar, yy + 58), 8, fill=col)
        d.text((620, yy + 74), f"15% → {a15}", font=XB(24), fill=INK)
        d.text((860, yy + 74), f"17% → {a17}", font=XB(24), fill=col if col == AMBER else INK)

    d.text((48, 628), "청년(15~34세)은 2027~2029년에 낸 월세에 17%가 적용됩니다. 2026년 귀속분은 지금 한도 그대로입니다.",
           font=GM(20), fill=MUTED)
    d.text((48, 662), "자료: 세정일보 2026.12.02 · 국회 본회의 의결 조특법 개정안 (찬성 167 · 반대 81 · 기권 10)",
           font=GM(18), fill=(160, 160, 160))
    img.save(os.path.join(OUT, "05_table-2027-wolse-20261205.png"))
    print("ok 05")


# ---------------------------------------------------------------- 07 한도 꺾임 차트
def chart():
    W, H = 1240, 720
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 8), fill=AMBER)
    d.text((48, 40), "월세를 더 내도 환급은 187만 원에서 멈춥니다", font=XB(38), fill=INK)
    d.text((48, 94), "연간 월세별 실제 환급액(지방소득세 포함) · 월세 83만 원에서 1,000만 원 한도에 닿습니다",
           font=GM(21), fill=MUTED)

    L, R, T, B = 110, W - 70, 170, 590          # plot area
    XMAX, YMAX = 130.0, 200.0                    # 130만 원 / 200만 원
    px = lambda v: L + (R - L) * v / XMAX
    py = lambda v: B - (B - T) * v / YMAX

    # grid
    for gv in range(0, 201, 50):
        d.line((L, py(gv), R, py(gv)), fill=(238, 241, 245), width=1)
        d.text((L - 16 - d.textlength(f"{gv}", font=GM(18)), py(gv) - 11), f"{gv}", font=GM(18), fill=MUTED)
    for gv in range(0, 131, 20):
        d.text((px(gv) - 18, B + 14), f"{gv}", font=GM(18), fill=MUTED)
    d.text((R - 40, B + 44), "만 원 / 월", font=GM(18), fill=MUTED)
    d.text((L - 96, T - 34), "환급액(만 원)", font=GM(18), fill=MUTED)

    # cap line
    d.line((px(83.33), T, px(83.33), B), fill=(251, 146, 60), width=2)
    d.rounded_rectangle((px(83.33) + 12, T + 150, px(83.33) + 232, T + 186), 8, fill=AMBER_LT)
    d.text((px(83.33) + 24, T + 156), "1,000만 원 한도", font=XB(19), fill=AMBER)

    def series(rate, color):
        pts = []
        for m in range(10, 131):
            annual = m * 12
            base = min(annual, 1000)
            pts.append((px(m), py(base * rate * 1.1)))        # 만원 단위
        d.line(pts, fill=color, width=5, joint="curve")

    series(0.17, AMBER)
    series(0.15, (71, 85, 105))

    # labels
    d.rounded_rectangle((px(100), py(187) - 52, px(100) + 250, py(187) - 6), 10, fill=AMBER_LT)
    d.text((px(100) + 14, py(187) - 44), "17% · 187만 원", font=XB(22), fill=AMBER)
    d.text((px(96), py(165) + 10), "15% · 165만 원", font=XB(22), fill=(51, 65, 85))

    # 0원 case
    d.rounded_rectangle((L + 8, T + 30, L + 512, T + 98), 12, fill=(254, 242, 242))
    d.text((L + 24, T + 44), "12월 31일 집이 있으면 두 선 모두 0원",
           font=XB(23), fill=(185, 28, 28))
    d.text((L + 24, T + 76), "그해에 낸 월세 전부가 공제 대상에서 빠집니다", font=GM(19), fill=(153, 27, 27))

    d.text((48, 668), "자료: 국세청 · 조세특례제한법 제95조의2. 공제 전 결정세액이 작으면 환급액도 그만큼 작아집니다.",
           font=GM(18), fill=(160, 160, 160))
    img.save(os.path.join(OUT, "07_chart-cap-wolse-20261205.png"))
    print("ok 07")


# ---------------------------------------------------------------- 스크린샷 크롭
def crops():
    jobs = [
        ("/workspace/browser/nts-wolse-2-2026-12-05-100254.png", (290, 96, 1342, 836), "02_nts-wolse-20261205.png"),
        ("/workspace/browser/sejung-wolse-2026-12-05-100308.png", (356, 282, 1178, 500), "03_news-sejung-wolse-20261205.png"),
        ("/workspace/browser/law-952-zoom-2026-12-05-100325.png", (40, 168, 1490, 452), "06_law-952-wolse-20261205.png"),
    ]
    for src, box, name in jobs:
        im = Image.open(src).convert("RGB")
        im.crop(box).save(os.path.join(OUT, name))
        print("ok", name, im.crop(box).size)


if __name__ == "__main__":
    cover()
    og()
    table_refund()
    table_2027()
    chart()
    crops()


# ---------------------------------------------------------------- 03 기사 헤드라인 카드
def news_card():
    head = Image.open("/workspace/browser/sejung-head-ref-2026-12-05-100604.png").convert("RGB")
    W, H = 1240, 400
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 8), fill=AMBER)
    d.text((60, 40), "세정일보 · 2026.12.02 21:47", font=GM(21), fill=MUTED)
    hw = 1120
    hh = int(head.height * hw / head.width)
    head = head.resize((hw, hh), Image.LANCZOS)
    img.paste(head, (60, 82))
    y = 82 + hh + 26
    d.text((60, y), "국회 본회의 의결  찬성 167 · 반대 81 · 기권 10 (재석 258)", font=XB(23), fill=INK)
    d.text((60, y + 44), "월세액 세액공제 한도 1,000만 원 → 1,400만 원 · 2027년 1월 1일 이후 지급분부터", font=GM(21), fill=(120, 113, 108))
    img.save(os.path.join(OUT, "03_news-sejung-wolse-20261205.png"))
    print("ok 03 card")
