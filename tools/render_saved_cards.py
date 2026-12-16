#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
오늘의키티 저장형 일정·마감 카드뉴스 렌더러 (1080×1350 PNG)
==============================================================
`@monggeul.talk` 스타일의 저장형 일정·품절·신상 총정리 카드뉴스를
오늘의키티 톤(파스텔 민트 + 로즈 핑크 + 노란 형광펜)으로 그린다.

구성 (총 6장)
- 1장: 표지 — "키티 덕후들 12월 일정·마감 총정리"
- 2~5장: 본문 카드 — 상단 실물 사진(출처 갈무리 + 상태 오버레이),
  번호·브랜드 배지, 핵심 한 줄 헤드라인, 흰색 라운드 요약표(기간/굿즈/판매처·가격/꿀팁), 각주
- 6장: 저장용 요약 카드 — "저장해 두기 / 날짜만 한눈에" 타임라인

렌더링 방식
- 원래 기획은 HTML→PNG 이지만, 이 작업 환경에는 Chromium/Playwright 가 없다.
  기존 `render_cards.py` 와 같은 Pillow + Noto Sans CJK KR(굵기는 외곽선으로 보정)로
  같은 레이아웃을 서버에서 직접 그려서 1080×1350 PNG 로 저장한다.
  같은 내용의 HTML 미리보기(`preview.html`)도 함께 만들며, 템플릿은
  `tools/templates/saved_roundup_preview.html` 에 둔다.

사용법
------
    python3 tools/render_saved_cards.py --pack insta-pack-2026-12-16-saved-roundup.json
    python3 tools/render_saved_cards.py --pack ... --out assets/cards --verify-only
    python3 tools/render_saved_cards.py --pack ... --json

출력 (기본)
    assets/cards/<date>/<id>/1.png … 6.png
    assets/cards/<date>/<id>/caption.txt
    assets/cards/<date>/<id>/meta.json
    assets/cards/<date>/<id>/preview.html
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from datetime import date as date_cls
from datetime import datetime
from zoneinfo import ZoneInfo

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TZ = ZoneInfo("Asia/Seoul")

W, H = 1080, 1350

FONT_CANDIDATES = [
    "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf",
    "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/nanum/NanumGothic.ttf",
]
FONT_PATH = next((p for p in FONT_CANDIDATES if pathlib.Path(p).exists()), None)
if not FONT_PATH:
    raise SystemExit("[x] 한글 폰트(Noto Sans CJK KR)를 찾을 수 없습니다.")
LOGO_PATH = ROOT / "assets" / "logo" / "todaykitty-logo-horizontal.png"
DATA_PATH = ROOT / "data.json"
TEMPLATE_PATH = HERE / "templates" / "saved_roundup_preview.html"

# ---------------------------------------------------------------------------
# 팔레트 — 파스텔 민트 배경 + 오늘의키티 로즈 핑크 + 노란 형광펜
# ---------------------------------------------------------------------------
INK = (27, 36, 54)          # 짙은 네이비 블랙 (제목·본문)
INK_2 = (66, 78, 94)        # 보조 본문
MUTED = (122, 136, 142)     # 각주
PINK = (236, 84, 120)       # 강조 핑크
PINK_DARK = (214, 62, 102)  # 흰 배경 위 핑크 텍스트
PINK_PILL = (241, 102, 134) # 핑크 배지
YELLOW = (255, 232, 118)    # 형광펜
WHITE = (255, 255, 255)
MINT_TOP = (230, 246, 241)
MINT_BOTTOM = (207, 234, 226)
CARD_LINE = (228, 239, 234)
DARK_BADGE = (25, 34, 52)

_FONT_CACHE: dict[int, ImageFont.FreeTypeFont] = {}


def font(size: int) -> ImageFont.FreeTypeFont:
    size = max(8, int(round(size)))
    if size not in _FONT_CACHE:
        _FONT_CACHE[size] = ImageFont.truetype(FONT_PATH, size)
    return _FONT_CACHE[size]


def stroke_for(size: int, weight: int) -> int:
    """Bold 폰트가 없는 환경이라 외곽선 두께로 굵기를 보정한다."""
    if weight >= 900:
        return max(1, int(round(size * 0.030)))
    if weight >= 700:
        return max(1, int(round(size * 0.020)))
    return 0


def text_len(draw: ImageDraw.ImageDraw, txt: str, size: int) -> float:
    return draw.textlength(txt, font=font(size))


def draw_text(draw, xy, txt, size, weight=400, fill=INK, anchor="la"):
    sw = stroke_for(size, weight)
    draw.text(xy, txt, font=font(size), fill=fill, anchor=anchor,
              stroke_width=sw, stroke_fill=fill)


