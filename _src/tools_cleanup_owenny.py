#!/usr/bin/env python3
"""과거 글 금지요소 정비 (2026-12-17)
- SYNC 10절(2026-12-10 소유자 지시): '🐙 Owenny의 생각' 상자·소제목·이름표 전면 삭제.
  상자 안 의견 문단은 글자를 그대로 두고 본문 문단으로 남긴다.
- Owen's AI Lab 표준 §2: 소제목 이모지 장식 0건. 이모지 머리표만 걷어낸다.
"""
import re, sys
from pathlib import Path

LABEL = '🐙 Owenny의 생각'
P_STYLE = 'margin:0 0 18px 0;line-height:1.85'
EMOJI_HEAD = re.compile(r'^(?:[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\u2190-\u21FF\uFE0F\u200D]+\s*)+')

def find_container(t, pos):
    """pos를 감싸는 가장 가까운 div/blockquote 시작과 끝 위치."""
    best = None
    for tag in ('div', 'blockquote'):
        for m in re.finditer(r'<' + tag + r'\b', t):
            if m.start() > pos:
                break
            # matching close
            depth = 0
            end = None
            for c in re.finditer(r'<(/?)' + tag + r'\b', t[m.start():]):
                if c.group(1) == '':
                    depth += 1
                else:
                    depth -= 1
                    if depth == 0:
                        end = m.start() + t[m.start():].index('>', c.end()) + 1
                        break
            if end and end > pos:
                if best is None or m.start() > best[0]:
                    best = (m.start(), end)
    return best

def restyle(p_inner, inner_html):
    return '<p style="%s">%s</p>' % (P_STYLE, inner_html.strip())

def clean(t):
    log = []
    # 1) 이름표 소제목 삭제
    t, n = re.subn(r'<h2[^>]*>\s*' + re.escape(LABEL) + r'\s*</h2>', '', t)
    if n:
        log.append('h2_label_removed:%d' % n)
    # 2) 상자 안 이름표 삭제 + 상자 걷기
    while True:
        m = re.search(r'<p[^>]*>\s*' + re.escape(LABEL) + r'\s*</p>', t)
        if not m:
            break
        box = find_container(t, m.start())
        if box:
            s, e = box
            block = t[s:e]
            inner = re.sub(r'^<[^>]+>', '', block)
            inner = re.sub(r'</(?:div|blockquote)>$', '', inner)
            inner = re.sub(r'<p[^>]*>\s*' + re.escape(LABEL) + r'\s*</p>', '', inner)
            paras = re.findall(r'<p[^>]*>(.*?)</p>', inner, flags=re.S)
            rest = re.sub(r'<p[^>]*>.*?</p>', '', inner, flags=re.S).strip()
            if rest:
                log.append('WARN_container_extra:%r' % rest[:80])
            new = '\n'.join(restyle(None, p) for p in paras)
            t = t[:s] + new + t[e:]
            log.append('box_unwrapped:paras=%d' % len(paras))
        else:
            t = t[:m.start()] + t[m.end():]
            log.append('label_para_removed')
        if 'Owenny' not in t:
            break
    # 3) 형광 강조 배경 제거
    t, n = re.subn(r'<strong style="background:#fff8b2;padding:2px 3px">', '<strong>', t)
    if n:
        log.append('highlight_removed:%d' % n)
    # 4) 소제목 이모지 머리표 제거
    def h2stripper(m):
        attrs, inner = m.group(1), m.group(2)
        new_inner = EMOJI_HEAD.sub('', inner)
        if new_inner != inner:
            log.append('h2_emoji:%r->%r' % (inner[:24], new_inner[:24]))
        return '<h2%s>%s</h2>' % (attrs, new_inner)
    t = re.sub(r'<h2([^>]*)>(.*?)</h2>', h2stripper, t, flags=re.S)
    # 5) 📌 라벨 제거
    t, n = re.subn(r'(<p[^>]*>|<strong[^>]*>)\s*📌\s*', r'\1', t)
    if n:
        log.append('pin_removed:%d' % n)
    return t, log

def main():
    write = '--write' in sys.argv
    root = Path(__file__).resolve().parent / 'content'
    for f in sorted(root.glob('*.html')):
        t0 = f.read_text(encoding='utf-8')
        t1, log = clean(t0)
        if t1 != t0:
            print(f.name, log)
            if write:
                f.write_text(t1, encoding='utf-8')

if __name__ == '__main__':
    main()
