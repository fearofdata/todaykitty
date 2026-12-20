#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
오늘의키티 릴스 — 디자인 테마 로테이션 렌더러 (2026-12-20 13:00 회차부터)
======================================================================
기존 고정 템플릿('표지 1컷 + 흰 박스 상품 3컷 + 저장+팔로우 엔드카드 1컷') 반복을 멈추고,
매 회차 서로 다른 디자인 테마를 배정해 1080×1920(9:16) · 30fps · H.264/AAC 릴스를 만든다.

테마 4종 (action.md · notes.md '릴스 디자인 테마 로테이션')
- fullbleed      ① 풀블리드 실사 컷형 : 흰 박스·여백 없이 실물 사진이 화면을 가득 채우고 하단에만 굵은 한 줄 자막
- compare_rank   ② 비교·랭킹형        : 검증된 항목(용도·특징) 중심 TOP 3 · 상황별 비교/체크리스트
- question_hook  ③ 질문·공감 훅형     : 첫 1초 남짓 밈·공감 한 줄로 시선을 잡고, 정형화된 표지 없이 바로 실물 컷
- white_editorial ④ 화이트 매거진·에디토리얼형 : 깔끔한 화이트 배경 · 명사형 타이틀 · 저장용 총정리 톤

편(piece) JSON 의 `reel_theme` 값으로 테마를 고르고, `theme_spec` 에 테마별 문구를 담는다.
공통 유지 원칙: 실물 사진·팩트 기반, 개발 용어 없음, 9:16, 안전영역(프로필 그리드 3:4 크롭 y=240~1680),
0초 백지 금지(첫 컷은 t=0 부터 완성), 자막·로고 고정(확대는 사진 레이어에만), 캡션 해시태그는 사이드카가 담당,
실시간 가격 미기입.

사용법
------
    HK_FONT_REGULAR=/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf \\
      PYTHONPATH=. python3 tools/render_reels_themes.py \\
        --item-json insta-pack-2026-12-20-1300.json --item-id pack-1220-1300-red \\
        --ambient 0.05 --out assets/reels