def draw_segments(draw, x, y, segments, size, weight=400, gap=0, anchor_top=True):
    """[(텍스트, 색, 형광펜여부), ...] 를 왼쪽부터 이어 그린다. 끝 x 반환."""
    sw = stroke_for(size, weight)
    cx = x
    for text, color, hl in segments:
        if not text:
            continue
        w = draw.textlength(text, font=font(size))
        if hl:
            hy0 = y + size * 0.54
            hy1 = y + size * 1.06
            draw.rounded_rectangle((cx - size * 0.05, hy0, cx + w + size * 0.05, hy1),
                                   radius=max(4, int(size * 0.10)), fill=YELLOW)
        draw.text((cx, y), text, font=font(size), fill=color, anchor="la",
                  stroke_width=sw, stroke_fill=color)
        cx += w + gap
    return cx


# ---------------------------------------------------------------------------
# 배경 / 공용 UI
# ---------------------------------------------------------------------------
def make_background() -> Image.Image:
    grad = Image.new("RGB", (1, H))
    gd = ImageDraw.Draw(grad)
    for y in range(H):
        t = y / (H - 1)
        c = tuple(int(round(MINT_TOP[i] * (1 - t) + MINT_BOTTOM[i] * t)) for i in range(3))
        gd.point((0, y), fill=c)
    bg = grad.resize((W, H)).convert("RGBA")

    draw = ImageDraw.Draw(bg, "RGBA")
    # 은은한 도트 패턴 (참고 이미지의 민트 도트 배경)
    for row, y in enumerate(range(18, H, 34)):
        offset = 17 if row % 2 else 0
        for x in range(offset, W, 34):
            draw.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(255, 255, 255, 95))
    return bg


def soft_shadow(img: Image.Image, box, radius: int, offset=(0, 12), blur=18, alpha=26):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 + offset[0], y0 + offset[1], x1 + offset[0], y1 + offset[1]),
                        radius=radius, fill=(18, 36, 46, alpha))
    layer = layer.filter(ImageFilter.GaussianBlur(blur))
    img.alpha_composite(layer)


def draw_pill(draw, x, y, text, size=26, weight=900, bg=PINK_PILL, fg=WHITE,
              pad_x=22, pad_y=11, anchor_right=False, radius=None):
    """텍스트 알약 배지를 그리고 (x0,y0,x1,y1)를 돌려준다."""
    tw = draw.textlength(text, font=font(size))
    w = tw + pad_x * 2 + stroke_for(size, weight) * 2
    h = size * 1.38 + pad_y * 2
    if anchor_right:
        x = x - w
    r = h / 2 if radius is None else radius
    draw.rounded_rectangle((x, y, x + w, y + h), radius=r, fill=bg)
    # 시각적 중앙 정렬: anchor 'lm' 의 가운데 기준
    draw_text(draw, (x + w / 2, y + h / 2 - size * 0.02), text, size, weight, fg, anchor="mm")
    return (x, y, x + w, y + h), w, h


def draw_page_dots(img: Image.Image, active: int, total: int = 6, y: int = 1322):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    gap = 22
    total_w = (total - 1) * gap
    cx = W / 2 - total_w / 2
    for i in range(total):
        x = cx + i * gap
        if i + 1 == active:
            d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(27, 36, 54, 235))
        else:
            d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(255, 255, 255, 220))
    img.alpha_composite(layer)


def draw_footnote(draw, text, y=1276, x=56, size=22, fill=MUTED):
    draw_text(draw, (x, y), text, size, 500, fill, anchor="la")


# ---------------------------------------------------------------------------
# 사진 영역
# ---------------------------------------------------------------------------
def cover_fit(src: Image.Image, w: int, h: int, focus=(0.5, 0.5)) -> Image.Image:
    sw, sh = src.size
    scale = max(w / sw, h / sh)
    nw, nh = int(round(sw * scale)), int(round(sh * scale))
    resized = src.resize((nw, nh), Image.LANCZOS)
    left = int(round((nw - w) * focus[0]))
    top = int(round((nh - h) * focus[1]))
    return resized.crop((left, top, left + w, top + h))


