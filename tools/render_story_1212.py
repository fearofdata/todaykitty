#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12/12 비상품(밈·글로벌 화제) 카드뉴스 2편 렌더러.

- pack-1212-rebel-kitty-meme  : 샤오홍슈에서 시작된 '반항아 키티' AI 밈 해설 (7장)
- pack-1212-9090girl-tan-kitty: 9090girl X 헬로키티 2차 콜라보 13종 (8장)

디자인은 render_cards.py 의 밀크 화이트 테마·A안 리본 로고·푸터 규격을 그대로 쓴다.
상품 팩과 달리 표지·타임라인·비교·가격표처럼 글 중심 장이 많아, 슬라이드를
데이터로 정의하고 레이아웃만 새로 그린다.

실행
    python3 tools/render_story_1212.py                # 2편 모두
    python3 tools/render_story_1212.py --only 9090girl
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

from PIL import Image, ImageDraw

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import render_cards as rc  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parents[1]
OUT_BASE = HERE / "assets" / "cards"
TZ = ZoneInfo("Asia/Seoul")
DATE = "2026-12-12"
ACCENT = rc.hex_rgb("#E6004C")
PAL = rc.PAL["milk"]
STATE: dict = {"images": {}, "handle": "@todaykitty.kr", "theme": "milk"}

WHITE = (255, 255, 255, 252)


# ---------------------------------------------------------------------------
# 공통 조각
# ---------------------------------------------------------------------------
def brand(draw, img):
    rc.draw_brand(img, draw, PAL, ACCENT, "오늘의키티", "@todaykitty.kr")
    return ImageDraw.Draw(img, "RGBA")


def badge(draw, text, y=150):
    if not text:
        return
    rc.pill(draw, text, rc.W - rc.PAD, y, size=24, weight=900, fill=ACCENT,
            color=(255, 255, 255), align="right")


def headline(draw, text, y=205, size=78, max_lines=2, min_size=50, weight=900):
    lines, sz = rc.fit_multiline(draw, text, rc.W - rc.PAD * 2, max_lines, size, min_size, weight)
    return rc.draw_lines(draw, lines, rc.PAD, y, sz * 1.14, PAL["ink"], sz, weight, "left"), sz


def subline(draw, text, y, size=30, color=None, max_lines=2):
    if not text:
        return y
    lines, sz = rc.fit_text(draw, text, rc.W - rc.PAD * 2, max_lines, size, 20, 500)
    return rc.draw_lines(draw, lines, rc.PAD, y, sz * 1.38, color or PAL["sub"], sz, 500, "left")