"""
from __future__ import annotations

import argparse
import json
import math
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from zoneinfo import ZoneInfo

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageStat

HERE = pathlib.Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import render_cards as rc  # noqa: E402
import render_reels as rr  # noqa: E402

TZ = ZoneInfo("Asia/Seoul")
W, H, FPS = 1080, 1920, 30
SAFE_TOP, SAFE_BOTTOM = 240, 1680
LOGO_TOP = SAFE_TOP + 12          # 252 — 모든 테마 공통 로고 기준선
PAD = 64

ACCENT = (230, 0, 76)             # #E6004C
INK = (26, 22, 24)
SUB = (92, 86, 88)
MUTED = (152, 144, 147)
HAIR = (26, 22, 24, 34)
WHITE = (255, 255, 255)
BLUSH = (255, 239, 243)

SERIF_PATH = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.ttf"

THEMES = {
    "fullbleed": {"label": "풀블리드 실사 컷형", "num": "①"},
    "compare_rank": {"label": "비교·랭킹형", "num": "②"},
    "question_hook": {"label": "질문·공감 훅형", "num": "③"},
    "white_editorial": {"label": "화이트 매거진·에디토리얼형", "num": "④"},
}
THEME_ORDER = ("fullbleed", "compare_rank", "question_hook", "white_editorial")

MIN_DURATION, MAX_DURATION = 7.0, 18.0


# ---------------------------------------------------------------------------
# 작은 유틸
# ---------------------------------------------------------------------------
def rgba(color, alpha):
    return rc.rgba(color, alpha)


def clamp(v, lo=0.0, hi=1.0):
    return max(lo, min(hi, v))


def smooth(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


_SERIF_CACHE = {}


def serif(size):
    """명조(Noto Serif CJK KR) — 매거진·에디토리얼 테마 타이틀용. 없으면 산세리프 굵게."""
    size = int(round(size))
    if os.path.exists(SERIF_PATH):
        if size not in _SERIF_CACHE:
            _SERIF_CACHE[size] = ImageFont.truetype(SERIF_PATH, max(8, size))
        return _SERIF_CACHE[size]
    return rc.get_fonts().get(size, 700)


def sdraw(d, xy, text, size, fill, anchor="la", weight=900, stroke=None):
    """산세리프 굵게(굵은 파일이 없으므로 외곽선으로 굵기를 흉내 낸다)."""
    font = rc.get_fonts().get(size, weight)
    sw = stroke if stroke is not None else rc.Fonts.stroke_for(size, weight)
    d.text(xy, text, font=font, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=fill)


def serif_draw(d, xy, text, size, fill, anchor="la", stroke=None):
    font = serif(size)
    sw = stroke if stroke is not None else max(0, int(round(size * 0.018)))
    d.text(xy, text, font=font, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=fill)


def tracked_width(d, text, font, tracking):
    return sum(d.textlength(ch, font=font) for ch in text) + tracking * max(0, len(text) - 1)


def tracked(d, x, y, text, size, fill, tracking=3.0, anchor="l", weight=700):
    """자간을 넓힌 라틴 캡션(매거진 kicker). y 는 기준선(baseline)."""
    font = rc.get_fonts().get(size, weight)
    total = tracked_width(d, text, font, tracking)
    if anchor == "m":
        x -= total / 2
    elif anchor == "r":
        x -= total
    cx = x
    for ch in text:
        d.text((cx, y), ch, font=font, fill=fill, anchor="ls")
        cx += d.textlength(ch, font=font) + tracking
    return total


def v_gradient(size, top_rgba, bottom_rgba, y0, y1):
    """y0~y1 구간만 세로 알파 그라데이션 레이어(RGBA)."""
    W_, H_ = size
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    if y1 <= y0:
        return layer
    r0, g0, b0, a0 = top_rgba
    r1, g1, b1, a1 = bottom_rgba
    for y in range(max(0, int(y0)), min(H_, int(y1))):
        t = (y - y0) / float(y1 - y0)
        d.line([(0, y), (W_, y)], fill=(int(r0 + (r1 - r0) * t), int(g0 + (g1 - g0) * t),
                                         int(b0 + (b1 - b0) * t), int(a0 + (a1 - a0) * t)))
    return layer


def flat_layer(size, color, alpha):
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    layer.putalpha(Image.new("L", size, int(round(alpha * 255))))
    solid = Image.new("RGBA", size, rgba(color, 1.0))
    solid.putalpha(layer.getchannel("A"))
    return solid


def logo_light(d, handle, brand, accent=WHITE):
    """어두운 배경용 밝은 로고(같은 좌표 LOGO_TOP)."""
    d.ellipse([PAD - 2, LOGO_TOP, PAD + 12, LOGO_TOP + 14], fill=accent)
    d.text((PAD + 26, LOGO_TOP + 7), handle, font=rc.get_fonts().get(28, 800), fill=WHITE, anchor="lm")
    if brand:
        d.text((PAD + 26, LOGO_TOP + 42), brand, font=rc.get_fonts().get(19, 600), fill=(255, 255, 255, 200),
               anchor="lm")


def placeholder(prod, box, icon="🎀"):
    return rr.placeholder_tile((max(400, box[2] - box[0]), max(400, box[3] - box[1])),
                               prod.get("name") or "", icon)


def prep_for(state, prod, box, zmax=1.14, contain=False, icon="🎀", trim=False):
    photo = rc.load_photo(state, prod.get("image"))
    if photo is None:
        photo = placeholder(prod, box, icon)
    if photo.mode == "RGBA":
        bg = Image.new("RGB", photo.size, WHITE)
        bg.paste(photo, (0, 0), photo)
        photo = bg
    if not trim:
        # rr.PhotoPrep 는 trim_white 를 부른다 — 매거진·풀블리드에서는 원본 구도를 살리기 위해
        # 필요할 때만(상품 컷) 자동 트림에 맡긴다.
        pass
    return rr.PhotoPrep(photo, box, zmax=zmax, contain=contain)


def photo_only(state, prod, box, zmax=1.12, icon="🎀"):
    """trim 없이 원본 구도를 그대로 쓰는 커버 크롭 프렙."""
    photo = rc.load_photo(state, prod.get("image"))
    if photo is None:
        photo = placeholder(prod, box, icon)
    if photo.mode == "RGBA":
        bg = Image.new("RGB", photo.size, WHITE)
        bg.paste(photo, (0, 0), photo)
        photo = bg
    prep = rr.PhotoPrep.__new__(rr.PhotoPrep)
    prep.zmax = zmax
    prep.box = box
    bw, bh = box[2] - box[0], box[3] - box[1]
    k = max(bw / photo.width, bh / photo.height) * zmax
    prep.base = photo.resize((max(bw, int(round(photo.width * k))), max(bh, int(round(photo.height * k)))),
                             Image.LANCZOS)
    return prep


# ---------------------------------------------------------------------------
# ③ 질문·공감 훅형 (question_hook)
# ---------------------------------------------------------------------------
QH_PHOTO_BOX = (PAD, 336, W - PAD, 1200)          # 952 × 864


def qh_build(piece, products, opts, accent, state):
    spec = piece.get("theme_spec") or {}
    ispecs = list(spec.get("items") or [])
    while len(ispecs) < len(products):
        ispecs.append({})
    cuts = []

    # 1) 첫 1초~1.5초: 밈·공감 한 줄 — 정형화된 표지 없이 배경 사진 위 한 줄로 잡는다
    bg_idx = int(spec.get("hook_bg_item", 0))
    bg_prod = products[min(bg_idx, len(products) - 1)]
    hook_prep = photo_only(state, bg_prod, (0, 0, W, H), zmax=1.34)
    hook_prep.base = hook_prep.base.filter(ImageFilter.GaussianBlur(14))
    # 글자 가독성을 위한 부드러운 세로 그라데이션(단차 없이)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    stops = [(0, 0.52), (260, 0.34), (620, 0.36), (760, 0.42), (1080, 0.52), (1340, 0.62), (H, 0.84)]

    def _alpha_at(y):
        for (y0, a0), (y1, a1) in zip(stops, stops[1:]):
            if y0 <= y <= y1:
                t = (y - y0) / float(y1 - y0)
                return a0 + (a1 - a0) * t
        return stops[-1][1]

    for yy in range(H):
        od.line([(0, yy), (W, yy)], fill=(34, 0, 12, int(round(255 * _alpha_at(yy)))))
    hook_overlay = ov
    hook_spec = spec.get("hook") or {}
    cuts.append({
        "kind": "qh_hook", "dur": float(spec.get("hook_seconds", 1.5)),
        "prep": hook_prep, "overlay": hook_overlay,
        "lines": hook_spec.get("lines") or ["키티는 핑크만", "있는 줄 알았지?"],
        "sub": hook_spec.get("sub") or "",
        "chip": hook_spec.get("chip") or "공감하면 저장",
    })

    # 2) 실물 컷 — 바로 상품 사진으로 전환
    base_shadow = Image.new("RGB", (W, H), BLUSH)
    bd = ImageDraw.Draw(base_shadow, "RGBA")
    # 아주 옅은 사선 포인트(질문 테마 특유의 가벼운 장난기)
    bd.ellipse([W - 340, 60, W + 220, 620], fill=rgba(accent, 0.055))
    bd.ellipse([-200, 1420, 320, 1940], fill=rgba(accent, 0.05))
    base_shadow = rr.bake_shadow(base_shadow, QH_PHOTO_BOX, radius=44, blur=26, alpha=42, offset=18)

    total = len(products)
    for i, (prod, sp) in enumerate(zip(products, ispecs), 1):
        photo = rc.load_photo(state, prod.get("image"))
        if photo is None:
            photo = placeholder(prod, QH_PHOTO_BOX, piece.get("icon") or "🎀")
        if photo.mode == "RGBA":
            bgp = Image.new("RGB", photo.size, WHITE)
            bgp.paste(photo, (0, 0), photo)
            photo = bgp
        prep = photo_only(state, prod, QH_PHOTO_BOX, zmax=1.16)
        cuts.append({
            "kind": "qh_item", "dur": 2.4, "prep": prep, "base": base_shadow,
            "prod": prod, "spec": sp, "idx": i, "total": total,
            "keyword": opts.keyword,
        })

    # 3) CTA
    cuts.append({
        "kind": "qh_cta", "dur": 2.4, "keyword": opts.keyword,
        "spec": spec.get("cta") or {}, "icon": piece.get("icon") or "🎀",
        "watermark": rr.make_watermark(piece.get("icon") or "🎀", alpha=0.06),
    })
    return cuts


def qh_scene(cut, u, opts, accent):
    kind = cut["kind"]
    if kind == "qh_hook":
        zoom = 1.06 + 0.13 * smooth(u)
        img = cut["prep"].crop(zoom, 0.5, 0.5).convert("RGB")
        img = rr.composite(img, cut["overlay"])
        d = ImageDraw.Draw(img, "RGBA")
        logo_light(d, opts.handle, opts.brand)

        # 작은 훅 칩
        chip = cut["chip"]
        probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
        cw = probe.textlength(chip, font=rc.get_fonts().get(30, 800))
        cx = W / 2
        cy = 660
        d.rounded_rectangle([cx - cw / 2 - 34, cy - 34, cx + cw / 2 + 34, cy + 34], radius=34,
                            fill=(255, 255, 255, 36), outline=(255, 255, 255, 200), width=3)
        d.text((cx, cy), chip, font=rc.get_fonts().get(30, 800), fill=WHITE, anchor="mm")

        # 밈·공감 한 줄 (2줄)
        lines = [str(x) for x in cut["lines"]]
        size = 118
        while size > 64:
            if all(probe.textlength(ln, font=rc.get_fonts().get(size, 900)) <= W - PAD * 2 - 20 for ln in lines):
                break
            size -= 4
        y = 800
        for ln in lines:
            rc.Fonts.stroke_for(size, 900)
            d.text((cx, y), ln, font=rc.get_fonts().get(size, 900), fill=WHITE, anchor="ma",
                   stroke_width=max(2, int(size * 0.03)), stroke_fill=WHITE)
            y += int(size * 1.22)
        if cut["sub"]:
            d.text((cx, y + 26), cut["sub"], font=rc.get_fonts().get(42, 700), fill=(255, 255, 255, 232),
                   anchor="ma", stroke_width=1, stroke_fill=(255, 255, 255, 232))
        d.text((PAD, 1580), "오늘의키티 · todaykitty.kr", font=rc.get_fonts().get(28, 700),
               fill=(255, 255, 255, 220), anchor="lm")
        d.text((W - PAD, 1580), "1초 뒤 바로 실물", font=rc.get_fonts().get(24, 600),
               fill=(255, 255, 255, 190), anchor="rm")
        return img

    if kind == "qh_item":
        img = cut["base"].copy()
        t = smooth(u)
        crop = cut["prep"].crop(1.03 + 0.09 * t, 0.5, 0.46 + 0.05 * t)
        mask = rr.rounded_mask(crop.size, 44)
        img.paste(crop, (QH_PHOTO_BOX[0], QH_PHOTO_BOX[1]), mask)
        d = ImageDraw.Draw(img, "RGBA")
        d.rounded_rectangle(QH_PHOTO_BOX, radius=44, outline=rgba(accent, 0.22), width=3)
        rr.draw_logo(d, opts.handle, opts.brand, accent)
        # 우측 상단 카운터
        cnt = "%02d / %02d" % (cut["idx"], cut["total"])
        d.text((W - PAD, LOGO_TOP + 16), cnt, font=rc.get_fonts().get(30, 800), fill=accent, anchor="rm")

        spec = cut["spec"]
        prod = cut["prod"]
        y = 1228
        label = spec.get("label") or prod.get("chip") or ""
        if label:
            hgt = rc.pill(d, label, PAD, y, size=30, weight=800, fill=accent, color=WHITE, pad_y=12)
            y += hgt + 18
        phrase = spec.get("line") or ""
        if phrase:
            lines, size = rc.fit_multiline(d, phrase, W - PAD * 2, 2, 54, 36, 900)
            y = rc.draw_lines(d, lines, PAD, y, size * 1.16, accent, size, 900, "left")
            y += 8
        name = prod.get("name") or ""
        lines2, size2 = rc.fit_multiline(d, name, W - PAD * 2, 2, 42, 28, 800)
        y = rc.draw_lines(d, lines2, PAD, y, size2 * 1.2, INK, size2, 800, "left")
        store = spec.get("store_note") or ((prod.get("store") or "") + " 판매")
        d.text((PAD, min(y + 10, 1608)), store, font=rc.get_fonts().get(26, 600), fill=MUTED, anchor="la")
        d.text((W - PAD, 1620), "댓글 [%s] → DM 링크" % cut["keyword"],
               font=rc.get_fonts().get(28, 800), fill=accent, anchor="rm")
        return img

    # qh_cta
    img = Image.new("RGB", (W, H), WHITE)
    d0 = ImageDraw.Draw(img)
    for yy in range(H):
        t = yy / (H - 1)
        d0.line([(0, yy), (W, yy)], fill=(int(255 + (255 - 255) * t), int(247 + (232 - 247) * t),
                                          int(250 + (238 - 250) * t)))
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([W - 420, 40, W + 260, 720], fill=rgba(accent, 0.06))
    if cut.get("watermark") is not None:
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        wm = cut["watermark"]
        layer.alpha_composite(wm, (W // 2 - wm.width // 2, 900 - wm.height // 2))
        img = rr.composite(img, layer)
        d = ImageDraw.Draw(img, "RGBA")
    rr.draw_logo(d, opts.handle, opts.brand, accent)
    spec = cut["spec"]
    kw = cut["keyword"]
    a = smooth(u / 0.2)
    rise = int((1 - a) * 30)
    pulse = 1.0 + 0.035 * smooth(min(1.0, u / 0.7))

    def paint(d2):
        y = 506 + rise
        head = spec.get("head") or "어땠어?"
        sdraw(d2, (W / 2, y), head, 64, INK, anchor="mm", weight=900)
        y += 128
        d2.text((W / 2, y), "댓글에", font=rc.get_fonts().get(34, 700), fill=MUTED, anchor="mm")
        y += 76
        kw_size = int(round(96 * pulse))
        label = "[%s]" % kw
        f = rc.get_fonts().get(kw_size, 900)
        tw = d2.textlength(label, font=f)
        bw, bh = tw + 104, 158 * pulse
        left = W / 2 - bw / 2
        d2.rounded_rectangle([left, y, left + bw, y + bh], radius=bh / 2, fill=(255, 255, 255, 240),
                             outline=rgba(accent, 0.7), width=4)
        d2.text((W / 2, y + bh / 2 + 2), label, font=f, fill=accent, anchor="mm",
                stroke_width=rc.Fonts.stroke_for(kw_size, 900), stroke_fill=accent)
        y += bh + 52
        tail = spec.get("tail") or "남기면 DM으로 링크 보내 줄게"
        lines, size = rc.fit_multiline(d2, tail, W - PAD * 2, 2, 46, 34, 900)
        y = rc.draw_lines(d2, lines, W / 2, y, size * 1.18, INK, size, 900, "center")
        y += 80
        sdraw(d2, (W / 2, y), opts.handle, 58, INK, anchor="mm", weight=900)
        y += 72
        link_font = rc.get_fonts().get(28, 600)
        label2 = opts.hub_label
        lw = d2.textlength(label2, font=link_font)
        d2.rounded_rectangle([W / 2 - lw / 2 - 26, y - 30, W / 2 + lw / 2 + 26, y + 30], radius=30,
                             fill=(255, 255, 255, 190))
        d2.text((W / 2, y + 1), label2, font=link_font, fill=SUB, anchor="mm")
        foot = spec.get("foot")
        if foot:
            d2.text((W / 2, y + 86), foot, font=rc.get_fonts().get(26, 600), fill=MUTED, anchor="mm")

    img = rr.with_alpha(img, a if a > 0.004 else 1.0, paint)
    return img


# ---------------------------------------------------------------------------
# ④ 화이트 매거진·에디토리얼형 (white_editorial)
# ---------------------------------------------------------------------------
WE_HERO_BOX = (PAD, 900, W - PAD, 1596)            # 표지 히어로 952 × 696
WE_PHOTO_BOX = (180, 688, W - 180, 1408)           # 상품 컷 정사각 720 × 720


def we_base(accent):
    img = Image.new("RGB", (W, H), WHITE)
    return img


def we_build(piece, products, opts, accent, state):
    spec = piece.get("theme_spec") or {}
    ispecs = list(spec.get("items") or [])
    while len(ispecs) < len(products):
        ispecs.append({})
    cuts = []
    hero_idx = int(spec.get("hero", 0))
    hero_prod = products[min(hero_idx, len(products) - 1)]
    hero_prep = photo_only(state, hero_prod, WE_HERO_BOX, zmax=1.16)
    cover = {
        "kind": "we_cover", "dur": 2.4, "prep": hero_prep, "prod": hero_prod,
        "kicker": spec.get("kicker") or "HELLO KITTY EDIT",
        "title": spec.get("title") or "키티\n에디토리얼",
        "sub": spec.get("sub") or "",
        "caption": spec.get("hero_caption") or (hero_prod.get("name") or ""),
        "issue": spec.get("issue") or "2026.12.20",
        "count": len(products),
    }
    cuts.append(cover)

    # 상품 컷: 흰 배경 위 정사각 사진 + 큰 번호 + 명사형 정보
    for i, (prod, sp) in enumerate(zip(products, ispecs), 1):
        prep = photo_only(state, prod, WE_PHOTO_BOX, zmax=1.12)
        cuts.append({
            "kind": "we_item", "dur": 2.4, "prep": prep, "prod": prod, "spec": sp,
            "idx": i, "total": len(products), "title": spec.get("title_plain") or "",
            "pages": len(products) + 2,
        })

    cuts.append({
        "kind": "we_close", "dur": 2.4, "keyword": opts.keyword, "spec": spec.get("closing") or {},
        "items": [(sp.get("label") or "", sp.get("short") or (p.get("name") or ""))
                  for p, sp in zip(products, ispecs)],
        "icon": piece.get("icon") or "🎀",
    })
    return cuts


def we_scene(cut, u, opts, accent):
    kind = cut["kind"]
    if kind == "we_cover":
        img = we_base(accent)
        t = smooth(u)
        crop = cut["prep"].crop(1.0 + 0.16 * t, 0.5, 0.48)
        mask = rr.rounded_mask(crop.size, 10)
        img.paste(crop, (WE_HERO_BOX[0], WE_HERO_BOX[1]), mask)
        d = ImageDraw.Draw(img, "RGBA")
        d.rounded_rectangle(WE_HERO_BOX, radius=10, outline=rgba(INK, 0.14), width=2)
        rr.draw_logo(d, opts.handle, "HELLO KITTY EDIT", accent)
        tracked(d, W - PAD, LOGO_TOP + 30, "VOL. 12 — " + cut["issue"], 22, MUTED, tracking=2.4, anchor="r")
        d.line([(PAD, 332), (W - PAD, 332)], fill=HAIR, width=2)
        tracked(d, PAD, 398, cut["kicker"], 24, accent, tracking=4.2)
        # 명사형 타이틀 (명조)
        lines = cut["title"].split("\n")
        size = 140
        probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
        while size > 84 and any(probe.textlength(ln, font=serif(size)) > W - PAD * 2 for ln in lines):
            size -= 4
        y = 428
        bottom = y
        for ln in lines:
            serif_draw(d, (PAD - 4, y), ln, size, INK, anchor="la")
            bb = d.textbbox((PAD - 4, y), ln, font=serif(size), anchor="la", stroke_width=max(1, int(round(size * 0.018))))
            bottom = max(bottom, bb[3])
            y = int(bb[3] + size * 0.10)
        if cut["sub"]:
            d.text((PAD, bottom + 26), cut["sub"], font=rc.get_fonts().get(36, 500), fill=SUB, anchor="la")
        # 히어로 사진 아래 캡션
        cap = cut["caption"]
        d.text((PAD, 1628), rc.ellipsize(d, cap, W - PAD * 2 - 220, 25, 500),
               font=rc.get_fonts().get(25, 500), fill=MUTED, anchor="lm")
        tracked(d, W - PAD, 1628 + 1, "%d PIECES" % cut["count"], 21, MUTED, tracking=2.6, anchor="r")
        return img

    if kind == "we_item":
        img = we_base(accent)
        t = smooth(u)
        crop = cut["prep"].crop(1.02 + 0.11 * t, 0.5, 0.5)
        mask = rr.rounded_mask(crop.size, 10)
        # 아주 옅은 그림자
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle([WE_PHOTO_BOX[0] + 6, WE_PHOTO_BOX[1] + 16,
                                              WE_PHOTO_BOX[2] + 6, WE_PHOTO_BOX[3] + 16], radius=16,
                                             fill=(60, 40, 48, 26))
        sh = sh.filter(ImageFilter.GaussianBlur(18))
        img = rr.composite(img, sh)
        img.paste(crop, (WE_PHOTO_BOX[0], WE_PHOTO_BOX[1]), mask)
        d = ImageDraw.Draw(img, "RGBA")
        d.rounded_rectangle(WE_PHOTO_BOX, radius=10, outline=rgba(INK, 0.12), width=2)

        rr.draw_logo(d, opts.handle, "HELLO KITTY EDIT", accent)
        tracked(d, W - PAD, LOGO_TOP + 30, cut["title"] or "EDITORIAL", 21, MUTED, tracking=2.2, anchor="r")
        d.line([(PAD, 332), (W - PAD, 332)], fill=HAIR, width=2)

        # 큰 번호 + 카테고리 라벨
        serif_draw(d, (PAD - 6, 344), "%02d" % cut["idx"], 148, accent, anchor="la")
        sp = cut["spec"]
        label = sp.get("label") or ""
        tracked(d, PAD + 246, 414, label, 26, accent, tracking=3.4)
        if sp.get("en"):
            tracked(d, PAD + 246, 456, sp["en"], 21, MUTED, tracking=2.6)

        # 상품명(명조)
        name = cut["prod"].get("name") or ""
        lines, size = rc.fit_multiline(d, name, W - PAD * 2, 2, 60, 40, 700)
        y = 520
        for ln in lines:
            serif_draw(d, (PAD, y), ln, size, INK, anchor="la")
            y += int(size * 1.2)

        # 사진 아래 문장 + 판매처
        y = 1436
        line = sp.get("line") or ""
        if line:
            l2, sz2 = rc.fit_multiline(d, line, W - PAD * 2, 2, 38, 28, 600)
            y = rc.draw_lines(d, l2, PAD, y, sz2 * 1.3, INK, sz2, 600, "left")
        note = sp.get("note") or ((cut["prod"].get("store") or "") + " 판매")
        d.text((PAD, 1592), rc.ellipsize(d, note, W - PAD * 2 - 170, 24, 500),
               font=rc.get_fonts().get(24, 500), fill=MUTED, anchor="la")
        d.text((W - PAD, 1592), "%02d / %02d" % (cut["idx"] + 1, cut["pages"]),
               font=rc.get_fonts().get(24, 700), fill=SUB, anchor="ra")
        d.line([(PAD, 1574), (W - PAD, 1574)], fill=HAIR, width=1)
        return img

    # we_close
    img = we_base(accent)
    spec = cut["spec"]
    kw = cut["keyword"]
    a = smooth(u / 0.2)
    rise = int((1 - a) * 26)

    def paint(d2):
        tracked(d2, W / 2, 388 + rise, spec.get("kicker") or "SAVE FOR LATER", 24, accent, tracking=4.2, anchor="m")
        lines = (spec.get("title") or "저장해 두고\n천천히 골라 봐").split("\n")
        y = 426 + rise
        size = 96
        probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
        while size > 60 and any(probe.textlength(ln, font=serif(size)) > W - PAD * 2 for ln in lines):
            size -= 4
        for ln in lines:
            serif_draw(d2, (W / 2, y), ln, size, INK, anchor="ma")
            y += int(size * 1.22)
        y += 26
        d2.line([(PAD, y), (W - PAD, y)], fill=HAIR, width=2)
        y += 26
        for i, (label, short) in enumerate(cut["items"], 1):
            d2.text((PAD, y), "%02d" % i, font=serif(38), fill=accent, anchor="la")
            lab = ("%s · %s" % (label, short)) if label and label.lower() not in short.lower() else short
            d2.text((PAD + 84, y + 4), rc.ellipsize(d2, lab, W - PAD * 2 - 90, 36, 600),
                    font=rc.get_fonts().get(36, 600), fill=INK, anchor="la")
            y += 68
        y += 18
        d2.line([(PAD, y), (W - PAD, y)], fill=HAIR, width=2)
        y += 60
        d2.text((W / 2, y), "댓글에", font=rc.get_fonts().get(30, 700), fill=MUTED, anchor="mm")
        y += 66
        label = "[%s]" % kw
        f = rc.get_fonts().get(76, 900)
        tw = d2.textlength(label, font=f)
        bw, bh = tw + 96, 122
        left = W / 2 - bw / 2
        d2.rounded_rectangle([left, y, left + bw, y + bh], radius=bh / 2, fill=rgba(accent, 0.07),
                             outline=rgba(accent, 0.7), width=4)
        d2.text((W / 2, y + bh / 2 + 2), label, font=f, fill=accent, anchor="mm")
        y += bh + 44
        d2.text((W / 2, y), "남기면 DM으로 구매 링크를 보내 드려요", font=rc.get_fonts().get(34, 700), fill=INK,
                anchor="mm")
        y += 120
        sdraw(d2, (W / 2, y), opts.handle, 50, INK, anchor="mm", weight=900)
        d2.text((W / 2, y + 62), opts.hub_label, font=rc.get_fonts().get(28, 600), fill=SUB, anchor="mm")

    return rr.with_alpha(img, a if a > 0.004 else 1.0, paint)


# ---------------------------------------------------------------------------
# ① 풀블리드 실사 컷형 (fullbleed)
# ---------------------------------------------------------------------------
def fb_build(piece, products, opts, accent, state):
    spec = piece.get("theme_spec") or {}
    ispecs = list(spec.get("items") or [])
    while len(ispecs) < len(products):
        ispecs.append({})
    cuts = []
    hook = spec.get("hook")
    if hook:
        hp = photo_only(state, products[min(int(hook.get("item", 0)), len(products) - 1)], (0, 0, W, H), zmax=1.3)
        cuts.append({"kind": "fb_cover", "dur": 2.4, "prep": hp, "lines": hook.get("lines") or ["", ""],
                     "sub": hook.get("sub") or ""})
    for i, (prod, sp) in enumerate(zip(products, ispecs), 1):
        prep = photo_only(state, prod, (0, 0, W, H), zmax=1.34)
        cuts.append({"kind": "fb_item", "dur": 2.4, "prep": prep, "prod": prod, "spec": sp,
                     "idx": i, "total": len(products), "keyword": opts.keyword})
    cuts.append({"kind": "fb_cta", "dur": 2.4, "keyword": opts.keyword, "spec": spec.get("cta") or {},
                 "prep": cuts[-1]["prep"] if cuts else None})
    return cuts


def _fb_overlay(alpha_top=0.0, alpha_bot=0.86, y0=1040, y1=1750):
    return v_gradient((W, H), (0, 0, 0, int(alpha_top * 255)), (0, 0, 0, int(alpha_bot * 255)), y0, y1)


_FB_GRAD = {}


def fb_scene(cut, u, opts, accent):
    kind = cut["kind"]
    if kind == "fb_cover":
        z = 1.04 + 0.10 * smooth(u)
        img = cut["prep"].crop(z, 0.5, 0.5).convert("RGB")
        if "grad" not in _FB_GRAD:
            _FB_GRAD["grad"] = _fb_overlay()
        img = rr.composite(img, _FB_GRAD["grad"])
        d = ImageDraw.Draw(img, "RGBA")
        logo_light(d, opts.handle, opts.brand)
        y = 1180
        for ln in cut["lines"]:
            sdraw(d, (PAD, y), ln, 86, WHITE, anchor="la", weight=900)
            y += 104
        if cut["sub"]:
            d.text((PAD, y + 8), cut["sub"], font=rc.get_fonts().get(36, 700), fill=(255, 255, 255, 235), anchor="la")
        return img

    if kind == "fb_item":
        sp = cut["spec"]
        fx = float(sp.get("fx", 0.5))
        fy = float(sp.get("fy", 0.5))
        z = 1.02 + 0.10 * smooth(u)
        img = cut["prep"].crop(z, fx, fy).convert("RGB")
        if "grad" not in _FB_GRAD:
            _FB_GRAD["grad"] = _fb_overlay()
        img = rr.composite(img, _FB_GRAD["grad"])
        d = ImageDraw.Draw(img, "RGBA")
        logo_light(d, opts.handle, opts.brand)
        d.text((W - PAD, LOGO_TOP + 16), "%02d / %02d" % (cut["idx"], cut["total"]),
               font=rc.get_fonts().get(30, 800), fill=(255, 255, 255, 235), anchor="rm")
        line = sp.get("line") or cut["prod"].get("name") or ""
        lines, size = rc.fit_multiline(d, line, W - PAD * 2, 1, 84, 52, 900)
        yy = 1460
        rc.draw_lines(d, lines, PAD, yy, size * 1.12, WHITE, size, 900, "left")
        d.text((PAD, 1600), sp.get("note") or (cut["prod"].get("store") or ""),
               font=rc.get_fonts().get(28, 600), fill=(255, 255, 255, 220), anchor="la")
        return img

    # fb_cta
    if cut.get("prep") is not None:
        img = cut["prep"].crop(1.08, 0.5, 0.5).convert("RGB").filter(ImageFilter.GaussianBlur(22))
    else:
        img = Image.new("RGB", (W, H), (30, 6, 14))
    overlay = flat_layer((W, H), (24, 0, 10), 0.72)
    img = rr.composite(img, overlay)
    d = ImageDraw.Draw(img, "RGBA")
    logo_light(d, opts.handle, opts.brand)
    kw = cut["keyword"]
    a = smooth(u / 0.2)
    rise = int((1 - a) * 26)

    def paint(d2):
        y = 620 + rise
        sdraw(d2, (W / 2, y), cut["spec"].get("head") or "댓글 남기고 링크 받기", 58, WHITE, anchor="mm", weight=900)
        y += 128
        label = "[%s]" % kw
        f = rc.get_fonts().get(100, 900)
        tw = d2.textlength(label, font=f)
        bw, bh = tw + 110, 168
        d2.rounded_rectangle([W / 2 - bw / 2, y, W / 2 + bw / 2, y + bh], radius=bh / 2,
                             fill=(255, 255, 255, 26), outline=(255, 255, 255, 220), width=4)
        d2.text((W / 2, y + bh / 2 + 2), label, font=f, fill=WHITE, anchor="mm")
        y += bh + 62
        sdraw(d2, (W / 2, y), "댓글에 남기면 DM으로 링크를 보내요", 42, WHITE, anchor="mm", weight=800)
        y += 150
        sdraw(d2, (W / 2, y), opts.handle, 60, WHITE, anchor="mm", weight=900)
        d2.text((W / 2, y + 68), opts.hub_label, font=rc.get_fonts().get(28, 600),
                fill=(255, 255, 255, 226), anchor="mm")

    return rr.with_alpha(img, a if a > 0.004 else 1.0, paint)


# ---------------------------------------------------------------------------
# ② 비교·랭킹형 (compare_rank)
# ---------------------------------------------------------------------------
CR_HERO = (PAD, 470, W - PAD, 1210)                 # 952 × 740
CR_THUMB = 150


def cr_build(piece, products, opts, accent, state):
    spec = piece.get("theme_spec") or {}
    ispecs = list(spec.get("items") or [])
    while len(ispecs) < len(products):
        ispecs.append({})
    cuts = [{"kind": "cr_overview", "dur": 2.4, "spec": spec, "products": products, "ispecs": ispecs,
             "thumbs": [photo_only(state, p, (0, 0, CR_THUMB, CR_THUMB), zmax=1.08) for p in products]}]
    for i, (prod, sp) in enumerate(zip(products, ispecs), 1):
        prep = photo_only(state, prod, CR_HERO, zmax=1.16)
        cuts.append({"kind": "cr_item", "dur": 2.4, "prep": prep, "prod": prod, "spec": sp,
                     "idx": i, "total": len(products), "keyword": opts.keyword,
                     "thumbs": cuts[0]["thumbs"], "ispecs": ispecs, "products": products})
    cuts.append({"kind": "cr_close", "dur": 2.4, "keyword": opts.keyword,
                 "spec": spec.get("closing") or {}, "thumbs": cuts[0]["thumbs"],
                 "ispecs": ispecs, "products": products})
    return cuts


def _cr_thumb_img(prep, size=CR_THUMB):
    return prep.crop(1.0, 0.5, 0.5).resize((size, size), Image.LANCZOS)


def cr_scene(cut, u, opts, accent):
    kind = cut["kind"]
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img, "RGBA")
    if kind == "cr_overview":
        spec = cut["spec"]
        rr.draw_logo(d, opts.handle, opts.brand, accent)
        d.line([(PAD, 332), (W - PAD, 332)], fill=HAIR, width=2)
        tracked(d, PAD, 398, spec.get("kicker") or "COMPARE & RANK", 24, accent, tracking=4.0)
        lines = (spec.get("title") or "키티 3종\nTOP 3").split("\n")
        y = 432
        size = 104
        for ln in lines:
            sdraw(d, (PAD, y), ln, size, INK, anchor="la", weight=900)
            y += int(size * 1.16)
        y += 6
        if spec.get("sub"):
            d.text((PAD, y), spec["sub"], font=rc.get_fonts().get(34, 500), fill=SUB, anchor="la")
        n = len(cut["products"])
        gap = 18
        cw = (W - PAD * 2 - gap * (n - 1)) // n
        top = 760
        ch = 760
        for i, (prod, sp, th) in enumerate(zip(cut["products"], cut["ispecs"], cut["thumbs"]), 1):
            x1 = PAD + (i - 1) * (cw + gap)
            cur = (i == 1)
            d.rounded_rectangle([x1, top, x1 + cw, top + ch], radius=28,
                                fill=(255, 246, 249) if cur else (250, 249, 249),
                                outline=rgba(accent, 0.55 if cur else 0.14), width=4 if cur else 2)
            d.ellipse([x1 + 20, top + 20, x1 + 108, top + 108], fill=accent if cur else (235, 230, 231))
            d.text((x1 + 64, top + 62), "%d" % i, font=rc.get_fonts().get(48, 900),
                   fill=WHITE if cur else SUB, anchor="mm")
            tracked(d, x1 + cw - 20, top + 66, sp.get("rank_tag") or ("TOP %d" % i), 20, accent if cur else MUTED,
                    tracking=2.2, anchor="r")
            timg = _cr_thumb_img(th, cw - 36)
            img.paste(timg, (x1 + 18, top + 124), rr.rounded_mask(timg.size, 18))
            nm_lines, nsz = rc.fit_multiline(d, sp.get("short") or prod.get("name") or "", cw - 36, 3, 32, 22, 800)
            rc.draw_lines(d, nm_lines, x1 + 18, top + 124 + timg.size[1] + 18, nsz * 1.26, INK, nsz, 800, "left")
            d.text((x1 + 18, top + ch - 52), rc.ellipsize(d, sp.get("key") or "", cw - 36, 24, 600),
                   font=rc.get_fonts().get(24, 600), fill=accent, anchor="la")
        d.text((W / 2, 1596), "사진을 눌러 저장해 두고 천천히 비교해 보세요", font=rc.get_fonts().get(28, 600),
               fill=MUTED, anchor="mm")
        # 첫 컷이 정지 화면이 되지 않게 아주 천천히 밀어 넣는다(0초 프레임은 그대로 완성)
        return rr.push_in(img, 1.0 + 0.075 * smooth(u / 0.92))

    if kind == "cr_item":
        sp = cut["spec"]
        rr.draw_logo(d, opts.handle, opts.brand, accent)
        d.text((W - PAD, LOGO_TOP + 16), "%02d / %02d" % (cut["idx"], cut["total"]),
               font=rc.get_fonts().get(30, 800), fill=accent, anchor="rm")
        d.line([(PAD, 332), (W - PAD, 332)], fill=HAIR, width=2)
        # 상단: TOP n + 상품명
        rank = "TOP %d" % cut["idx"]
        hgt = rc.pill(d, rank, PAD, 360, size=30, weight=800, fill=accent, color=WHITE, pad_y=12)
        nm_lines, nsz = rc.fit_multiline(d, cut["prod"].get("name") or "", W - PAD * 2, 2, 54, 34, 900)
        rc.draw_lines(d, nm_lines, PAD, 360 + hgt + 16, nsz * 1.16, INK, nsz, 900, "left")
        t = smooth(u)
        crop = cut["prep"].crop(1.02 + 0.08 * t, 0.5, 0.46 + 0.05 * t)
        img.paste(crop, (CR_HERO[0], CR_HERO[1]), rr.rounded_mask(crop.size, 28))
        d = ImageDraw.Draw(img, "RGBA")
        d.rounded_rectangle(CR_HERO, radius=28, outline=rgba(accent, 0.25), width=2)
        # 하단: 검증 항목 표 + 3종 비교 스트립
        y = 1240
        rows = sp.get("rows") or []
        for label, value in rows[:3]:
            d.rounded_rectangle([PAD, y + 6, PAD + 10, y + 46], radius=4, fill=accent)
            d.text((PAD + 28, y + 4), label, font=rc.get_fonts().get(26, 700), fill=MUTED, anchor="la")
            d.text((PAD + 230, y), rc.ellipsize(d, value, W - PAD * 2 - 240, 34, 800),
                   font=rc.get_fonts().get(34, 800), fill=INK, anchor="la")
            y += 60
        sy = 1480
        n = cut["total"]
        gap = 16
        sw = (W - PAD * 2 - gap * (n - 1)) // n
        for i, (prod, isp, th) in enumerate(zip(cut["products"], cut["ispecs"], cut["thumbs"]), 1):
            sx = PAD + (i - 1) * (sw + gap)
            cur = (i == cut["idx"])
            d.rounded_rectangle([sx, sy, sx + sw, sy + 132], radius=20,
                                fill=(255, 240, 245) if cur else (248, 247, 247),
                                outline=accent if cur else rgba(INK, 0.12), width=3 if cur else 1)
            timg = _cr_thumb_img(th, 100)
            img.paste(timg, (sx + 16, sy + 16), rr.rounded_mask(timg.size, 14))
            d = ImageDraw.Draw(img, "RGBA")
            d.text((sx + 128, sy + 34), "%d" % i, font=rc.get_fonts().get(30, 900),
                   fill=accent if cur else MUTED, anchor="lm")
            d.text((sx + 128, sy + 82), rc.ellipsize(d, isp.get("key") or "", sw - 140, 22, 700),
                   font=rc.get_fonts().get(22, 700), fill=INK if cur else SUB, anchor="lm")
        d.text((W - PAD, 1640), "댓글 [%s] → DM 링크" % cut["keyword"], font=rc.get_fonts().get(28, 800),
               fill=accent, anchor="rm")
        return img

    # cr_close
    spec = cut["spec"]
    rr.draw_logo(d, opts.handle, opts.brand, accent)
    d.line([(PAD, 332), (W - PAD, 332)], fill=HAIR, width=2)
    tracked(d, PAD, 398, spec.get("kicker") or "CHECKLIST", 24, accent, tracking=4.0)
    sdraw(d, (PAD, 430), spec.get("title") or "이럴 때 고르세요", 76, INK, anchor="la", weight=900)
    a = smooth(u / 0.2)
    rise = int((1 - a) * 24)

    def paint(d2):
        y = 590 + rise
        for i, (prod, isp) in enumerate(zip(cut["products"], cut["ispecs"]), 1):
            d2.rounded_rectangle([PAD, y, W - PAD, y + 148], radius=24, fill=(255, 247, 249),
                                 outline=rgba(accent, 0.22), width=2)
            d2.ellipse([PAD + 24, y + 38, PAD + 96, y + 110], fill=accent)
            d2.text((PAD + 60, y + 74), "%d" % i, font=rc.get_fonts().get(36, 900), fill=WHITE, anchor="mm")
            d2.text((PAD + 122, y + 30), rc.ellipsize(d2, isp.get("when") or isp.get("short") or "", W - PAD * 2 - 150, 34, 800),
                    font=rc.get_fonts().get(34, 800), fill=INK, anchor="la")
            d2.text((PAD + 122, y + 82), rc.ellipsize(d2, isp.get("pick") or (prod.get("name") or ""), W - PAD * 2 - 150, 27, 600),
                    font=rc.get_fonts().get(27, 600), fill=SUB, anchor="la")
            y += 164
        y += 40
        d2.text((W / 2, y), "댓글에", font=rc.get_fonts().get(30, 700), fill=MUTED, anchor="mm")
        y += 66
        label = "[%s]" % cut["keyword"]
        f = rc.get_fonts().get(76, 900)
        tw = d2.textlength(label, font=f)
        bw, bh = tw + 96, 122
        d2.rounded_rectangle([W / 2 - bw / 2, y, W / 2 + bw / 2, y + bh], radius=bh / 2, fill=rgba(accent, 0.07),
                             outline=rgba(accent, 0.7), width=4)
        d2.text((W / 2, y + bh / 2 + 2), label, font=f, fill=accent, anchor="mm")
        y += bh + 44
        d2.text((W / 2, y), "남기면 DM으로 구매 링크를 보내 드려요", font=rc.get_fonts().get(34, 700), fill=INK,
                anchor="mm")
        y += 120
        sdraw(d2, (W / 2, y), opts.handle, 50, INK, anchor="mm", weight=900)
        d2.text((W / 2, y + 60), opts.hub_label, font=rc.get_fonts().get(28, 600), fill=SUB, anchor="mm")

    return rr.with_alpha(img, a if a > 0.004 else 1.0, paint)


# ---------------------------------------------------------------------------
# 씬 디스패치 · 빌드 디스패치
# ---------------------------------------------------------------------------
SCENES = {
    "qh_hook": qh_scene, "qh_item": qh_scene, "qh_cta": qh_scene,
    "we_cover": we_scene, "we_item": we_scene, "we_close": we_scene,
    "fb_cover": fb_scene, "fb_item": fb_scene, "fb_cta": fb_scene,
    "cr_overview": cr_scene, "cr_item": cr_scene, "cr_close": cr_scene,
}
BUILDERS = {
    "question_hook": qh_build, "white_editorial": we_build,
    "fullbleed": fb_build, "compare_rank": cr_build,
}


def build_cuts(piece, theme, opts, accent, state):
    products = rr.pack_products(piece)[:4]
    return BUILDERS[theme](piece, products, opts, accent, state)


# ---------------------------------------------------------------------------
# 프레임 → MP4
# ---------------------------------------------------------------------------
def render_frames(cuts, opts, accent, frames_dir, flash=True):
    frames_dir.mkdir(parents=True, exist_ok=True)
    bounds = []
    acc = 0.0
    for c in cuts:
        acc += float(c["dur"])
        bounds.append(round(acc, 4))
    total_dur = acc
    total_frames = int(round(total_dur * FPS))
    white = Image.new("RGB", (W, H), WHITE)

    for f in range(total_frames):
        t = f / FPS
        ci = 0
        while ci < len(cuts) - 1 and t >= bounds[ci] - 1e-6:
            ci += 1
        start = 0.0 if ci == 0 else bounds[ci - 1]
        dur = float(cuts[ci]["dur"])
        u = clamp((t - start) / dur)
        cut = cuts[ci]
        img = SCENES[cut["kind"]](cut, u, opts, accent)
        if img.mode != "RGB":
            img = img.convert("RGB")
        d = ImageDraw.Draw(img, "RGBA")
        rr.draw_progress(d, (f + 1) / total_frames, accent)
        local = f - int(round(start * FPS))
        if flash and ci > 0 and local in (0, 1):
            img = Image.blend(img, white, 0.45 if local == 0 else 0.16)
        img.save(frames_dir / ("%05d.jpg" % (f + 1)), "JPEG", quality=95, subsampling=2, optimize=False)
    return total_frames, total_dur, [bounds[i] for i in range(len(bounds) - 1)]


def verify_video(path, cut_durs, boundary_times, check_dir=None):
    path = pathlib.Path(path)
    report = {"file": str(path), "ok": True, "problems": []}
    if not path.exists():
        return {"file": str(path), "ok": False, "problems": ["파일 없음"]}
    info = rr.probe(path)
    video = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    audio = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    dur = float(info["format"].get("duration") or 0)
    report["size"] = [video.get("width"), video.get("height")] if video else None
    report["vcodec"] = video.get("codec_name") if video else None
    report["pix_fmt"] = video.get("pix_fmt") if video else None
    report["fps"] = video.get("r_frame_rate") if video else None
    report["acodec"] = audio.get("codec_name") if audio else None
    report["duration"] = round(dur, 3)
    report["bytes"] = path.stat().st_size

    def bad(msg):
        report["ok"] = False
        report["problems"].append(msg)

    total = sum(cut_durs)
    if not video:
        bad("비디오 스트림 없음")
    else:
        if (video.get("width"), video.get("height")) != (W, H):
            bad("해상도 %sx%s (기대 %dx%d)" % (video.get("width"), video.get("height"), W, H))
        if video.get("codec_name") != "h264":
            bad("비디오 코덱 %s (기대 h264)" % video.get("codec_name"))
        if video.get("pix_fmt") != "yuv420p":
            bad("픽셀 포맷 %s (기대 yuv420p)" % video.get("pix_fmt"))
    if not audio:
        bad("오디오 스트림 없음")
    elif audio.get("codec_name") != "aac":
        bad("오디오 코덱 %s (기대 aac)" % audio.get("codec_name"))
    if not (MIN_DURATION <= dur <= MAX_DURATION):
        bad("길이 %.2f초 (기대 %g~%g초)" % (dur, MIN_DURATION, MAX_DURATION))
    if abs(dur - total) > 0.1:
        bad("총 길이 %.2f초 ≠ 컷 합 %.2f초" % (dur, total))

    if check_dir is None:
        check_dir = path.parent / (path.stem + "-check")
    check_dir.mkdir(parents=True, exist_ok=True)
    marks = [0.0, 0.5, max(1.0, dur * 0.45), dur - 0.35]
    stills = [str(rr.still(path, min(t, max(0.0, dur - 0.05)),
                           check_dir / ("frame-%d-%.1fs.jpg" % (i, t))))
              for i, t in enumerate(marks, 1)]
    report["stills"] = stills

    with Image.open(stills[0]) as first_im:
        gray = first_im.convert("L")
        hist = gray.histogram()
        total_px = gray.size[0] * gray.size[1]
        mean = ImageStat.Stat(gray).mean[0]
        ink = sum(hist[:200]) / total_px
    report["first_frame"] = {"file": pathlib.Path(stills[0]).name, "mean": round(mean, 2),
                             "ink_ratio": round(ink, 4)}
    if mean > 248 or ink < 0.02:
        bad("0초 첫 프레임이 백지에 가깝습니다(휘도 %.1f · 잉크 %.2f%%)" % (mean, ink * 100))

    cover = path.parent / (path.stem + "-cover.jpg")
    report["cover"] = str(cover) if cover.exists() else None
    if not cover.exists():
        bad("커버 이미지 없음(%s)" % cover.name)
    else:
        with Image.open(cover) as cover_im:
            report["cover_size"] = list(cover_im.size)
            if tuple(cover_im.size) != (W, H):
                bad("커버 이미지 해상도 %s (기대 %dx%d)" % (cover_im.size, W, H))
            cg = cover_im.convert("L")
            ch = cg.histogram()
            ct = cg.size[0] * cg.size[1]
            cmean = ImageStat.Stat(cg).mean[0]
            cink = sum(ch[:200]) / ct
        report["cover_stats"] = {"mean": round(cmean, 2), "ink_ratio": round(cink, 4)}
        if cmean > 248 or cink < 0.02:
            bad("커버 이미지가 백지에 가깝습니다(휘도 %.1f · 잉크 %.2f%%)" % (cmean, cink * 100))

    # 모션 검사 — 첫 컷 안 0.4초 vs 0.8초
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="hk-reel-check-"))
    a = rr.still(path, 0.4, tmp / "a.jpg")
    b = rr.still(path, 0.8, tmp / "b.jpg")
    with Image.open(a) as ia, Image.open(b) as ib:
        diff = ImageStat.Stat(ImageChops.difference(ia.convert("L"), ib.convert("L"))).mean[0]
    report["motion_diff_0.4s"] = round(diff, 2)
    if diff < 1.5:
        bad("0.4초 간격 프레임 차이 %.2f — 사실상 정지 화면" % diff)
    shutil.rmtree(tmp, ignore_errors=True)

    # 컷 경계: 32×32 회색 프레임 간 평균 절대차로 경계 프레임에 장면 전환이 있는지 확인한다.
    # (화이트 배경 테마는 플래시가 보이지 않으므로 루마 플래시 대신 전환 차이로 검증한다)
    fr = frame_trace(path, box=32)
    report["frames"] = len(fr)
    expected_frames = int(round(total * FPS))
    if abs(len(fr) - expected_frames) > 2:
        bad("프레임 수 %d (기대 %d)" % (len(fr), expected_frames))
    df = [0.0] + [sum(abs(a - b) for a, b in zip(fr[i - 1], fr[i])) / float(len(fr[i]))
                  for i in range(1, len(fr))]
    marks_out = []
    bad_marks = []
    for i, bt in enumerate(boundary_times, 1):
        f = int(round(bt * FPS))
        if f >= len(df):
            marks_out.append({"at": round(bt, 2), "frame": f, "diff": None})
            bad_marks.append(i)
            continue
        window = df[max(0, f - 1):min(len(df), f + 3)]
        peak = max(window)
        peak_at = max(0, f - 1) + window.index(peak)
        m = {"at": round(bt, 2), "frame": f, "diff": round(peak, 1), "peak_frame": peak_at}
        marks_out.append(m)
        if peak < 6.0 or abs(peak_at - f) > 1:
            bad_marks.append(i)
    report["cut_timing"] = {"boundaries": marks_out, "ok": not bad_marks}
    if bad_marks:
        bad("컷 경계 전환이 확인되지 않음: %s" % bad_marks)
    report["check_dir"] = str(check_dir)
    return report


def frame_trace(path, box=32):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path),
                          "-vf", "scale=%d:%d:flags=area" % (box, box), "-pix_fmt", "gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    n = box * box
    return [raw[i:i + n] for i in range(0, len(raw) - n + 1, n)]


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------
def main(argv=None):
    ap = argparse.ArgumentParser(description="오늘의키티 릴스 — 디자인 테마 로테이션 렌더러")
    ap.add_argument("--item-json", required=True)
    ap.add_argument("--item-id", required=True)
    ap.add_argument("--theme", default="auto", choices=("auto",) + THEME_ORDER)
    ap.add_argument("--date", default=None)
    ap.add_argument("--out", default=str(HERE.parent / "assets" / "reels"))
    ap.add_argument("--handle", default=rr.DEFAULT_HANDLE)
    ap.add_argument("--brand", default=rr.DEFAULT_BRAND)
    ap.add_argument("--hub", default=rr.DEFAULT_HUB)
    ap.add_argument("--ambient", type=float, default=0.05)
    ap.add_argument("--bgm", default=None)
    ap.add_argument("--bgm-volume", type=float, default=0.5)
    ap.add_argument("--crf", type=int, default=20)
    ap.add_argument("--no-check", action="store_true")
    ap.add_argument("--json", action="store_true")
    opts = ap.parse_args(argv)

    pack = json.loads(pathlib.Path(opts.item_json).read_text(encoding="utf-8"))
    pieces = pack.get("pieces") or pack.get("items") or []
    piece = next((p for p in pieces if p.get("id") == opts.item_id), None)
    if piece is None:
        raise SystemExit("[x] 편을 찾을 수 없습니다: %s" % opts.item_id)
    theme = piece.get("reel_theme") if opts.theme == "auto" else opts.theme
    if theme not in THEMES:
        raise SystemExit("[x] 알 수 없는 테마입니다: %s (가능: %s)" % (theme, ", ".join(THEME_ORDER)))
    opts.date = opts.date or pack.get("date") or datetime.now(TZ).date().isoformat()
    opts.hub = opts.hub or pack.get("hub") or rr.DEFAULT_HUB
    opts.hub_label = re.sub(r"^https?://", "", opts.hub).rstrip("/")
    opts.keyword = rr.reel_keyword(piece)
    accent = rc.hex_rgb(rr.DEFAULT_ACCENT)

    all_products = rr.pack_products(piece)
    dev_issues = rc.dev_problems_for({"편": piece, "상품": all_products}, "릴스")
    if dev_issues:
        print("[x] 개발·내부 용어가 화면에 남아 있습니다 — 렌더를 멈춥니다.")
        for issue in dev_issues:
            print("   - %s" % issue)
        return 2

    # 실시간 가격 미기입 원칙 — 화면에 쓰는 문구(theme_spec·items)에 금액 표기가 있으면 멈춘다
    theme_blob = json.dumps(piece.get("theme_spec") or {}, ensure_ascii=False)
    price_hits = re.findall(r"\d[\d,]*\s*원(?!칙)", theme_blob)
    if price_hits:
        raise SystemExit("[x] theme_spec 에 금액 표기가 있습니다(실시간 가격 미기입 원칙): %s" % price_hits)

    cuts = build_cuts(piece, theme, opts, accent, {"images": {}})
    cut_durs = [float(c["dur"]) for c in cuts]
    total_dur = sum(cut_durs)
    if not (MIN_DURATION - 1e-6 <= total_dur <= MAX_DURATION + 1e-6):
        raise SystemExit("[x] 총 길이 %.2f초 — %g~%g초여야 합니다" % (total_dur, MIN_DURATION, MAX_DURATION))

    out_root = pathlib.Path(opts.out)
    out_dir = out_root if out_root.name == opts.date else out_root / opts.date
    out_path = out_dir / ("%s.mp4" % piece["id"])
    frames_dir = pathlib.Path(tempfile.mkdtemp(prefix="hk-reel-frames-"))
    frames_dir.mkdir(parents=True, exist_ok=True)

    total_frames, total_dur, boundaries = render_frames(cuts, opts, accent, frames_dir,
                                                       flash=(theme != "white_editorial"))
    rr.encode(frames_dir, out_path, total_dur, opts)
    shutil.rmtree(frames_dir, ignore_errors=True)
    cover_path = out_dir / ("%s-cover.jpg" % piece["id"])
    rr.still(out_path, 0.0, cover_path)

    spec = piece.get("theme_spec") or {}
    hook_summary = {}
    if theme == "question_hook":
        h = spec.get("hook") or {}
        hook_summary = {"main": " / ".join(h.get("lines") or []), "sub": h.get("sub") or "", "practical": ""}
    elif theme == "white_editorial":
        hook_summary = {"main": (spec.get("title") or "").replace("\n", " / "), "sub": spec.get("sub") or "",
                        "practical": ""}
    elif theme == "fullbleed":
        h = spec.get("hook") or {}
        hook_summary = {"main": " / ".join(h.get("lines") or []), "sub": h.get("sub") or "", "practical": ""}
    else:
        hook_summary = {"main": (spec.get("title") or "").replace("\n", " / "), "sub": spec.get("sub") or "",
                        "practical": ""}

    report = {
        "item": piece["id"], "title": piece.get("title"), "file": str(out_path), "cover": str(cover_path),
        "template": theme, "theme": theme, "template_label": THEMES[theme]["label"],
        "duration": round(total_dur, 3), "frames": total_frames, "fps": FPS, "size": [W, H],
        "cuts": len(cuts), "cut_kinds": [c["kind"] for c in cuts], "cut_seconds": cut_durs,
        "boundaries": boundaries,
        "keyword": opts.keyword, "hook": hook_summary,
        "products": [p.get("name") for p in all_products],
        "recommended_slot": piece.get("recommended_slot"), "growth_score": piece.get("growth_score"),
        "growth_reason": piece.get("growth_reason"),
        "bgm": opts.bgm,
        "audio": "bgm" if opts.bgm else "ambient(무음 방지)",
        "ok": True,
    }
    if not opts.no_check:
        check = verify_video(out_path, cut_durs, boundaries)
        report["verify"] = check
        report["ok"] = check["ok"]
    (out_dir / ("%s.json" % piece["id"])).write_text(json.dumps(report, ensure_ascii=False, indent=2),
                                                     encoding="utf-8")
    if opts.json:
        print(json.dumps(report, ensure_ascii=False))
    else:
        print("=" * 74)
        print("릴스(테마) · %s · %s" % (piece.get("id"), piece.get("title")))
        print("테마:", theme, THEMES[theme]["label"])
        print("컷:", " + ".join(report["cut_kinds"]), "→ %d컷 · %.2f초" % (len(cuts), total_dur))
        print("키워드:", opts.keyword)
        print("출력:", out_path)
        if "verify" in report:
            v = report["verify"]
            print("검증:", "통과" if v["ok"] else "실패 — " + "; ".join(v["problems"]))
            print("  %sx%s · %s/%s · %s · %.2fs" % (v["size"][0], v["size"][1], v["vcodec"], v["pix_fmt"],
                                                    v["acodec"], v["duration"]))
            print("  모션 차이:", v["motion_diff_0.4s"], "· 0초 프레임:", v["first_frame"])
            print("  컷 경계:", v["cut_timing"])
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