def make_photo_band(src: Image.Image, w: int, h: int, radius: int = 34,
                    mode: str = "blur_contain", focus=(0.5, 0.5)) -> Image.Image:
    """실물 사진을 라운드 사진 영역으로 가공한다.
    blur_contain: 같은 사진을 크게 흐린 배경 위에 원본 비율 그대로 얹는다.
    cover: 영역을 꽉 채워 자른다.
    """
    src = src.convert("RGB")
    if mode == "cover":
        band = cover_fit(src, w, h, focus).convert("RGBA")
    else:
        # 배경: 모서리 대표색(제품 사진의 여백색)을 기준으로 흐린 확대컷을 살짝 섞는다.
        sw, sh = src.size
        patches = []
        for bx, by in ((0, 0), (sw - 16, 0), (0, sh - 16), (sw - 16, sh - 16)):
            patches.append(src.crop((bx, by, min(bx + 16, sw), min(by + 16, sh))).resize((1, 1)))
        edge = tuple(sum(p.getpixel((0, 0))[i] for p in patches) // len(patches) for i in range(3))
        if min(edge) >= 235:
            # 흰 배경 제품컷: 제품의 대표색을 아주 옅게 깔아 파스텔 스튜디오 배경을 만든다.
            small = src.resize((48, 48), Image.LANCZOS)
            pixels = small.get_flattened_data() if hasattr(small, "get_flattened_data") else small.getdata()
            colorful = [p for p in pixels
                        if not (p[0] > 232 and p[1] > 232 and p[2] > 232)
                        and max(p) >= 150 and sum(p) >= 360]
            if colorful:
                dom = tuple(sum(p[i] for p in colorful) // len(colorful) for i in range(3))
                tint = tuple(int(round(WHITE[i] * 0.80 + dom[i] * 0.20)) for i in range(3))
                # 위쪽은 살짝 밝게, 아래쪽은 틴트가 조금 진한 그라데이션
                bg = Image.new("RGB", (w, h), tint)
            else:
                bg = Image.new("RGB", (w, h), WHITE)
        else:
            blurred = cover_fit(src, w, h, focus).filter(ImageFilter.GaussianBlur(40))
            solid = Image.new("RGB", (w, h), edge)
            bg = Image.blend(blurred, solid, 0.72)
            bg = Image.blend(bg, Image.new("RGB", (w, h), WHITE), 0.10)
        bg = bg.convert("RGBA")

        max_w, max_h = w * 0.94, h * 0.90
        scale = min(max_w / src.width, max_h / src.height)
        fw, fh = max(1, int(round(src.width * scale))), max(1, int(round(src.height * scale)))
        fg = src.resize((fw, fh), Image.LANCZOS)
        px, py = (w - fw) // 2, (h - fh) // 2

        sh = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        sd = ImageDraw.Draw(sh)
        sd.rounded_rectangle((px - 2, py + 8, px + fw + 2, py + fh + 16),
                             radius=20, fill=(20, 36, 44, 80))
        sh = sh.filter(ImageFilter.GaussianBlur(16))
        bg.alpha_composite(sh)

        mask = Image.new("L", (fw, fh), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, fw - 1, fh - 1), radius=20, fill=255)
        bg.paste(fg, (px, py), mask)
        band = bg

    outer = Image.new("L", (w, h), 0)
    ImageDraw.Draw(outer).rounded_rectangle((0, 0, w - 1, h - 1), radius=radius, fill=255)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    out.paste(band, (0, 0), outer)
    return out


# ---------------------------------------------------------------------------
# 리치 텍스트(형광펜 [[...]]) 줄바꿈
# ---------------------------------------------------------------------------
def parse_rich(text: str):
    parts = re.split(r"(\[\[.*?\]\])", text or "")
    runs = []
    for p in parts:
        if not p:
            continue
        if p.startswith("[[") and p.endswith("]]"):
            runs.append((p[2:-2], True))
        else:
            runs.append((p, False))
    return runs


def rich_to_chars(text: str):
    chars = []
    for t, hl in parse_rich(text):
        for ch in t:
            chars.append((ch, hl))
    return chars


def chars_to_segments(chars):
    segs = []
    for ch, hl in chars:
        if segs and segs[-1][2] == hl:
            segs[-1] = (segs[-1][0] + ch, segs[-1][1], hl)
        else:
            segs.append((ch, PINK_DARK if False else INK, hl))
    return segs


def wrap_rich(chars, draw, size: int, max_w: float):
    """공백 단위로 줄바꿈한 줄 목록(각 줄은 (char, hl) 리스트)."""
    tokens, i, n = [], 0, len(chars)
    while i < n:
        j = i
        while j < n and chars[j][0] != " ":
            j += 1
        if j < n:
            j += 1  # 공백 포함
        tokens.append(chars[i:j])
        i = j

    lines, cur, cur_w = [], [], 0.0
    for tok in tokens:
        tok = list(tok)
        tstr = "".join(c for c, _ in tok)
        tw = draw.textlength(tstr, font=font(size))
        if cur and cur_w + tw > max_w:
            while cur and cur[-1][0] == " ":
                cur.pop()
            lines.append(cur)
            cur, cur_w = [], 0.0
            while tok and tok[0][0] == " ":
                tok.pop(0)
            tstr = "".join(c for c, _ in tok)
            tw = draw.textlength(tstr, font=font(size)) if tstr else 0
        if not tok:
            continue
        # 한 단어가 한 줄 폭을 넘으면 글자 단위로 자른다
        if tw > max_w:
            for ch, hl in tok:
                cw = draw.textlength(ch, font=font(size))
                if cur and cur_w + cw > max_w:
                    lines.append(cur)
                    cur, cur_w = [], 0.0
                cur.append((ch, hl))
                cur_w += cw
            continue
        cur.extend(tok)
        cur_w += tw
    while cur and cur[-1][0] == " ":
        cur.pop()
    if cur or not lines:
        lines.append(cur)
    return lines


def draw_rich_lines(draw, x, y_start, lines, size, color=INK, weight=500, line_h_ratio=1.34):
    lh = size * line_h_ratio
    for i, chars in enumerate(lines):
        if not chars:
            continue
        segs = [(t, color, hl) for t, hl in parse_rich_from_chars(chars)]
        draw_segments(draw, x, y_start + i * lh, segs, size, weight)
    return y_start + len(lines) * lh


def parse_rich_from_chars(chars):
    out = []
    for ch, hl in chars:
        if out and out[-1][1] == hl:
            out[-1] = (out[-1][0] + ch, hl)
        else:
            out.append((ch, hl))
    return out


# ---------------------------------------------------------------------------
# 공통: 요약표 카드
# ---------------------------------------------------------------------------
def draw_table_card(img, draw, x, y, w, rows, label_size=26, value_size=26,
                    label_w=156, pad_x=40, pad_y=24, row_min_h=62, line_gap=0):
    """흰색 라운드 요약표. rows: [(label, rich_text), ...]. 카드 높이 반환."""
    inner_w = w - pad_x * 2
    value_w = inner_w - label_w
    line_h = value_size * 1.34

    layouts = []
    for label, value in rows:
        lines = wrap_rich(rich_to_chars(value), draw, value_size, value_w)
        layouts.append((label, lines))
        content_h = len(lines) * line_h
        row_h = max(row_min_h, content_h + 26)
        layout_entry = None  # noqa

    # 먼저 높이 계산
    heights = [max(row_min_h, len(l) * line_h + 26) for _, l in layouts]
    card_h = pad_y * 2 + sum(heights)

    soft_shadow(img, (x, y, x + w, y + card_h), radius=30, offset=(0, 12), blur=20, alpha=24)
    draw = ImageDraw.Draw(img, "RGBA")
    draw.rounded_rectangle((x, y, x + w, y + card_h), radius=30, fill=WHITE + (255,))

    cy = y + pad_y
    for idx, ((label, lines), row_h) in enumerate(zip(layouts, heights)):
        # 라벨
        draw_text(draw, (x + pad_x, cy + row_h / 2 - label_size * 0.02), label,
                  label_size, 900, PINK_DARK, anchor="lm")
        # 값 줄들 (세로 가운데 정렬)
        content_h = len(lines) * line_h
        y_text = cy + (row_h - content_h) / 2 - value_size * 0.02
        for li, chars in enumerate(lines):
            segs = [(t, INK, hl) for t, hl in parse_rich_from_chars(chars)]
            draw_segments(draw, x + pad_x + label_w, y_text + li * line_h, segs,
                          value_size, 500)
        if idx < len(layouts) - 1:
            ly = cy + row_h
            draw.line((x + pad_x, ly, x + w - pad_x, ly), fill=CARD_LINE, width=2)
        cy += row_h
    return card_h


# ---------------------------------------------------------------------------
# 슬라이드 1 — 표지
# ---------------------------------------------------------------------------
def render_cover(pack) -> Image.Image:
    img = make_background()
    draw = ImageDraw.Draw(img, "RGBA")
    cover = pack["cover"]

    # 상단: 로고 + 핸들
    if LOGO_PATH.exists():
        logo = Image.open(LOGO_PATH).convert("RGBA")
        lh = 60
        lw = int(round(logo.width * lh / logo.height))
        img.alpha_composite(logo.resize((lw, lh), Image.LANCZOS), (62, 52))
    draw_text(draw, (W - 62, 68), pack.get("handle", "@todaykitty.kr"), 25, 700, INK_2, anchor="ra")

    # 기준 알약
    draw_pill(draw, 64, 162, cover["pill"], size=27, weight=900, bg=PINK_PILL, fg=WHITE,
              pad_x=24, pad_y=12)

    # 타이틀
    title_lines = cover["title"]
    max_title_w = W - 64 * 2
    tsize = 104
    while tsize > 70:
        widest = max(draw.textlength(t, font=font(tsize)) for t, _ in title_lines)
        if widest <= max_title_w:
            break
        tsize -= 2
    ty = 246
    line_h = tsize * 1.18
    highlight_last = cover.get("highlight_last")
    for i, (txt, kind) in enumerate(title_lines):
        color = PINK if kind == "pink" else INK
        hl = bool(highlight_last and txt == highlight_last)
        draw_segments(draw, 64, ty + i * line_h, [(txt, color, hl)], tsize, 900)
    ty_end = ty + len(title_lines) * line_h

    # 서브타이틀
    sub_y = ty_end + 14
    for line in cover["subtitle"].split("\n"):
        draw_text(draw, (66, sub_y), line, 32, 500, INK_2)
        sub_y += 44

    # 4건 목록 (TOC)
    list_top = max(sub_y + 26, 706)
    lx, lw = 56, W - 56 * 2
    row_h, gap = 74, 12
    for i, row in enumerate(cover["list"]):
        ry = list_top + i * (row_h + gap)
        soft_shadow(img, (lx, ry, lx + lw, ry + row_h), radius=24, offset=(0, 6), blur=12, alpha=18)
        d2 = ImageDraw.Draw(img, "RGBA")
        d2.rounded_rectangle((lx, ry, lx + lw, ry + row_h), radius=24, fill=WHITE + (250,))
        # 번호 원
        cx, cy = lx + 46, ry + row_h / 2
        d2.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=DARK_BADGE)
        draw_text(d2, (cx, cy - 1), str(row["num"]), 26, 900, WHITE, anchor="mm")
        draw_text(d2, (lx + 86, cy - 1), row["label"], 30, 700, INK, anchor="lm")
        if row.get("urgent"):
            draw_pill(d2, lx + lw - 20, cy - 21, row["date"], size=24, weight=900,
                      bg=PINK_PILL, fg=WHITE, pad_x=18, pad_y=8, anchor_right=True)
        else:
            draw_text(d2, (lx + lw - 28, cy - 1), row["date"], 28, 700, PINK_DARK, anchor="rm")

    # 아래 저장 안내
    hint_y = list_top + len(cover["list"]) * (row_h + gap) + 26
    hint = cover.get("hint", "")
    if hint:
        tw = draw.textlength(hint, font=font(29))
        pill_w = tw + 64
        px = (W - pill_w) / 2
        draw.rounded_rectangle((px, hint_y, px + pill_w, hint_y + 58), radius=29,
                               fill=(255, 255, 255, 230))
        draw_text(draw, (W / 2, hint_y + 28), hint, 29, 900, PINK_DARK, anchor="mm")

    draw_footnote(draw, cover.get("footnote", ""), y=1276)
    draw_page_dots(img, active=1)
    return img.convert("RGB")