def paste_contain(img, photo, box, radius=18):
    """사진을 비율 그대로 상자 안에 붙인다(그림자·이중 테두리 없이)."""
    rgb = photo.convert("RGBA") if photo.mode != "RGBA" else photo
    x1, y1, x2, y2 = [int(v) for v in box]
    bw, bh = x2 - x1, y2 - y1
    ratio = min(bw / rgb.width, bh / rgb.height)
    w, h = max(1, int(rgb.width * ratio)), max(1, int(rgb.height * ratio))
    ph = rgb.resize((w, h), Image.LANCZOS)
    left = x1 + (bw - w) // 2
    top = y1 + (bh - h) // 2
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1],
                                           radius=max(1, min(radius, w // 2, h // 2)), fill=255)
    base = img.crop((left, top, left + w, top + h)).convert("RGBA")
    img.paste(Image.alpha_composite(base, ph).convert("RGB"), (left, top), mask)


def paste_cover(img, photo, box, radius=18, focus=0.5):
    """사진을 상자에 꽉 채운다(넘치는 부분은 가운데 기준으로 자름)."""
    rgb = photo.convert("RGBA") if photo.mode != "RGBA" else photo
    x1, y1, x2, y2 = [int(v) for v in box]
    bw, bh = x2 - x1, y2 - y1
    ratio = max(bw / rgb.width, bh / rgb.height)
    ph = rgb.resize((max(1, int(rgb.width * ratio)), max(1, int(rgb.height * ratio))), Image.LANCZOS)
    left = int((ph.width - bw) * focus)
    top = int((ph.height - bh) * 0.5)
    ph = ph.crop((left, top, left + bw, top + bh))
    mask = Image.new("L", (bw, bh), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, bw - 1, bh - 1], radius=max(1, min(radius, bw // 2, bh // 2)), fill=255)
    base = img.crop((x1, y1, x2, y2)).convert("RGBA")
    img.paste(Image.alpha_composite(base, ph).convert("RGB"), (x1, y1), mask)


def photo_panel(img, draw, path, box, radius=26, inset=16, fill=WHITE, fit="contain"):
    """사진을 흰 매트 위에 비율 그대로 넣는다(상품컷이 잘리지 않게)."""
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=PAL["line"], width=2)
    photo = rc.load_photo(STATE, path)
    x1, y1, x2, y2 = box
    inner = (x1 + inset, y1 + inset, x2 - inset, y2 - inset)
    if photo is None:
        draw.text(((x1 + x2) / 2, (y1 + y2) / 2), "이미지 준비 중",
                  font=rc.get_fonts().get(26, 700), fill=PAL["muted"], anchor="mm")
        return
    if fit == "cover":
        paste_cover(img, photo, inner, radius=max(8, radius - 8))
    else:
        paste_contain(img, photo, inner, radius=max(8, radius - 8))


def bullet_list(draw, items, top, bottom=1150, size=31, gap_min=26, fill=False):
    items = [x for x in items if x]
    n = max(len(items), 1)
    prepared = []
    for text in items:
        lines, sz = rc.fit_multiline(draw, text, rc.W - rc.PAD * 2 - 56, 3, size, 23, 600)
        prepared.append((lines, sz, len(lines) * sz * 1.42))
    total = sum(p[2] for p in prepared)
    gap = max(gap_min, min(150 if fill else 56, (bottom - top - total) / max(n - 1, 1))) if n > 1 else 0
    y = top
    for lines, sz, h in prepared:
        draw.rounded_rectangle([rc.PAD, y + 12, rc.PAD + 20, y + 32], radius=6, fill=rc.rgba(ACCENT, 0.16),
                               outline=rc.rgba(ACCENT, 0.5), width=2)
        rc.draw_lines(draw, lines, rc.PAD + 44, y, sz * 1.42, PAL["ink"], sz, 600, "left")
        y += h + gap
    return y


def footer(img, draw, page, total, source):
    draw = ImageDraw.Draw(img, "RGBA")
    rc.draw_footer(draw, PAL, {}, page, total, source=source)


# ---------------------------------------------------------------------------
# 레이아웃
# ---------------------------------------------------------------------------
def lay_cover(img, draw, s):
    badge(draw, s.get("tag"))
    y, _ = headline(draw, s["title"], 196, 84, 2, 54)
    y = subline(draw, s.get("subtitle"), y + 16, 30)
    left = s.get("bottom_left") or ""
    right = s.get("bottom_right") or ""
    if s.get("frame"):
        # 표지에 보도 화면 캡처를 그대로 앉힌다 — 매체·날짜·주소가 함께 보이게.
        top = int(max(y + 26, 452))
        ch = clipping_h(s.get("photo"))
        clipping(img, draw, s.get("photo"), (rc.PAD, top, rc.W - rc.PAD, top + ch),
                 source=s.get("source"), url=s.get("url"))
        draw = ImageDraw.Draw(img, "RGBA")
        cap = s.get("caption") or ""
        if cap:
            c_lines, c_size = rc.fit_text(draw, cap, rc.W - rc.PAD * 2, 1, 27, 20, 800)
            draw.text((rc.PAD, top + ch + 20), c_lines[0], font=rc.get_fonts().get(c_size, 800),
                      fill=ACCENT, anchor="la",
                      stroke_width=rc.Fonts.stroke_for(c_size, 800), stroke_fill=ACCENT)
        return
    top = int(max(y + 24, 470))
    box = (rc.PAD, top, rc.W - rc.PAD, 1128)
    photo_panel(img, draw, s.get("photo"), box, radius=28, inset=14, fill=(255, 246, 249, 255),
                fit=s.get("fit") or "cover")
    draw = ImageDraw.Draw(img, "RGBA")
    if left:
        size = 44 if len(left) <= 16 else 36
        draw.text((rc.PAD, 1172), left, font=rc.get_fonts().get(size, 900), fill=ACCENT, anchor="la",
                  stroke_width=rc.Fonts.stroke_for(size, 900), stroke_fill=ACCENT)
    if right:
        max_w = 520 if left else rc.W - rc.PAD * 2
        txt = rc.ellipsize(draw, right, max_w, 22, 600)
        draw.text((rc.W - rc.PAD, 1188), txt, font=rc.get_fonts().get(22, 600), fill=PAL["muted"], anchor="ra")


def credit_tag(draw, text, box):
    """사진 패널 오른쪽 아래에 붙이는 작은 출처 라벨."""
    if not text:
        return
    size = 18
    w = rc.text_width(draw, text, size, 600)
    x2 = box[2] - 14
    y2 = box[3] - 14
    draw.rounded_rectangle([x2 - w - 26, y2 - 30, x2, y2], radius=15, fill=(255, 255, 255, 236))
    draw.text((x2 - 13, y2 - 15), text, font=rc.get_fonts().get(size, 600), fill=PAL["muted"], anchor="rm")


def photo_row(img, draw, items, top, height, gap=16, inset=12, radius=22, credit=""):
    """같은 높이의 사진 패널을 한 줄로 붙인다. 돌려주는 값은 줄의 아래쪽 y."""
    items = [x for x in (items or []) if x]
    n = max(len(items), 1)
    w = int((rc.W - rc.PAD * 2 - gap * (n - 1)) / n)
    for i, item in enumerate(items[:n]):
        x1 = rc.PAD + i * (w + gap)
        box = (x1, top, x1 + w, top + height)
        photo_panel(img, draw, item.get("path"), box, radius=radius, inset=inset, fill=WHITE,
                    fit=item.get("fit") or "contain")
        draw = ImageDraw.Draw(img, "RGBA")
        credit_tag(draw, item.get("credit") or credit, box)
    return top + height


def clipping(img, draw, path, box, source="", url=""):
    """보도 기사 화면 캡처를 브라우저 창 모양 액자에 넣는다.

    창 위에 점 3개 + 주소, 오른쪽에 매체·날짜를 적어 '캡처'라는 점이 한눈에 보이게 한다.
    돌려주는 값은 실제로 그림이 들어간 아래쪽 y 좌표.
    """
    photo = rc.load_photo(STATE, path)
    x1, y1, x2, y2 = [int(v) for v in box]
    bar_h = 48
    draw.rounded_rectangle([x1, y1, x2, y2], radius=22, fill=(255, 255, 255, 255),
                           outline=PAL["line"], width=2)
    for i, col in enumerate((rc.rgba(ACCENT, 0.85), (30, 20, 25, 46), (30, 20, 25, 46))):
        cx = x1 + 24 + i * 18
        draw.ellipse([cx - 5, y1 + 24 - 5, cx + 5, y1 + 24 + 5], fill=col)
    if url:
        u_lines, u_size = rc.fit_text(draw, url, (x2 - x1) - 300, 1, 18, 14, 500)
        draw.text((x1 + 76, y1 + 24), u_lines[0], font=rc.get_fonts().get(u_size, 500),
                  fill=PAL["muted"], anchor="lm")
    if source:
        s_size = 18
        src = rc.ellipsize(draw, source, 250, s_size, 700)
        draw.text((x2 - 18, y1 + 24), src, font=rc.get_fonts().get(s_size, 700), fill=ACCENT, anchor="rm")
    draw.line([(x1 + 1, y1 + bar_h), (x2 - 1, y1 + bar_h)], fill=PAL["line"], width=1)
    inner = (x1 + 16, y1 + bar_h + 14, x2 - 16, y2 - 16)
    if photo is None:
        draw.text(((x1 + x2) / 2, (y1 + y2) / 2), "이미지 준비 중",
                  font=rc.get_fonts().get(26, 700), fill=PAL["muted"], anchor="mm")
        return y2
    iw, ih = inner[2] - inner[0], inner[3] - inner[1]
    ratio = min(iw / photo.width, ih / photo.height)
    w, h = max(1, int(photo.width * ratio)), max(1, int(photo.height * ratio))
    px = inner[0] + (iw - w) // 2
    py = inner[1] + (ih - h) // 2
    img.paste(photo.convert("RGB").resize((w, h), Image.LANCZOS), (px, py))
    draw.rectangle([px, py, px + w - 1, py + h - 1], outline=PAL["line"], width=1)
    return py + h


def clipping_h(photo_path, inner_w=None):
    """캡처 액자의 높이를 이미지 비율에서 계산한다."""
    inner_w = inner_w or (rc.W - rc.PAD * 2 - 32)
    photo = rc.load_photo(STATE, photo_path)
    if photo is None:
        return 48 + 30 + 200
    return int(48 + 14 + inner_w * photo.height / photo.width + 16)


def lay_capture(img, draw, s):
    """보도 캡처 + 해설 목록."""
    y, _ = headline(draw, s["title"], 200, 62, 2, 44)
    ch = clipping_h(s.get("photo"))
    top = int(max(y + 34, 372))
    bottom = top + ch
    clipping(img, draw, s.get("photo"), (rc.PAD, top, rc.W - rc.PAD, bottom),
             source=s.get("source"), url=s.get("url"))
    draw = ImageDraw.Draw(img, "RGBA")
    note = s.get("caption") or ""
    ny = bottom + 22
    if note:
        n_lines, n_size = rc.fit_text(draw, note, rc.W - rc.PAD * 2, 1, 22, 18, 600)
        draw.text((rc.PAD, ny), n_lines[0], font=rc.get_fonts().get(n_size, 600), fill=PAL["muted"], anchor="la")
        ny += n_size * 1.6
    bullet_list(draw, s.get("bullets") or [], ny + 14, 1180, size=26, gap_min=12)


def lay_photo(img, draw, s):
    y, _ = headline(draw, s["title"], 200, 64, 2, 44)
    top = int(max(y + 18, 380))
    box = (rc.PAD, top, rc.W - rc.PAD, 900)
    photo_panel(img, draw, s.get("photo"), box, fit=s.get("fit") or "cover")
    draw = ImageDraw.Draw(img, "RGBA")
    credit_tag(draw, s.get("credit") or "", box)
    name = s.get("name") or ""
    ny = 918
    if name:
        n_lines, n_size = rc.fit_text(draw, name, rc.W - rc.PAD * 2, 1, 42, 28, 900)
        draw.text((rc.PAD, ny), n_lines[0], font=rc.get_fonts().get(n_size, 900), fill=PAL["ink"], anchor="la",
                  stroke_width=rc.Fonts.stroke_for(n_size, 900), stroke_fill=PAL["ink"])
        ny += n_size * 1.25
    bullet_list(draw, s.get("bullets") or [], ny + 18, 1178, size=26, gap_min=14)


def lay_duo(img, draw, s):
    y, _ = headline(draw, s["title"], 200, 64, 2, 44)
    top = int(max(y + 18, 372))
    gap = 18
    w = (rc.W - rc.PAD * 2 - gap) // 2
    box_bottom = 862
    for i, item in enumerate((s.get("photos") or [])[:2]):
        x1 = rc.PAD + i * (w + gap)
        box = (x1, top, x1 + w, box_bottom)
        photo_panel(img, draw, item.get("path"), box, radius=24, inset=12, fit=item.get("fit") or "contain")
        draw = ImageDraw.Draw(img, "RGBA")
        label = item.get("label") or ""
        price = item.get("price") or ""
        if label:
            l_lines, l_size = rc.fit_text(draw, label, w - 10, 2, 27, 19, 800)
            ly = box_bottom + 16
            for line in l_lines:
                draw.text((x1, ly), line, font=rc.get_fonts().get(l_size, 800), fill=PAL["ink"], anchor="la",
                          stroke_width=rc.Fonts.stroke_for(l_size, 800), stroke_fill=PAL["ink"])
                ly += l_size * 1.24
        else:
            ly = box_bottom + 16
        if price:
            draw.text((x1, ly + 2), price, font=rc.get_fonts().get(26, 900), fill=ACCENT, anchor="la",
                      stroke_width=rc.Fonts.stroke_for(26, 900), stroke_fill=ACCENT)
            ly += 34
        if i == 0:
            first_label_bottom = ly
    bullet_list(draw, s.get("bullets") or [], max(first_label_bottom + 18, 1000), 1175, size=27, gap_min=14)


def lay_memes(img, draw, s):
    """실제로 퍼진 밈 짤 세 장 + 해설 목록."""
    y, _ = headline(draw, s["title"], 196, 66, 2, 46)
    top = int(max(y + 26, 372))
    h = int(s.get("photo_h") or 320)
    bottom = photo_row(img, draw, s.get("photos") or [], top, h, credit=s.get("credit") or "")
    draw = ImageDraw.Draw(img, "RGBA")
    note = s.get("photo_note") or ""
    ny = bottom + 16
    if note:
        n_lines, n_size = rc.fit_text(draw, note, rc.W - rc.PAD * 2, 1, 21, 17, 600)
        draw.text((rc.PAD, ny), n_lines[0], font=rc.get_fonts().get(n_size, 600), fill=PAL["muted"], anchor="la")
        ny += int(n_size * 1.6)
    bullet_list(draw, s.get("bullets") or [], ny + 20, 1178, size=26, gap_min=10)


def lay_bullets(img, draw, s):
    y, _ = headline(draw, s["title"], 200, 66, 2, 46)
    lead = s.get("lead")
    if lead:
        y = subline(draw, lead, y + 10, 29)
    bullet_list(draw, s.get("items") or [], int(max(y + 52, 430)), 1140, size=31)


def lay_timeline(img, draw, s):
    y, _ = headline(draw, s["title"], 200, 64, 2, 44)
    rows = s.get("rows") or []
    photos = s.get("photos") or []
    top = int(max(y + 52, 424))
    bottom = 1150
    if photos:
        bottom = 1226
        top = int(max(y + 34, 340))
        top = photo_row(img, draw, photos, top, int(s.get("photo_h") or 290),
                        credit=s.get("credit") or "") + 12
        draw = ImageDraw.Draw(img, "RGBA")
        note = s.get("photo_note") or ""
        if note:
            n_lines, n_size = rc.fit_text(draw, note, rc.W - rc.PAD * 2, 1, 21, 17, 600)
            draw.text((rc.PAD, top), n_lines[0], font=rc.get_fonts().get(n_size, 600), fill=PAL["muted"], anchor="la")
            top += int(n_size * 1.6)
    gap = 12
    row_h = min(134, int((bottom - top - gap * (len(rows) - 1)) / max(len(rows), 1)))
    col_w = 200
    text_w = rc.W - rc.PAD * 2 - col_w - 40
    size = 26 if row_h >= 104 else (24 if row_h >= 90 else 22)
    for i, row in enumerate(rows):
        ry = top + i * (row_h + gap)
        draw.rounded_rectangle([rc.PAD, ry, rc.W - rc.PAD, ry + row_h], radius=18,
                               fill=(255, 255, 255, 246), outline=PAL["line"], width=2)
        date = row.get("date", "")
        d_lines, d_size = rc.fit_text(draw, date, col_w - 8, 2, 21, 17, 800)
        block_h = len(d_lines) * d_size * 1.3
        rc.draw_lines(draw, d_lines, rc.PAD + 22, ry + row_h / 2 - block_h / 2 + d_size * 0.1,
                      d_size * 1.3, ACCENT, d_size, 800, "left")
        lines, sz = rc.fit_multiline(draw, row.get("text", ""), text_w, 3, size, 18, 500)
        t_h = len(lines) * sz * 1.42
        rc.draw_lines(draw, lines, rc.PAD + col_w + 26, ry + row_h / 2 - t_h / 2 + sz * 0.08,
                      sz * 1.42, PAL["ink"], sz, 500, "left")


def lay_compare(img, draw, s):
    y, _ = headline(draw, s["title"], 200, 64, 2, 44)
    cols = [s.get("left") or {}, s.get("right") or {}]
    has_photo = any(col.get("photo") for col in cols)
    top = int(max(y + 44, 340 if has_photo else 420))
    box_h = int(s.get("box_h") or (690 if has_photo else (640 if s.get("summary") else 700)))
    photo_h = int(s.get("photo_h") or 250)
    gap = 18
    w = (rc.W - rc.PAD * 2 - gap) // 2
    for i, col in enumerate(cols):
        x1 = rc.PAD + i * (w + gap)
        accent_col = ACCENT if i == 0 else (120, 110, 118)
        draw.rounded_rectangle([x1, top, x1 + w, top + box_h], radius=24, fill=(255, 255, 255, 248),
                               outline=PAL["line"], width=2)
        offset = 0
        if col.get("photo"):
            box = (x1 + 18, top + 18, x1 + w - 18, top + 18 + photo_h)
            photo_panel(img, draw, col["photo"], box, radius=18, inset=10, fill=(255, 255, 255, 255),
                        fit=col.get("fit") or "contain")
            draw = ImageDraw.Draw(img, "RGBA")
            credit_tag(draw, col.get("credit") or s.get("credit") or "", box)
            offset = photo_h + 18
        head = col.get("head") or ""
        head_y = top + 26 + offset
        if head:
            rc.pill(draw, head, x1 + 24, head_y, size=23, weight=900,
                    fill=rc.rgba(accent_col, 0.10), stroke=rc.rgba(accent_col, 0.45), color=accent_col)
        items = [x for x in (col.get("items") or []) if x][:4]
        prepared = []
        for text in items:
            lines, sz = rc.fit_multiline(draw, text, w - 96, 3, 28, 22, 600)
            prepared.append((lines, sz, len(lines) * sz * 1.44))
        total = sum(x[2] for x in prepared)
        area_top, area_bottom = head_y + 84, top + box_h - 32
        step = (area_bottom - area_top - total) / max(len(prepared) - 1, 1)
        iy = area_top
        for lines, sz, h in prepared:
            draw.ellipse([x1 + 30, iy + 14, x1 + 38, iy + 22], fill=rc.rgba(accent_col, 0.7))
            rc.draw_lines(draw, lines, x1 + 52, iy, sz * 1.44, PAL["ink"], sz, 600, "left")
            iy += h + step
    summary = s.get("summary")
    if summary:
        sy = top + box_h + 26
        lines, sz = rc.fit_multiline(draw, summary, rc.W - rc.PAD * 2 - 64, 3, 29, 22, 600)
        h = len(lines) * sz * 1.46 + 52
        draw.rounded_rectangle([rc.PAD, sy, rc.W - rc.PAD, sy + h], radius=18, fill=rc.rgba(ACCENT, 0.06))
        draw.rounded_rectangle([rc.PAD, sy, rc.PAD + 6, sy + h], radius=3, fill=ACCENT)
        rc.draw_lines(draw, lines, rc.PAD + 32, sy + 26, sz * 1.46, PAL["sub"], sz, 600, "left")


def lay_table(img, draw, s):
    y, _ = headline(draw, s["title"], 200, 62, 2, 44)
    note = s.get("note")
    if note:
        n_lines, n_size = rc.fit_text(draw, note, 900, 1, 23, 18, 500)
        draw.text((rc.PAD, y + 14), n_lines[0], font=rc.get_fonts().get(n_size, 500), fill=PAL["muted"], anchor="la")
        y += 44
    rows = s.get("rows") or []
    top = int(max(y + 34, 380))
    bottom = 1200
    row_h = min(60, int((bottom - top) / max(len(rows), 1)))
    size = 24 if row_h >= 52 else 21
    for i, (name, price) in enumerate(rows):
        ry = top + i * row_h
        if i % 2 == 1:
            draw.rounded_rectangle([rc.PAD - 8, ry + 3, rc.W - rc.PAD + 8, ry + row_h - 3], radius=10,
                                   fill=rc.rgba(ACCENT, 0.045))
        nm = rc.ellipsize(draw, name, 620, size, 600)
        draw.text((rc.PAD, ry + row_h / 2 - 1), nm, font=rc.get_fonts().get(size, 600), fill=PAL["ink"], anchor="lm")
        draw.text((rc.W - rc.PAD, ry + row_h / 2 - 1), price, font=rc.get_fonts().get(size, 900), fill=ACCENT,
                  anchor="rm", stroke_width=rc.Fonts.stroke_for(size, 900), stroke_fill=ACCENT)
        if i < len(rows) - 1:
            draw.line([(rc.PAD, ry + row_h - 1), (rc.W - rc.PAD, ry + row_h - 1)], fill=PAL["line"], width=1)


def lay_closing(img, draw, s):
    if s.get("rows"):
        item = {"closing": s["closing"], "title": s["title"], "id": "closing"}
        slide = {"layout": "closing", "items": s.get("rows") or []}
        rc.draw_slide_closing(img, draw, item, slide, PAL, ACCENT, STATE)
        return
    closing = s["closing"]
    lines, size = rc.fit_multiline(draw, closing.get("title") or s["title"], rc.W - rc.PAD * 2, 2, 66, 42, 900)
    y = rc.draw_lines(draw, lines, rc.PAD, 166, size * 1.16, PAL["ink"], size, 900, "left")
    quote = s.get("quote")
    if quote:
        q_lines, q_size = rc.fit_multiline(draw, quote, rc.W - rc.PAD * 2 - 64, 4, 42, 28, 700)
        q_h = len(q_lines) * q_size * 1.46 + 64
        qy = y + 54
        draw.rounded_rectangle([rc.PAD, qy, rc.W - rc.PAD, qy + q_h], radius=22, fill=rc.rgba(ACCENT, 0.055))
        draw.rounded_rectangle([rc.PAD, qy, rc.PAD + 6, qy + q_h], radius=3, fill=ACCENT)
        rc.draw_lines(draw, q_lines, rc.PAD + 34, qy + 32, q_size * 1.46, PAL["ink"], q_size, 700, "left")
    card_top = 704
    card_h = 236
    draw.rounded_rectangle([rc.PAD, card_top, rc.W - rc.PAD, card_top + card_h], radius=24,
                           fill=(255, 255, 255, 248), outline=PAL["line"], width=2)
    draw.text((rc.PAD + 32, card_top + 30), "프로필 링크", font=rc.get_fonts().get(20, 800), fill=ACCENT,
              stroke_width=rc.Fonts.stroke_for(20, 800), stroke_fill=ACCENT)
    draw.text((rc.PAD + 32, card_top + 62), "todaykitty.kr", font=rc.get_fonts().get(40, 900),
              fill=PAL["ink"], stroke_width=rc.Fonts.stroke_for(40, 900), stroke_fill=PAL["ink"])
    ly = card_top + 126
    for line in (closing.get("page_lines") or [])[:3]:
        draw.ellipse([rc.PAD + 36, ly + 9, rc.PAD + 42, ly + 15], fill=rc.rgba(ACCENT, 0.65))
        draw.text((rc.PAD + 52, ly), line, font=rc.get_fonts().get(24, 500), fill=PAL["sub"], anchor="la")
        ly += 34
    cta = closing.get("cta") or "댓글에 [키티] 남기면 링크 DM"
    tw = rc.text_width(draw, cta, 30, 900)
    cta_h = 74
    cta_y = card_top + card_h + 40
    left = (rc.W - (tw + 76)) / 2
    draw.rounded_rectangle([left, cta_y, left + tw + 76, cta_y + cta_h], radius=cta_h / 2,
                           fill=rc.rgba(ACCENT, 0.09), outline=rc.rgba(ACCENT, 0.55), width=2)
    draw.text((rc.W / 2, cta_y + cta_h / 2 + 1), cta, font=rc.get_fonts().get(30, 900), fill=ACCENT, anchor="mm",
              stroke_width=rc.Fonts.stroke_for(30, 900), stroke_fill=ACCENT)
    draw.text((rc.W / 2, cta_y + cta_h + 38), "@todaykitty.kr · todaykitty.kr",
              font=rc.get_fonts().get(25, 600), fill=PAL["muted"], anchor="mm")


def lay_closing_photos(img, draw, s):
    """마무리 장 — 굿즈 사진 줄 + 한 줄 인용 + 프로필 링크 카드."""
    closing = s.get("closing") or {}
    lines, size = rc.fit_multiline(draw, s.get("title") or "", rc.W - rc.PAD * 2, 2, 64, 40, 900)
    y = rc.draw_lines(draw, lines, rc.PAD, 158, size * 1.16, PAL["ink"], size, 900, "left")
    top = int(max(y + 26, 336))
    cy = photo_row(img, draw, s.get("photos") or [], top, int(s.get("photo_h") or 280),
                   credit=s.get("credit") or "") + 14
    draw = ImageDraw.Draw(img, "RGBA")
    note = s.get("photo_note") or ""
    if note:
        n_lines, n_size = rc.fit_text(draw, note, rc.W - rc.PAD * 2, 1, 21, 17, 600)
        draw.text((rc.PAD, cy), n_lines[0], font=rc.get_fonts().get(n_size, 600), fill=PAL["muted"], anchor="la")
        cy += int(n_size * 1.6)
    quote = s.get("quote")
    if quote:
        q_lines, q_size = rc.fit_multiline(draw, quote, rc.W - rc.PAD * 2 - 64, 3, 40, 26, 700)
        q_h = len(q_lines) * q_size * 1.46 + 60
        qy = int(cy + 14)
        draw.rounded_rectangle([rc.PAD, qy, rc.W - rc.PAD, qy + q_h], radius=20, fill=rc.rgba(ACCENT, 0.055))
        draw.rounded_rectangle([rc.PAD, qy, rc.PAD + 6, qy + q_h], radius=3, fill=ACCENT)
        rc.draw_lines(draw, q_lines, rc.PAD + 32, qy + 30, q_size * 1.46, PAL["ink"], q_size, 700, "left")
        cy = qy + q_h
    card_top = int(cy + 26)
    card_h = 150
    draw.rounded_rectangle([rc.PAD, card_top, rc.W - rc.PAD, card_top + card_h], radius=22,
                           fill=(255, 255, 255, 248), outline=PAL["line"], width=2)
    draw.text((rc.PAD + 30, card_top + 22), "프로필 링크", font=rc.get_fonts().get(20, 800), fill=ACCENT,
              stroke_width=rc.Fonts.stroke_for(20, 800), stroke_fill=ACCENT)
    draw.text((rc.PAD + 30, card_top + 50), "todaykitty.kr", font=rc.get_fonts().get(38, 900),
              fill=PAL["ink"], stroke_width=rc.Fonts.stroke_for(38, 900), stroke_fill=PAL["ink"])
    sub = " · ".join([x for x in (closing.get("page_lines") or []) if x])
    if sub:
        sb_lines, sb_size = rc.fit_text(draw, sub, rc.W - rc.PAD * 2 - 60, 1, 22, 17, 500)
        draw.text((rc.PAD + 30, card_top + 108), sb_lines[0], font=rc.get_fonts().get(sb_size, 500),
                  fill=PAL["sub"], anchor="la")
    cta = closing.get("cta") or "댓글에 [키티] 남기면 링크 DM"
    tw = rc.text_width(draw, cta, 30, 900)
    cta_h = 74
    cta_y = card_top + card_h + 30
    left = (rc.W - (tw + 76)) / 2
    draw.rounded_rectangle([left, cta_y, left + tw + 76, cta_y + cta_h], radius=cta_h / 2,
                           fill=rc.rgba(ACCENT, 0.09), outline=rc.rgba(ACCENT, 0.55), width=2)
    draw.text((rc.W / 2, cta_y + cta_h / 2 + 1), cta, font=rc.get_fonts().get(30, 900), fill=ACCENT, anchor="mm",
              stroke_width=rc.Fonts.stroke_for(30, 900), stroke_fill=ACCENT)
    draw.text((rc.W / 2, cta_y + cta_h + 32), "@todaykitty.kr · todaykitty.kr",
              font=rc.get_fonts().get(24, 600), fill=PAL["muted"], anchor="mm")


LAYOUTS = {
    "cover": lay_cover, "closing_photos": lay_closing_photos,
    "photo": lay_photo,
    "capture": lay_capture,
    "memes": lay_memes,
    "duo": lay_duo,
    "bullets": lay_bullets,
    "timeline": lay_timeline,
    "compare": lay_compare,
    "table": lay_table,
    "closing": lay_closing,
}


# ---------------------------------------------------------------------------
# 편 정의
# ---------------------------------------------------------------------------
def piece_meme():
    return {
        "id": "pack-1212-rebel-kitty-meme",
        "title": "프사로 돌아온 반항아 키티",
        "category": "밈·화제",
        "source_footer": "출처 · ITmedia·엘파이스·澎湃·HSADzine·산리오 공식 굿즈 / 2026.12.12 확인",
        "slides": [
            {"layout": "cover", "tag": "밈·화제", "title": "프사로 돌아온\n반항아 키티",
             "subtitle": "샤오홍슈 AI 짤에서 X·글로벌로, 연말마다 다시 도는 밈",
             "frame": True,
             "photo": "assets/items/press-itmedia-meme-collage.jpg",
             "source": "ITmedia NEWS · 2024.12.06",
             "url": "itmedia.co.jp/news/article/2412/06/1241206132",
             "caption": "기사 본문에 실린 실제 짤 6컷 · 모두 AI 이미지"}, 
            {"layout": "timeline", "title": "시작은 2024년 12월",
             "photos": [
                 {"path": "assets/items/cshop-case-iphone16-pro-kitty.jpg"},
                 {"path": "assets/items/cshop-mug-ceramic-kitty.jpg"},
                 {"path": "assets/items/cshop-lunchbox-kitty.jpg"},
             ],
             "credit": "산리오 공식 굿즈",
             "photo_note": "사진은 산리오 공식 굿즈 · 밈 원본 짤은 샤오홍슈 'hellokitty 프사' 태그에서",
             "rows": [
                 {"date": "2024.12.05", "text": "X에서 눈에 띄기 시작, 가장 퍼진 게시물 리포스트 1.4만·좋아요 12만"},
                 {"date": "2024.12.06", "text": "ITmedia가 '반항아 키티(破天荒キティ)'로 소개, 이미지가 망가진다는 반응도"},
                 {"date": "2024.12.10", "text": "스페인 엘파이스가 '번아웃 키티'로 다룸"},
                 {"date": "2024.12.11", "text": "중국 澎湃 \"직장인의 마지막 감정 배출구\""},
                 {"date": "2025.01.09", "text": "국내 HSADzine이 '일하기 싫은 키티'로 소개"},
             ],
             },
            {"layout": "memes", "title": "키티가 하는 일",
             "photos": [
                 {"path": "assets/items/meme-kitty-hammer.jpg"},
                 {"path": "assets/items/meme-kitty-floor-fire.jpg"},
                 {"path": "assets/items/meme-kitty-bed-fire.jpg"},
             ],
             "photo_note": "실제로 퍼진 짤 · HSADzine 2025.01.09 기사 본문에서 발췌 (모두 AI 이미지)",
             "bullets": [
                 "망치로 모니터를 내려친다",
                 "사무실이 타도 바닥에 누워 있다",
                 "침대에 불이 붙어도 표정은 그대로",
                 "물을 뿌리고 카메라·PC에 총구를 겨누기도",
                 "장면은 모두 AI 이미지라 끝없이 늘어난다",
             ]},
            {"layout": "photo", "title": "입이 없는 얼굴",
             "photo": "assets/items/cshop-cushion-face-red-classic.jpg",
             "credit": "산리오 공식 굿즈 사진",
             "name": "입이 없는 얼굴",
             "bullets": [
                 "감정이 비어 있어 화난 사람을 대신 넣을 수 있다",
                 "샤오홍슈 'hellokitty 프사' 태그 9,100만 뷰",
                 "AI 도구 Recraft로 몇 초 만에 만든다",
             ]},
            {"layout": "compare", "title": "일본의 반응",
             "left": {"head": "공감", "photo": "assets/items/cshop-pillow-round-sanrio.jpg",
                      "items": ["직장 고민이 겹쳐 보인다", "보고 있으면 힘이 난다", "프사로 쓴다"]},
             "right": {"head": "반대", "photo": "assets/items/cshop-doll-sound-blush-kitty.jpg",
                       "items": ["키티는 그런 짓 안 한다", "캐릭터 이미지가 망가진다", "해석이 다르다는 반응"]},
             "credit": "산리오 공식 굿즈",
             "summary": "같은 그림을 두고 '내 하루'라고 읽는 쪽과 '내 캐릭터'라고 읽는 쪽으로 나뉘었습니다."},
            {"layout": "capture", "title": "한국에서는 '일하기 싫은 키티'",
             "photo": "assets/items/press-hsad-section.jpg",
             "source": "HSADzine · 2025.01.09", "url": "blog.hsad.co.kr/3576",
             "caption": "포스트 본문 캡처 · 짤은 모두 AI 이미지라고 밝혔다",
             "bullets": [
                 "2025년 1월 HSADzine이 밈으로 소개하며 국내에 굳었다",
                 "원본은 샤오홍슈 'hellokitty 프사' 태그에서 볼 수 있다",
                 "짤마다 샤오홍슈 계정 워터마크가 그대로 남아 있다",
                 "연말이면 야근·이직 얘기와 함께 다시 돈다",
             ]},
            {"layout": "closing_photos", "title": "공식 굿즈와 별개로\n이런 화제도 모읍니다",
             "photos": [
                 {"path": "assets/items/cshop-griptok-wink-kitty-magsafe.jpg"},
                 {"path": "assets/items/cshop-tumbler-steel-350-kitty.jpg"},
             ],
             "credit": "산리오 공식 굿즈",
             "photo_note": "밈 원본 짤은 AI 이미지 · 아래 사진은 산리오 정식 굿즈입니다",
             "quote": "화를 내면 회사에 걸리지만, 키티가 대신 내주면 웃으면서 넘길 수 있습니다.",
             "closing": {"title": "공식 굿즈와 별개로\n이런 화제도 모읍니다",
                         "page_lines": ["밈·화제 아카이브", "공식·비공식 구분 표기", "연말 키티 큐레이션"],
                         "cta": "댓글에 [키티] 남기면 링크 DM"}},
        ],
        "caption": """프사로 돌아온 반항아 키티

모니터를 망치로 내려치고, 불붙은 화면을 물끄러미 보는 키티. 2024년 12월 중국 샤오홍슈에서 시작된 AI 짤이 X를 거쳐 전 세계 직장인의 프사가 됐어요. 일본에서는 '반항아 키티(破天荒キティ)'로 불렸고, 원작 팬 사이에서는 해석이 둘로 나뉘었습니다.

1. 시작은 2024년 12월
2024년 12월 5일 X에서 처음 눈에 띄기 시작했고, 가장 많이 퍼진 게시물은 리포스트 1만 4,000·좋아요 12만을 기록했어요(ITmedia, 12월 6일). 12월 10일 스페인 엘파이스가 '번아웃 키티'로 다뤘고, 12월 11일 중국 澎湃는 "직장인의 마지막 감정 배출구"라고 썼습니다.

2. 장면은 모두 AI 이미지
망치로 모니터를 부수고, 사무실에 물을 뿌리고, 카메라와 PC에 총구를 겨누고, 담배를 물고 야근을 버팁니다. 모두 AI로 만든 이미지라 장면은 끝없이 늘어났어요.

3. 입이 없는 얼굴이라
키티는 입이 없는 얼굴이라 화난 사람의 감정을 그대로 얹을 수 있어요. 샤오홍슈 'hellokitty 프사' 태그는 9,100만 뷰를 넘겼고(南方周末, 2025년 1월), AI 도구 Recraft의 Hard Flash 필터로 누구나 몇 초 만에 짤을 만들 수 있었습니다.

4. 일본의 반응
"친근하다", "힘 났다"는 쪽과 "해석이 다르다", "캐릭터 이미지가 망가진다"는 쪽이 함께 나왔어요. 과격한 장면이 따라올 수 있다는 지적도 있었습니다(Znews).

5. 한국에서는
2025년 1월 9일 HSADzine이 '일하기 싫은 키티'로 소개하며 프사 문화로 굳었어요. 연말이면 야근·이직 얘기와 붙어 다시 돌아옵니다.

카드에 넣은 짤은 ITmedia 기사(2024.12.06) 본문에 실린 6컷과 HSADzine 포스트(2025.01.09) 본문에서 발췌했고, 기사·포스트 화면도 그대로 캡처했습니다. 사진으로 함께 넣은 산리오 굿즈와는 별개입니다. 원본 짤은 샤오홍슈에서 'hellokitty 프사'로 검색하면 볼 수 있어요.

댓글에 [키티] 남겨주시면 링크를 DM으로 보내드려요.
프로필 링크: todaykitty.kr

#헬로키티 #산리오 #키티밈 #직장인짤 #프사
(정보 안내: 본 게시물은 제휴 링크를 포함할 수 있습니다)""",
    }


def piece_9090girl():
    return {
        "id": "pack-1212-9090girl-tan-kitty",
        "title": "까맣게 탄 갸루 키티, 9090girl 2차",
        "category": "글로벌",
        "source_footer": "출처 · yutori PR TIMES(2026.12.10) / 2026.12.12 확인",
        "slides": [
            {"layout": "cover", "tag": "글로벌 화제", "title": "까맣게 탄\n갸루 키티",
             "subtitle": "9090girl X 헬로키티 2차 콜라보 13종",
             "photo": "assets/items/9090girl-campaign.jpg",
             "bottom_left": "2,300~15,900엔", "bottom_right": "12.18 21:00 온라인 · 12.19 매장"},
            {"layout": "timeline", "title": "발매 일정",
             "rows": [
                 {"date": "2026.12.10", "text": "yutori, 9090girl X 헬로키티 2차 콜라보 13종 공식 발표"},
                 {"date": "12.18 (금) 21:00", "text": "YZ STORE 온라인 판매 시작 (일본 시간)"},
                 {"date": "12.19 (토)", "text": "일본 매장 18곳, 각 점포 오픈 시간에 맞춰 판매"},
                 {"date": "매장", "text": "9090 매장 15곳 + 팝업 2곳 + 9090girl 도쿄점"},
             ],
             },
            {"layout": "duo", "title": "90 로고 세트업",
             "photos": [
                 {"path": "assets/items/9090girl-logo-hoodie.jpg", "label": "90 로고 집업 후디", "price": "14,900엔"},
                 {"path": "assets/items/9090girl-logo-pants.jpg", "label": "90 로고 스웨트 팬츠", "price": "12,900엔"},
             ],
             "bullets": [
                 "블랙·민트·핑크 4컬러, 표범과 스톤 장식",
                 "후드에 키티 리본, 지퍼 손잡이도 리본 모양",
                 "팬츠 뒷면에 큼직한 9090 로고",
             ]},
            {"layout": "duo", "title": "리본과 고양이 귀",
             "photos": [
                 {"path": "assets/items/9090girl-big-ribbon.jpg", "label": "빅 리본 후디", "price": "15,900엔"},
                 {"path": "assets/items/9090girl-eared-hoodie.jpg", "label": "이어드 집업 후디", "price": "12,900엔"},
             ],
             "bullets": [
                 "앞면에 큰 리본 두 개, 블랙·핑크",
                 "후드에 고양이 귀와 빨간 리본",
                 "표범·카모·도트·스타 6패턴",
             ]},
            {"layout": "duo", "title": "집에서도 갸루",
             "photos": [
                 {"path": "assets/items/9090girl-roomwear.jpg", "label": "플러피 룸웨어 후디", "price": "11,900엔"},
                 {"path": "assets/items/9090girl-keychain.jpg", "label": "갸루 디자인 키링", "price": "3,500엔"},
             ],
             "bullets": [
                 "룸웨어 쇼츠 3,900엔 · 롱팬츠 9,900엔",
                 "볼에 손을 댄 태닝 키티 인형 3종",
                 "아이마스크 2,300엔 · 슬리퍼 3,900엔",
             ]},
            {"layout": "compare", "title": "1차와 달라진 점",
             "left": {"head": "1차 · 2026.01", "items": ["10종으로 시작", "온라인 1.23 · 매장 1.24", "태닝 키티가 처음 등장"]},
             "right": {"head": "2차 · 2026.12", "items": ["13종으로 확대", "룸웨어·아이마스크·슬리퍼 추가", "표범·카모·도트·스타에 스톤 장식"]},
             "summary": "태닝 키티는 그대로 두고 집에서 입는 라인까지 넓혔습니다."},
            {"layout": "table", "title": "13종 가격표", "note": "세금 포함 엔화 · 2026.12.10 발표",
             "rows": [
                 ["90 로고 집업 후디", "14,900엔"],
                 ["90 로고 스웨트 팬츠", "12,900엔"],
                 ["빅 리본 후디", "15,900엔"],
                 ["이어드 집업 후디", "12,900엔"],
                 ["보더 니트 집업 후디", "14,900엔"],
                 ["플러피 룸웨어 후디", "11,900엔"],
                 ["플러피 룸웨어 쇼츠", "3,900엔"],
                 ["플러피 룸웨어 롱팬츠", "9,900엔"],
                 ["갸루 디자인 키링", "3,500엔"],
                 ["퍼 미니백", "13,900엔"],
                 ["퍼프 리본 캡", "8,900엔"],
                 ["새틴 리본 아이마스크", "2,300엔"],
                 ["새틴 리본 슬리퍼", "3,900엔"],
             ]},
            {"layout": "closing", "title": "13종 전체와 구매 동선",
             "rows": [
                 {"name": "90 로고 집업 후디", "price": "14,900엔"},
                 {"name": "빅 리본 후디", "price": "15,900엔"},
                 {"name": "플러피 룸웨어 후디", "price": "11,900엔"},
                 {"name": "갸루 디자인 키링", "price": "3,500엔"},
             ],
             "closing": {"title": "13종 전체 가격은\n프로필 링크에",
                         "page_lines": ["13종 전체 가격표", "YZ STORE·매장 18곳", "국내 발매는 아직 미정"],
                         "cta": "댓글에 [키티] 남기면 링크 DM"}},
        ],
        "caption": """까맣게 탄 키티가 표범과 카모를 입고 돌아왔습니다.

9090girl(나인티나인티걸) X 헬로키티 2차 콜라보가 12월 18일 21시(일본 시간) YZ STORE에서 온라인으로 열리고, 12월 19일부터 일본 매장 18곳에서 판매돼요. yutori가 12월 10일 공식 발표했고, 전 품목 13종입니다.

1. 온라인
12.18(금) 21:00 JST, YZ STORE의 9090girl 페이지에서 시작해요.

2. 매장
12.19(토)부터 9090 매장 15곳(도쿄·신주쿠·요코하마·오사카·나고야·후쿠오카·삿포로 등)과 팝업 2곳(고베 산노미야, 히로시마 아울렛), 9090girl 도쿄점까지 18곳이에요. 시작 시간은 각 매장 오픈 시간을 따릅니다.

3. 나오는 물건 13종
- 90 로고 집업 후디 14,900엔 · 스웨트 팬츠 12,900엔
- 빅 리본 후디 15,900엔 · 이어드 집업 후디 12,900엔
- 보더 니트 집업 후디 14,900엔
- 플러피 룸웨어 후디 11,900엔 · 쇼츠 3,900엔 · 롱팬츠 9,900엔
- 갸루 디자인 키링 3,500엔 · 퍼 미니백 13,900엔
- 퍼프 리본 캡 8,900엔 · 아이마스크 2,300엔 · 슬리퍼 3,900엔

4. 1차와 달라진 점
1차는 2026년 1월에 10종이었고, 이번에는 13종으로 늘면서 룸웨어·아이마스크·슬리퍼 같은 홈 아이템이 붙었어요. 표범·카모·도트·스타 패턴에 스톤 장식을 더했습니다.

가격은 세금 포함 엔화이고 일본 현지 기준이에요. 국내 발매와 해외 배송은 아직 공지가 없습니다.

댓글에 [키티] 남겨주시면 링크를 DM으로 보내드려요.
프로필 링크: todaykitty.kr

#헬로키티 #산리오 #9090girl #갸루 #Y2K
(정보 안내: 본 게시물은 제휴 링크를 포함할 수 있습니다)""",
    }


PIECES = {"meme": piece_meme, "9090girl": piece_9090girl}


# ---------------------------------------------------------------------------
# 렌더
# ---------------------------------------------------------------------------
def render_piece(piece) -> dict:
    out_dir = OUT_BASE / DATE / piece["id"]
    out_dir.mkdir(parents=True, exist_ok=True)
    slides = piece["slides"]
    total = len(slides)
    files = []
    for i, slide in enumerate(slides):
        # 표지는 인스타 3열 그리드에서 좌우가 잘리므로 안전 여백(135~945) 안에 그린다.
        with rc.safe_margin(slide["layout"] == "cover"):
            img = rc.paint_base("milk", ACCENT)
            draw = ImageDraw.Draw(img, "RGBA")
            draw = brand(draw, img)
            LAYOUTS[slide["layout"]](img, draw, slide)
            footer(img, draw, i + 1, total, piece["source_footer"])
        path = out_dir / ("%d.jpg" % (i + 1))
        img.convert("RGB").save(path, "JPEG", quality=92, optimize=True, subsampling=1, dpi=(72, 72))
        files.append(path)
    meta = {
        "item_id": piece["id"],
        "title": piece["title"],
        "date": DATE,
        "generated_at": datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S"),
        "size": [rc.W, rc.H],
        "format": "JPEG",
        "slides": total,
        "handle": "@todaykitty.kr",
        "theme": "milk",
        "accent": "#E6004C",
        "hub": rc.DEFAULT_HUB,
        "files": [str(p.relative_to(HERE)) for p in files],
        "caption": piece["caption"],
    }
    (out_dir / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    (out_dir / "caption.txt").write_text(piece["caption"], encoding="utf-8")
    return {"id": piece["id"], "dir": str(out_dir), "slides": total, "files": [str(p) for p in files]}


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", choices=list(PIECES), help="한 편만 렌더")
    parser.add_argument("--verify", action="store_true", help="렌더 뒤 규격 검증(기본 동작과 같다)")
    opts = parser.parse_args(argv)
    keys = [opts.only] if opts.only else list(PIECES)
    results = []
    for key in keys:
        results.append(render_piece(PIECES[key]()))
    for res in results:
        print("%-32s %2d장  %s" % (res["id"], res["slides"], res["dir"]))
        ok, report = rc.verify_dir(pathlib.Path(res["dir"]), res["slides"])
        print("  검증:", "통과" if ok else "실패", ["%s %s" % (pathlib.Path(x["file"]).name, x.get("size")) for x in report])
        if not ok:
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