# ---------------------------------------------------------------------------
# 슬라이드 2~5 — 본문 카드
# ---------------------------------------------------------------------------
def render_item(pack, item, slide_no: int, total: int = 6) -> Image.Image:
    img = make_background()
    draw = ImageDraw.Draw(img, "RGBA")

    # 1) 상단 실물 사진
    px, py, pw, ph = 48, 40, W - 96, 596
    img_path = (ROOT / str(item["image"]).lstrip("./")).resolve()
    if not img_path.exists():
        raise SystemExit("[x] 이미지 없음: %s" % img_path)
    photo = make_photo_band(Image.open(img_path), pw, ph, radius=34,
                            mode=item.get("image_fit", "blur_contain"),
                            focus=tuple(item.get("image_focus", (0.5, 0.5))))
    img.alpha_composite(photo, (px, py))

    # 상태 오버레이 글자는 사진 전체를 어둡게 하지 않고, 글자 뒤에만 부드러운 어두운 후광을 깐다.
    overlay = item.get("overlay")
    if overlay:
        osize = 100
        cx0, cy0 = px + pw / 2, py + ph / 2
        ow = draw.textlength(overlay, font=font(osize)) + 120
        halo = Image.new("RGBA", img.size, (0, 0, 0, 0))
        hd = ImageDraw.Draw(halo)
        hd.ellipse((cx0 - ow / 2, cy0 - 72, cx0 + ow / 2, cy0 + 72), fill=(10, 16, 26, 92))
        halo = halo.filter(ImageFilter.GaussianBlur(42))
        img.alpha_composite(halo)
    draw = ImageDraw.Draw(img, "RGBA")

    # 좌상단 출처 갈무리 표기
    src_txt = item.get("source_pill")
    if src_txt:
        ssize = 22
        tw = draw.textlength(src_txt, font=font(ssize))
        bx, by = px + 22, py + 20
        bw, bh = tw + 28, ssize * 1.38 + 16
        draw.rounded_rectangle((bx, by, bx + bw, by + bh), radius=bh / 2,
                               fill=(64, 72, 80, 170))
        draw_text(draw, (bx + bw / 2, by + bh / 2 - 1), src_txt, ssize, 700, WHITE, anchor="mm")

    # 상태 오버레이 글자 (부드러운 그림자 + 흰 글자)
    if overlay:
        osize = 100
        cx, cy = px + pw / 2, py + ph / 2
        sh_layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        shd = ImageDraw.Draw(sh_layer)
        shd.text((cx, cy + 6), overlay, font=font(osize), fill=(0, 0, 0, 170), anchor="mm",
                 stroke_width=stroke_for(osize, 900), stroke_fill=(0, 0, 0, 170))
        sh_layer = sh_layer.filter(ImageFilter.GaussianBlur(6))
        img.alpha_composite(sh_layer)
        draw = ImageDraw.Draw(img, "RGBA")
        draw_text(draw, (cx, cy), overlay, osize, 900, WHITE, anchor="mm")

    # 2) 번호·브랜드 배지
    badge_cy = 692
    cx = 56 + 30
    draw.ellipse((cx - 30, badge_cy - 30, cx + 30, badge_cy + 30), fill=DARK_BADGE)
    draw_text(draw, (cx, badge_cy - 1), str(item["num"]), 31, 900, WHITE, anchor="mm")
    draw_pill(draw, 128, badge_cy - 23, item["brand"], size=25, weight=900,
              bg=PINK_PILL, fg=WHITE, pad_x=20, pad_y=10)

    # 3) 헤드라인
    head_lines = item["headline"]
    hsize = 64
    while hsize > 46:
        widest = max(draw.textlength(t, font=font(hsize)) for t, _ in head_lines)
        if widest <= W - 56 * 2:
            break
        hsize -= 2
    hy = 738
    hlh = hsize * 1.24
    for i, (txt, kind) in enumerate(head_lines):
        color = PINK if kind == "pink" else INK
        draw_segments(draw, 56, hy + i * hlh, [(txt, color, False)], hsize, 900)
    head_bottom = hy + len(head_lines) * hlh

    # 4) 흰색 라운드 요약표
    card_x, card_w = 48, W - 96
    card_y = int(max(head_bottom + 22, 922))
    draw_table_card(img, draw, card_x, card_y, card_w, item["rows"])
    draw = ImageDraw.Draw(img, "RGBA")

    # 5) 각주 + 페이지 점
    draw_footnote(draw, item.get("footnote", ""), y=1278)
    draw_page_dots(img, active=slide_no, total=total)
    return img.convert("RGB")


# ---------------------------------------------------------------------------
# 슬라이드 6 — 저장용 요약 카드
# ---------------------------------------------------------------------------
def render_summary(pack) -> Image.Image:
    img = make_background()
    draw = ImageDraw.Draw(img, "RGBA")
    s = pack["summary"]

    # 핑크 알약 "저장해 두기"
    draw_pill(draw, 64, 76, s["badge"], size=27, weight=900, bg=PINK_PILL, fg=WHITE,
              pad_x=24, pad_y=12)

    # 타이틀 "날짜만 한눈에"
    tsize = 96
    max_w = W - 64 * 2
    while tsize > 60:
        widest = sum(draw.textlength(t, font=font(tsize)) for t, _ in s["title"])
        if widest <= max_w:
            break
        tsize -= 2
    ty = 158
    segs = [(txt, PINK if kind == "pink" else INK, False) for txt, kind in s["title"]]
    draw_segments(draw, 64, ty, segs, tsize, 900)

    # 타임라인 표
    x, w = 48, W - 96
    y = 316
    date_col = 274
    pad_x, pad_y = 40, 26
    date_size, desc_size = 33, 29
    line_h = desc_size * 1.36

    layouts = []
    for when, desc in s["rows"]:
        lines = wrap_rich(rich_to_chars(desc), draw, desc_size, w - pad_x * 2 - date_col)
        layouts.append((when, lines))
    heights = [max(96, len(l) * line_h + 36) for _, l in layouts]
    card_h = pad_y * 2 + sum(heights)

    soft_shadow(img, (x, y, x + w, y + card_h), radius=30, offset=(0, 12), blur=20, alpha=24)
    draw = ImageDraw.Draw(img, "RGBA")
    draw.rounded_rectangle((x, y, x + w, y + card_h), radius=30, fill=WHITE + (255,))

    cy = y + pad_y
    for idx, ((when, lines), row_h) in enumerate(zip(layouts, heights)):
        # 왼쪽 날짜 (폭에 맞게 자동 축소)
        ds = date_size
        while ds > 22 and draw.textlength(when, font=font(ds)) > date_col - 14:
            ds -= 1
        draw_text(draw, (x + pad_x, cy + row_h / 2 - ds * 0.02), when, ds, 900, INK, anchor="lm")
        content_h = len(lines) * line_h
        y_text = cy + (row_h - content_h) / 2 - desc_size * 0.02
        for li, chars in enumerate(lines):
            segs = [(t, INK, hl) for t, hl in parse_rich_from_chars(chars)]
            draw_segments(draw, x + pad_x + date_col, y_text + li * line_h, segs, desc_size, 500)
        if idx < len(layouts) - 1:
            ly = cy + row_h
            draw.line((x + pad_x, ly, x + w - pad_x, ly), fill=CARD_LINE, width=2)
        cy += row_h

    draw_footnote(draw, s.get("footnote", ""), y=1278)
    draw_page_dots(img, active=6)
    return img.convert("RGB")


# ---------------------------------------------------------------------------
# 팩트 검증
# ---------------------------------------------------------------------------
def validate_pack(pack, data_path: pathlib.Path = DATA_PATH):
    data = json.loads(data_path.read_text(encoding="utf-8"))
    by_id = {it["id"]: it for it in data.get("items", [])}
    pack_date = date_cls.fromisoformat(pack["date"])
    report, errors = [], []

    # 요일 표기 검증 (예: 12/16 (수))
    weekdays = ["월", "화", "수", "목", "금", "토", "일"]
    blob = json.dumps(pack, ensure_ascii=False)
    for m in re.finditer(r"(\d{1,2})/(\d{1,2})\s*\(([월화수목금토일])\)", blob):
        mm, dd, wd = int(m.group(1)), int(m.group(2)), m.group(3)
        try:
            real = date_cls(pack_date.year, mm, dd)
        except ValueError:
            errors.append("잘못된 날짜: %s/%s" % (mm, dd))
            continue
        if weekdays[real.weekday()] != wd:
            errors.append("요일 불일치: %s/%s 는 %s요일인데 (%s)로 표기됨"
                          % (mm, dd, weekdays[real.weekday()], wd))

    for item in pack.get("items", []):
        ids = item.get("source_item_ids", [])
        if not ids:
            errors.append("아이템 %s: source_item_ids 없음" % item.get("num"))
            continue
        missing = [sid for sid in ids if sid not in by_id]
        if missing:
            errors.append("아이템 %s: data.json에 없는 id %s" % (item.get("num"), missing))
            continue
        pool = "\n".join(json.dumps(by_id[sid], ensure_ascii=False) for sid in ids)
        for tok in item.get("verify_tokens", []):
            if tok not in pool:
                errors.append("아이템 %s: 팩트 토큰 %r 가 원본 데이터에 없음" % (item.get("num"), tok))
        img_path = (ROOT / str(item["image"]).lstrip("./")).resolve()
        if not img_path.exists():
            errors.append("아이템 %s: 이미지 없음 %s" % (item.get("num"), img_path))
        report.append({"num": item.get("num"), "ids": ids,
                       "tokens_checked": len(item.get("verify_tokens", [])),
                       "image": str(img_path.relative_to(ROOT))})
    return {"ok": not errors, "errors": errors, "items": report}


# ---------------------------------------------------------------------------
# HTML 미리보기 (템플릿이 있으면 채워서, 없으면 간단히 생성)
# ---------------------------------------------------------------------------
def write_preview_html(out_dir: pathlib.Path, pack, files):
    slides = []
    for i, (f, cap) in enumerate(zip(files, ["표지", "본문 1", "본문 2", "본문 3", "본문 4", "저장 요약"]), 1):
        slides.append(
            '<figure class="slide"><img src="%s" width="540" height="675" alt="%s %d">'
            '<figcaption>%d · %s</figcaption></figure>' % (f, pack["title"], i, i, cap)
        )
    if TEMPLATE_PATH.exists():
        tpl = TEMPLATE_PATH.read_text(encoding="utf-8")
    else:
        tpl = ("<!doctype html><html lang=\"ko\"><head><meta charset=\"utf-8\"><title>{{TITLE}}</title></head>"
               "<body><h1>{{TITLE}}</h1><p class=\"meta\">{{SUBTITLE}} · {{COUNT}}장 · {{DATE}} 기준</p>"
               "<div class=\"grid\">{{SLIDES}}</div><h2>캡션</h2><pre>{{CAPTION}}</pre></body></html>")
    html = (tpl.replace("{{TITLE}}", pack["title"])
               .replace("{{SUBTITLE}}", pack.get("subtitle", ""))
               .replace("{{COUNT}}", str(len(files)))
               .replace("{{DATE}}", pack["date"])
               .replace("{{SLIDES}}", "\n".join(slides))
               .replace("{{CAPTION}}", pack["caption"].replace("<", "&lt;")))
    (out_dir / "preview.html").write_text(html, encoding="utf-8")


# ---------------------------------------------------------------------------
# 메인
# ---------------------------------------------------------------------------
def render_pack(pack, out_base: pathlib.Path, quality_note: str = ""):
    out_dir = out_base / pack["date"] / pack["id"]
    out_dir.mkdir(parents=True, exist_ok=True)

    slides = [render_cover(pack)]
    for idx, item in enumerate(pack["items"], start=2):
        slides.append(render_item(pack, item, slide_no=idx))
    slides.append(render_summary(pack))

    files = []
    for i, img in enumerate(slides, start=1):
        name = "%d.png" % i
        img.save(out_dir / name, "PNG", optimize=True)
        files.append(name)

    caption = pack["caption"].strip() + "\n"
    (out_dir / "caption.txt").write_text(caption, encoding="utf-8")
    (out_dir / ("%s.caption.txt" % pack["id"])).write_text(caption, encoding="utf-8")

    meta = {
        "id": pack["id"],
        "date": pack["date"],
        "type": pack.get("type", "saved-roundup"),
        "title": pack["title"],
        "subtitle": pack.get("subtitle", ""),
        "handle": pack.get("handle", "@todaykitty.kr"),
        "hub": pack.get("hub", "https://todaykitty.kr"),
        "slides": len(files),
        "size": [W, H],
        "format": "PNG",
        "files": files,
        "caption_file": "%s.caption.txt" % pack["id"],
        "source_items": [sid for it in pack["items"] for sid in it.get("source_item_ids", [])],
        "verified_facts": [
            {
                "num": it["num"],
                "brand": it["brand"],
                "headline": " ".join(t for t, _ in it["headline"]),
                "source_item_ids": it.get("source_item_ids", []),
                "rows": [[label, re.sub(r"\[\[(.*?)\]\]", r"\1", value)] for label, value in it["rows"]],
            }
            for it in pack["items"]
        ],
        "summary_rows": [[a, re.sub(r"\[\[(.*?)\]\]", r"\1", b)] for a, b in pack["summary"]["rows"]],
        "reference": pack.get("reference", ""),
        "status": "draft-preview",
        "publish_note": "인스타그램 직접 발행 안 함 — 검수용 시안·초편(발행 대기실 업로드 전 단계)",
        "generated_at": datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S"),
        "generator": "tools/render_saved_cards.py",
        "caption": caption.strip(),
    }
    if quality_note:
        meta["note"] = quality_note
    (out_dir / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    (out_dir / ("%s.meta.json" % pack["id"])).write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

    write_preview_html(out_dir, pack, files)
    return out_dir, meta


def main(argv=None):
    ap = argparse.ArgumentParser(description="오늘의키티 저장형 카드뉴스 PNG 렌더러 (1080×1350)")
    ap.add_argument("--pack", required=True, help="카드뉴스 팩 JSON 경로")
    ap.add_argument("--out", default=str(ROOT / "assets" / "cards"), help="출력 기준 폴더")
    ap.add_argument("--verify-only", action="store_true", help="팩트 검증만 하고 렌더하지 않음")
    ap.add_argument("--json", action="store_true", help="결과를 JSON 한 줄로 출력")
    args = ap.parse_args(argv)

    pack_path = pathlib.Path(args.pack)
    if not pack_path.is_absolute():
        pack_path = (pathlib.Path.cwd() / pack_path).resolve()
    pack = json.loads(pack_path.read_text(encoding="utf-8"))

    check = validate_pack(pack)
    if not check["ok"]:
        print("[x] 팩트 검증 실패:", json.dumps(check["errors"], ensure_ascii=False, indent=1))
        return 1
    if args.verify_only:
        print(json.dumps(check, ensure_ascii=False, indent=1))
        return 0

    out_dir, meta = render_pack(pack, pathlib.Path(args.out))
    result = {"ok": True, "dir": str(out_dir), "slides": meta["slides"],
              "files": [str(out_dir / f) for f in meta["files"]],
              "fact_check": check}
    if args.json:
        print(json.dumps(result, ensure_ascii=False))
    else:
        print("=" * 74)
        print("저장형 카드뉴스 렌더 · %s · %s" % (pack["id"], pack["title"]))
        print("=" * 74)
        for f in meta["files"]:
            p = out_dir / f
            print("%-8s %6.1f KB  %s" % (f, p.stat().st_size / 1024, out_dir))
        print("캡션: %s (%d자)" % (out_dir / "caption.txt", len(pack["caption"])))
        print("메타: %s" % (out_dir / "meta.json"))
        print("팩트 검증: 통과 (%d건)" % len(check["items"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
