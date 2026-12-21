#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
오늘의키티 릴스 — 10가지 매거진·룩북 테마 렌더러 (2026-12-20 확정)
====================================================================
사용자가 컨펌한 10가지 매거진·룩북 테마로 1080×1920(9:16) · 30fps · H.264/AAC 릴스를 만든다.

테마 10종 (THEME_ORDER 순서대로 로테이션 배정)
  1  editorial_white      매거진 에디토리얼   — 화이트 · 얇은 헤어라인 · 세리프 대형 제목 + 큰 무테두리 실사
  2  fullbleed_lookbook   풀블리드 룩북      — 100% 실사 화면 + 얇은 상하 스크림 + 화이트 산세리프 타이포
  3  split_collage        스플릿 3분할 콜라주 — 직각 2~3컷 그리드 + 미니멀 직각 인덱스 태그
  4  archive_film         아카이브 필름      — 크림 종이 · 화이트 인화 사진 프레임 · 감성 세리프 + 모노 캡션
  5  bold_red_poster      볼드 레드 포스터   — 시그니처 레드 바탕 · 초대형 화이트 타이포 + 화이트 보더 실사
  6  mono_black           모노 블랙 럭셔리   — 매트 블랙 · 얇은 실버/화이트 라인 · 갤러리 컷 실사
  7  dual_spread          2단 매거진 스프레드 — 상단 실사 55% + 하단 화이트 텍스트 블록(왼쪽 큰 넘버 + 오른쪽 설명)
  8  soft_ivory           소프트 아이보리 에디트 — 연한 아이보리/블러쉬 단색 · 버건디·차콜 타이포 · 직각 사진 컷
  9  catalog_index        카탈로그 인덱스    — 상단 스펙 인덱스 라인(ITEM / STORE / KEYWORD) + 큰 제품 컷 + 하단 요약
 10  journal_press        저널 헤드라인      — 오프화이트 · 굵은 상하 더블 라인 + 신문 헤드라인형 명사 제목 + 실사 컷

공통 절대 규칙
- 둥근 알약 배지 0개, 뻔한 그라데이션 박스 0개, 개발 용어(data.json 등) 노출 0건
- 실시간 가격 미기입(기존 캡션/메타 팩트 유지), 1080×1920 9:16, 30fps, H.264 + AAC(무음 방지 앰비언트)
- 인스타 상하 안전영역(상단 125px · 하단 250px) 준수 — 글자·선은 y 126~1668 안에만
- 실사 사진은 크게 시원하게, 제목은 명사형
- 0초 첫 프레임부터 완성(백지 금지), 확대(캔 번스)는 사진 레이어에

사용법
------
    PYTHONPATH=. python3 tools/render_reels_10themes.py \
        --item-json insta-pack-2026-12-19-04.json --item-id pack-1219-04-diary \
        --theme bold_red_poster --date 2026-12-19 --out assets/reels

    # 여러 편 일괄(맨 위 plan.json: [{"item_json":..., "item_id":..., "theme":..., "date":...}, ...])
    python3 tools/render_reels_10themes.py --manifest plan.json --out assets/reels --jobs 3
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from zoneinfo import ZoneInfo

os.environ.setdefault("HK_FONT_REGULAR", "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf")

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageStat  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent
for _p in (str(HERE), str(REPO)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import render_cards as rc  # noqa: E402
import render_reels as rr  # noqa: E402

TZ = ZoneInfo("Asia/Seoul")
W, H, FPS = 1080, 1920, 30
SAFE_TOP, SAFE_BOTTOM = 125, 1670          # 인스타 상단 125px · 하단 250px 안전영역
TOP, BOTTOM = 132, 1654                    # 글자·선 기준 안전 영역
PAD = 64
FRAME_TMP = pathlib.Path(os.environ.get("HK10_FRAMES_ROOT", "/workspace/tmp/hk10_work/frames"))

SERIF_PATH = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.ttf"
MONO_PATH = "/usr/share/fonts/pickle-hwp/NotoSansMonoCJKkr-Regular.ttf"

WHITE = (255, 255, 255)
INK = (17, 17, 17)
SUB = (102, 102, 102)
MUTED = (150, 150, 150)
RED = (217, 4, 41)                         # #D90429
PINK_LINE = (255, 143, 163)                # #FF8FA3
CREAM = (244, 241, 234)                    # #F4F1EA
CREAM_INK = (28, 27, 25)
CREAM_MONO = (110, 106, 99)
CREAM_LINE = (220, 215, 205)
BLACK = (17, 17, 17)                       # #111111
SILVER = (201, 201, 201)
IVORY = (253, 247, 248)                    # #FDF7F8
BURGUNDY = (122, 28, 51)                   # #7A1C33
CHARCOAL = (43, 35, 38)
IVORY_LINE = (227, 207, 211)
JOURNAL = (250, 249, 246)                  # #FAF9F6
J_INK = (20, 20, 20)

THEMES = {
    "editorial_white":    {"idx": 1,  "label": "매거진 에디토리얼",        "en": "EDITORIAL WHITE"},
    "fullbleed_lookbook": {"idx": 2,  "label": "풀블리드 룩북",           "en": "FULL-BLEED LOOKBOOK"},
    "split_collage":      {"idx": 3,  "label": "스플릿 3분할 콜라주",      "en": "SPLIT COLLAGE"},
    "archive_film":       {"idx": 4,  "label": "아카이브 필름",           "en": "ARCHIVE FILM"},
    "bold_red_poster":    {"idx": 5,  "label": "볼드 레드 포스터",        "en": "BOLD RED POSTER"},
    "mono_black":         {"idx": 6,  "label": "모노 블랙 럭셔리",        "en": "MONO BLACK"},
    "dual_spread":        {"idx": 7,  "label": "2단 매거진 스프레드",     "en": "DUAL SPREAD"},
    "soft_ivory":         {"idx": 8,  "label": "소프트 아이보리 에디트",  "en": "SOFT IVORY EDIT"},
    "catalog_index":      {"idx": 9,  "label": "카탈로그 인덱스",         "en": "CATALOG INDEX"},
    "journal_press":      {"idx": 10, "label": "저널 헤드라인",           "en": "JOURNAL PRESS"},
}
THEME_ORDER = tuple(THEMES)

MIN_DURATION, MAX_DURATION = 7.0, 18.0
PER_CUT = 2.4

# ---------------------------------------------------------------------------
# 안전영역 검사(렌더 전 프리뷰 패스에서 켠다)
# ---------------------------------------------------------------------------
SAFE_CHECK = False
VIOLATIONS: list[dict] = []
SAFE_RECT = (28, 126, W - 28, 1668)


def _check_bb(bb, tag):
    if not SAFE_CHECK:
        return
    x1, y1, x2, y2 = bb
    if x1 < SAFE_RECT[0] or y1 < SAFE_RECT[1] or x2 > SAFE_RECT[2] or y2 > SAFE_RECT[3]:
        VIOLATIONS.append({"tag": str(tag)[:28], "bbox": [round(v, 1) for v in bb]})


# ---------------------------------------------------------------------------
# 폰트 · 텍스트 유틸
# ---------------------------------------------------------------------------
_SERIF_CACHE: dict[int, ImageFont.FreeTypeFont] = {}
_MONO_CACHE: dict[int, ImageFont.FreeTypeFont] = {}


def serif_font(size):
    size = max(8, int(round(size)))
    if size not in _SERIF_CACHE:
        _SERIF_CACHE[size] = ImageFont.truetype(SERIF_PATH, size)
    return _SERIF_CACHE[size]


def mono_font(size):
    size = max(8, int(round(size)))
    if size not in _MONO_CACHE:
        _MONO_CACHE[size] = ImageFont.truetype(MONO_PATH, size)
    return _MONO_CACHE[size]


def _draw(d, xy, txt, font, fill, anchor="la", sw=0, tag=""):
    bb = d.textbbox(xy, txt, font=font, anchor=anchor, stroke_width=sw)
    _check_bb(bb, tag or txt)
    d.text(xy, txt, font=font, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=fill)
    return bb


def st(d, xy, txt, size, fill, anchor="la", weight=800, tag=""):
    """산세리프(Noto Sans CJK KR) + 외곽선 굵기."""
    if not txt:
        return None
    f = rc.get_fonts().get(size, weight)
    sw = rc.Fonts.stroke_for(size, weight) if weight >= 700 else 0
    return _draw(d, xy, txt, f, fill, anchor, sw, tag)


def sft(d, xy, txt, size, fill, anchor="la", weight=700, tag=""):
    """명조(Noto Serif CJK KR) + 옅은 외곽선."""
    if not txt:
        return None
    f = serif_font(size)
    sw = max(1, int(round(size * (0.020 if weight >= 800 else 0.013)))) if weight >= 700 else 0
    return _draw(d, xy, txt, f, fill, anchor, sw, tag)


def mt(d, x, y, txt, size, fill, anchor="l", tracking=2.0, tag=""):
    """자간 넓힌 모노 캡션. y 는 기준선(baseline)."""
    if not txt:
        return 0.0
    f = mono_font(size)
    total = sum(d.textlength(ch, font=f) for ch in txt) + tracking * max(0, len(txt) - 1)
    if anchor == "r":
        x -= total
    elif anchor == "m":
        x -= total / 2
    if SAFE_CHECK:
        _check_bb((x, y - size * 1.05, x + total, y + size * 0.38), tag or txt)
    cx = x
    for ch in txt:
        d.text((cx, y), ch, font=f, fill=fill, anchor="ls")
        cx += d.textlength(ch, font=f) + tracking
    return total


def clamp(v, lo=0.0, hi=1.0):
    return max(lo, min(hi, v))


def smooth(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


def kzoom(u, amp, base=1.0):
    """캔 번스 확대 — 초반부터 움직이는 완만한 곡선(0.4~0.8초 구간 모션 보장)."""
    return base + amp * (clamp(u) ** 0.8)


def wrap_with(d, txt, font, max_w):
    txt = (txt or "").replace("\n", " ").strip()
    if not txt:
        return [""]
    lines, cur = [], ""
    for word in txt.split(" "):
        cand = word if not cur else cur + " " + word
        if d.textlength(cand, font=font) <= max_w:
            cur = cand
        else:
            if cur:
                lines.append(cur)
            cur = word
            while d.textlength(cur, font=font) > max_w and len(cur) > 1:
                n = len(cur)
                while n > 1 and d.textlength(cur[:n], font=font) > max_w:
                    n -= 1
                lines.append(cur[:n])
                cur = cur[n:]
    if cur:
        lines.append(cur)
    return lines or [""]


def _ellipsize_font(d, txt, font, max_w):
    txt = str(txt or "")
    if d.textlength(txt, font=font) <= max_w:
        return txt
    cut = txt
    while cut and d.textlength(cut + "…", font=font) > max_w:
        cut = cut[:-1]
    return (cut + "…") if cut else ""


def fit_font(d, txt, font_fn, max_w, max_size, min_size=28, max_lines=1, step=2):
    """폰트 생성 함수를 받아 폭·줄수에 맞는 가장 큰 크기와 줄 목록을 돌려준다."""
    s = max_size
    while s > min_size:
        lines = wrap_with(d, txt, font_fn(s), max_w)
        if len(lines) <= max_lines:
            return lines, s
        s -= step
    f = font_fn(min_size)
    lines = wrap_with(d, txt, f, max_w)[:max_lines]
    lines[-1] = _ellipsize_font(d, lines[-1], f, max_w)
    return lines, min_size


def fit_size_lines(d, lines, font_fn, max_w, max_size, min_size=28, step=2):
    s = max_size
    while s > min_size and any(d.textlength(ln, font=font_fn(s)) > max_w for ln in lines):
        s -= step
    return s


def fit_serif(d, txt, max_w, max_size, max_lines=1, min_size=30):
    return fit_font(d, txt, serif_font, max_w, max_size, min_size, max_lines)


def fit_sans(d, txt, max_w, max_size, max_lines=1, min_size=26, weight=800):
    return fit_font(d, txt, lambda s: rc.get_fonts().get(s, weight), max_w, max_size, min_size, max_lines)


def draw_lines_serif(d, lines, x, y, size, fill, anchor="la", gap=1.18, tag=""):
    yy = y
    for ln in lines:
        sft(d, (x, yy), ln, size, fill, anchor=anchor, tag=tag)
        yy += int(round(size * gap))
    return yy


def draw_lines_sans(d, lines, x, y, size, fill, weight=700, anchor="la", gap=1.22, tag=""):
    yy = y
    for ln in lines:
        st(d, (x, yy), ln, size, fill, anchor=anchor, weight=weight, tag=tag)
        yy += int(round(size * gap))
    return yy


# ---------------------------------------------------------------------------
# 사진 준비(무트림 커버 크롭 + 캔 번스)
# ---------------------------------------------------------------------------
class Prep:
    def __init__(self, photo, box, zmax=1.12):
        self.box = tuple(int(v) for v in box)
        bw, bh = self.box[2] - self.box[0], self.box[3] - self.box[1]
        src = photo.convert("RGB")
        k = max(bw / src.width, bh / src.height) * zmax
        self.base = src.resize((max(bw, int(round(src.width * k))), max(bh, int(round(src.height * k)))),
                               Image.Resampling.LANCZOS)
        self.zmax = zmax

    def crop(self, zoom=1.0, fx=0.5, fy=0.5):
        x1, y1, x2, y2 = self.box
        bw, bh = x2 - x1, y2 - y1
        zoom = clamp(zoom, 1.0, self.zmax)
        cw = min(self.base.width, max(bw, int(round(bw * self.zmax / zoom))))
        ch = min(self.base.height, max(bh, int(round(bh * self.zmax / zoom))))
        left = int(round((self.base.width - cw) * clamp(fx)))
        top = int(round((self.base.height - ch) * clamp(fy)))
        return self.base.crop((left, top, left + cw, top + ch)).resize((bw, bh), Image.Resampling.LANCZOS)


def _placeholder(box, name="", icon="🎀"):
    w, h = box[2] - box[0], box[3] - box[1]
    tile = rr.placeholder_tile((max(400, w), max(400, h)), name, icon)
    return tile


def make_prep(state, products, idx, box, zmax=1.12):
    prod = products[idx]
    photo = rc.load_photo(state, prod.get("image"))
    if photo is None:
        photo = _placeholder(box, prod.get("name") or "", "🎀")
    if photo.mode == "RGBA":
        bg = Image.new("RGB", photo.size, WHITE)
        bg.paste(photo, (0, 0), photo)
        photo = bg
    return Prep(photo, box, zmax)


# ---------------------------------------------------------------------------
# 공통 오버레이(세로 그라데이션 스크림)
# ---------------------------------------------------------------------------
_GRAD_CACHE: dict = {}


def v_scrim(y0, y1, a0, a1, color=(0, 0, 0)):
    key = (y0, y1, a0, a1, color)
    if key in _GRAD_CACHE:
        return _GRAD_CACHE[key]
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    r, g, b = color
    for y in range(max(0, int(y0)), min(H, int(y1))):
        t = (y - y0) / float(max(1, y1 - y0))
        a = int(round(255 * (a0 + (a1 - a0) * t)))
        d.line([(0, y), (W, y)], fill=(r, g, b, max(0, min(255, a))))
    _GRAD_CACHE[key] = layer
    return layer


def composite(img, layer):
    out = img.convert("RGBA")
    out.alpha_composite(layer)
    return out.convert("RGB")


def push_in(img, scale):
    if scale <= 1.0005:
        return img
    w, h = img.size
    nw, nh = int(round(w * scale)), int(round(h * scale))
    big = img.resize((nw, nh), Image.Resampling.LANCZOS)
    left, top = (nw - w) // 2, (nh - h) // 2
    return big.crop((left, top, left + w, top + h))


def paste_thumb(img, tile, box, border=None, width=0):
    x1, y1, x2, y2 = [int(v) for v in box]
    if tile.size != (x2 - x1, y2 - y1):
        tile = tile.resize((x2 - x1, y2 - y1), Image.Resampling.LANCZOS)
    img.paste(tile, (x1, y1))
    if border is not None and width:
        ImageDraw.Draw(img, "RGBA").rectangle([x1, y1, x2 - 1, y2 - 1], outline=border, width=width)


# ---------------------------------------------------------------------------
# 문맥(편 데이터 → 화면 문구)
# ---------------------------------------------------------------------------
class Ctx:
    def __init__(self, piece, products, opts):
        self.piece = piece
        self.products = products
        self.n = len(products)
        raw = (piece.get("cover_title") or piece.get("reel_hook") or piece.get("title") or "").strip()
        lines = [ln.strip() for ln in raw.split("\n") if ln.strip()]
        if not lines:
            lines = [piece.get("title") or ""]
        if len(lines) > 2:
            lines = [lines[0], " ".join(lines[1:])]
        self.title_lines = lines
        self.title_flat = " ".join(lines)
        self.sub = (piece.get("reel_hook_sub") or piece.get("subtitle") or "").strip()
        self.badge = (piece.get("badge") or "").strip()
        self.kw = opts.keyword
        self.handle = opts.handle
        self.hub_label = opts.hub_label
        self.date = opts.date
        self.day_dot = opts.date.replace("-", ".")
        self.month = opts.date[5:7] if len(opts.date) >= 7 else "12"
        self.bits = []
        for p in products:
            chip = (p.get("chip") or p.get("name") or "").strip()
            name = (p.get("name") or chip).strip()
            meta = (p.get("meta") or "").strip()
            desc = re.sub(r"\s*·\s*[^·]*(?:판매|단독|링크)\s*$", "", meta).strip() or meta
            store = (p.get("store") or "").strip()
            note = (store + " 판매") if store else ""
            self.bits.append({"chip": chip, "name": name, "meta": meta, "desc": desc,
                              "store": store, "note": note})

    def chip(self, i):
        return self.bits[i]["chip"]

    def name(self, i):
        return self.bits[i]["name"]

    def desc(self, i):
        return self.bits[i]["desc"]

    def store(self, i):
        return self.bits[i]["store"]

    def cta_dm(self):
        return "댓글 [%s] → DM 링크" % self.kw

    def store_note(self, i):
        return self.bits[i]["note"]


# ===========================================================================
# 1. 매거진 에디토리얼 (editorial_white)
# ===========================================================================
ED_PHOTO = (PAD, 540, W - PAD, 1570)          # 952 × 1030 (표지)
ED_ITEM_PHOTO = (PAD, 250, W - PAD, 1350)     # 952 × 1100 (상품 — 표지와 지면 구도를 다르게)


def ed_head(d, right):
    mt(d, PAD, 166, "TODAYKITTY.KR", 24, (85, 85, 85), tracking=2.2)
    mt(d, W - PAD, 166, right, 24, (85, 85, 85), anchor="r", tracking=2.2)
    d.line([(PAD, 186), (W - PAD, 186)], fill=INK, width=2)


def ed_foot(d, left, right, dline=(221, 221, 221)):
    d.line([(PAD, 1592), (W - PAD, 1592)], fill=dline, width=2)
    st(d, (PAD, 1610), left, 26, (68, 68, 68), weight=600)
    st(d, (W - PAD, 1610), right, 26, INK, anchor="ra", weight=800)


def build_editorial(ctx, state):
    right = "ISSUE %s · WINTER" % ctx.month
    cuts = [{
        "kind": "cover", "dur": PER_CUT,
        "prep": make_prep(state, ctx.products, 0, ED_PHOTO, zmax=1.40),
        "kicker": "01 / %s" % (ctx.badge or "EDIT"),
        "title_lines": ctx.title_lines, "sub": ctx.sub,
        "foot_l": "%s · %s" % (ctx.chip(0), ctx.store(0)),
        "foot_r": "댓글 [%s] → 링크" % ctx.kw, "right": right,
    }]
    for i in range(ctx.n):
        cuts.append({
            "kind": "item", "dur": PER_CUT, "idx": i,
            "prep": make_prep(state, ctx.products, i, ED_ITEM_PHOTO, zmax=1.30),
            "kicker": "%02d / %s" % (i + 2, ctx.chip(i)),
            "title": ctx.chip(i), "sub": ctx.desc(i),
            "foot_l": ctx.name(i), "foot_r": "댓글 [%s] → 링크" % ctx.kw, "right": right,
        })
    cuts.append({"kind": "close", "dur": PER_CUT, "right": right})
    return cuts


def scene_editorial(cut, u, ctx, opts):
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img, "RGBA")
    kind = cut["kind"]
    t = smooth(u)
    if kind == "cover":
        ed_head(d, cut["right"])
        mt(d, PAD, 238, cut["kicker"], 26, RED, tracking=2.0)
        size = fit_size_lines(d, cut["title_lines"], serif_font, W - PAD * 2, 82, 56)
        y = 262
        for ln in cut["title_lines"]:
            sft(d, (PAD - 2, y), ln, size, INK, weight=700)
            y += int(round(size * 1.18))
        st(d, (PAD, y + 8), _ellipsize_font(d, cut["sub"], rc.get_fonts().get(30, 600), W - PAD * 2), 30, SUB, weight=600)
        ph = cut["prep"].crop(kzoom(u, 0.34), 0.5, 0.5)
        img.paste(ph, (ED_PHOTO[0], ED_PHOTO[1]))
        d = ImageDraw.Draw(img, "RGBA")
        ed_foot(d, cut["foot_l"], cut["foot_r"])
        return img
    if kind == "item":
        ed_head(d, cut["right"])
        mt(d, PAD, 238, cut["kicker"], 26, RED, tracking=2.0)
        fx = 0.46 if cut["idx"] % 2 == 0 else 0.54
        ph = cut["prep"].crop(kzoom(u, 0.26, 1.02), fx, 0.5)
        img.paste(ph, (ED_ITEM_PHOTO[0], ED_ITEM_PHOTO[1]))
        d = ImageDraw.Draw(img, "RGBA")
        lines, size = fit_serif(d, cut["title"], W - PAD * 2, 76, 1, 46)
        sft(d, (PAD - 2, 1366), lines[0], size, INK, weight=700)
        st(d, (PAD, 1366 + int(size * 1.2) + 4),
           _ellipsize_font(d, cut["sub"], rc.get_fonts().get(29, 600), W - PAD * 2), 29, SUB, weight=600)
        ed_foot(d, _ellipsize_font(d, cut["foot_l"], rc.get_fonts().get(26, 600), 540), cut["foot_r"])
        return img
    # close
    ed_head(d, cut["right"])
    mt(d, PAD, 238, "SAVE FOR LATER", 26, RED, tracking=2.0)
    y = 268
    for ln in ("저장해 두고", "천천히 골라 봐"):
        sft(d, (PAD - 2, y), ln, 86, INK, weight=700)
        y += int(round(86 * 1.16))
    d.line([(PAD, y + 12), (W - PAD, y + 12)], fill=(120, 120, 120), width=2)
    y += 46
    for i in range(ctx.n):
        sft(d, (PAD - 2, y), "%02d" % (i + 1), 40, RED, weight=700)
        st(d, (PAD + 78, y + 2), ctx.chip(i), 34, INK, weight=800)
        st(d, (W - PAD, y + 8), ctx.store(i), 24, MUTED, anchor="ra", weight=600)
        st(d, (PAD + 78, y + 42), _ellipsize_font(d, ctx.name(i), rc.get_fonts().get(24, 600), W - PAD * 2 - 90),
           24, (110, 110, 110), weight=600)
        y += 92
    d.line([(PAD, y + 4), (W - PAD, y + 4)], fill=(120, 120, 120), width=2)
    y = max(y + 44, 1040)
    st(d, (PAD, y), "댓글에", 32, SUB, weight=600)
    st(d, (PAD, y + 46), "[%s]" % ctx.kw, 66, INK, weight=900)
    st(d, (PAD, y + 152), "남기면 DM으로 구매 링크를 보내 드려요", 32, INK, weight=700)
    mt(d, PAD, y + 222, "@todaykitty.kr · todaykitty.kr", 24, (85, 85, 85), tracking=1.4)
    ed_foot(d, "TODAYKITTY.KR", cut["right"])
    return push_in(img, 1.0 + 0.025 * t)


# ===========================================================================
# 2. 풀블리드 룩북 (fullbleed_lookbook)
# ===========================================================================
FB_FULL = (0, 0, W, H)


def fb_header(d, right):
    st(d, (PAD, 140), "@TODAYKITTY.KR", 24, WHITE, weight=800)
    st(d, (W - PAD, 140), right, 24, WHITE, anchor="ra", weight=800)


def build_lookbook(ctx, state):
    cuts = [{
        "kind": "cover", "dur": PER_CUT,
        "prep": make_prep(state, ctx.products, 0, FB_FULL, zmax=1.32),
        "head": "LOOKBOOK · %s" % (ctx.badge or "KITTY"),
        "num": "ITEM 01 / %02d" % ctx.n, "title_lines": ctx.title_lines, "sub": ctx.sub,
        "foot_l": "댓글 [%s] → 판매처 DM" % ctx.kw, "foot_r": "todaykitty.kr",
    }]
    for i in range(ctx.n):
        cuts.append({
            "kind": "item", "dur": PER_CUT, "idx": i,
            "prep": make_prep(state, ctx.products, i, FB_FULL, zmax=1.28),
            "head": "LOOKBOOK · %s" % (ctx.badge or "KITTY"),
            "num": "ITEM %02d / %02d" % (i + 1, ctx.n),
            "title": ctx.chip(i), "name": ctx.name(i), "desc": ctx.desc(i),
            "foot_l": "댓글 [%s] → 판매처 DM" % ctx.kw,
            "foot_r": "%02d / %02d" % (i + 2, ctx.n + 2),
        })
    blur_prep = make_prep(state, ctx.products, ctx.n - 1, FB_FULL, zmax=1.0)
    cuts.append({"kind": "close", "dur": PER_CUT, "blur": blur_prep.crop(1.0, 0.5, 0.5).filter(ImageFilter.GaussianBlur(22)),
                 "head": "LOOKBOOK · %s" % (ctx.badge or "KITTY")})
    return cuts


def scene_lookbook(cut, u, ctx, opts):
    kind = cut["kind"]
    t = smooth(u)
    if kind == "close":
        img = cut["blur"].copy()
        img = composite(img, Image.new("RGBA", (W, H), (10, 0, 5, 178)))
        d = ImageDraw.Draw(img, "RGBA")
        fb_header(d, cut["head"])
        mt(d, W / 2, 470, "SAVE · SHARE · COMMENT", 26, (232, 232, 232), anchor="m", tracking=4.2)
        y = 516
        for ln in ("저장해 두고", "천천히 골라 봐"):
            st(d, (W / 2, y), ln, 86, WHITE, anchor="ma", weight=900)
            y += 104
        y += 10
        d.line([(PAD, y), (W - PAD, y)], fill=(255, 255, 255, 90), width=1)
        y += 26
        for i in range(ctx.n):
            st(d, (PAD, y), "%02d" % (i + 1), 28, (205, 205, 205), weight=800)
            st(d, (PAD + 70, y - 4), _ellipsize_font(d, "%s · %s" % (ctx.chip(i), ctx.store(i)),
                                                       rc.get_fonts().get(32, 700), W - PAD * 2 - 90),
               32, WHITE, weight=700)
            y += 58
        y += 22
        st(d, (W / 2, y + 40), "[%s]" % ctx.kw, 92, WHITE, anchor="ma", weight=900)
        y += 170
        st(d, (W / 2, y), "댓글 남기면 DM으로 구매 링크를 보내 드려요", 32, (235, 235, 235), anchor="ma", weight=700)
        st(d, (W / 2, y + 66), "@todaykitty.kr · todaykitty.kr", 26, (200, 200, 200), anchor="ma", weight=700)
        return img

    ph = cut["prep"].crop(kzoom(u, 0.22 if kind == "cover" else 0.18, 1.04 if kind == "cover" else 1.03), 0.5, 0.5)
    img = composite(ph, v_scrim(0, 440, 0.58, 0.0))
    img = composite(img, v_scrim(940, 1400, 0.0, 0.84))
    img = composite(img, v_scrim(1400, 1800, 0.84, 0.92))
    d = ImageDraw.Draw(img, "RGBA")
    fb_header(d, cut["head"])
    if kind == "cover":
        mt(d, PAD, 1218, cut["num"], 26, (232, 232, 232), tracking=2.6)
        size = fit_size_lines(d, cut["title_lines"], lambda s: rc.get_fonts().get(s, 900), W - PAD * 2, 86, 60)
        y = 1246
        for ln in cut["title_lines"]:
            st(d, (PAD, y), ln, size, WHITE, weight=900)
            y += int(round(size * 1.13))
        st(d, (PAD, y + 14), _ellipsize_font(d, cut["sub"], rc.get_fonts().get(30, 600), W - PAD * 2), 30,
           (235, 235, 235), weight=600)
        d.line([(PAD, 1500), (W - PAD, 1500)], fill=(255, 255, 255, 90), width=1)
        st(d, (PAD, 1516), cut["foot_l"], 28, WHITE, weight=800)
        mt(d, W - PAD, 1540, cut["foot_r"], 24, (235, 235, 235), anchor="r", tracking=1.2)
        return img
    # item
    mt(d, PAD, 1218, cut["num"], 26, (232, 232, 232), tracking=2.6)
    lines, size = fit_sans(d, cut["title"], W - PAD * 2, 82, 1, 50, 900)
    y = 1246
    for ln in lines:
        st(d, (PAD, y), ln, size, WHITE, weight=900)
        y += int(round(size * 1.13))
    st(d, (PAD, y + 8), _ellipsize_font(d, cut["name"], rc.get_fonts().get(30, 700), W - PAD * 2), 30,
       (236, 236, 236), weight=700)
    d2 = cut["desc"]
    if d2:
        st(d, (PAD, y + 52), _ellipsize_font(d, d2, rc.get_fonts().get(28, 600), W - PAD * 2), 28,
           (215, 215, 215), weight=600)
    d.line([(PAD, 1500), (W - PAD, 1500)], fill=(255, 255, 255, 90), width=1)
    st(d, (PAD, 1516), cut["foot_l"], 28, WHITE, weight=800)
    mt(d, W - PAD, 1540, cut["foot_r"], 24, (235, 235, 235), anchor="r", tracking=1.2)
    return img


# ===========================================================================
# 3. 스플릿 3분할 콜라주 (split_collage)
# ===========================================================================
SC_PAD = 56
SC_LEFT, SC_RIGHT = SC_PAD, W - SC_PAD
SC_W = SC_RIGHT - SC_LEFT                       # 968
SC_BIG = (SC_LEFT, 206, SC_RIGHT, 1090)        # 상품 컷 큰 타일 968 × 884
SC_GRID_TOP = 206
SC_GRID_BOTTOM = 1338


def sc_boxes(n):
    """표지 그리드 칸 — 3종: 1큰칸 + 2작은칸 / 4종: 2×2."""
    top, bot = SC_GRID_TOP, SC_GRID_BOTTOM
    if n <= 3:
        big = (SC_LEFT, top, SC_RIGHT, top + 600)
        gap = 12
        half = (SC_W - gap) // 2
        b2 = (SC_LEFT, top + 612, SC_LEFT + half, bot)
        b3 = (SC_LEFT + half + gap, top + 612, SC_RIGHT, bot)
        return [big, b2, b3][:max(1, n)] if n < 3 else [big, b2, b3]
    gap = 12
    half = (SC_W - gap) // 2
    row_h = (bot - top - gap) // 2
    return [
        (SC_LEFT, top, SC_LEFT + half, top + row_h),
        (SC_LEFT + half + gap, top, SC_RIGHT, top + row_h),
        (SC_LEFT, top + row_h + gap, SC_LEFT + half, bot),
        (SC_LEFT + half + gap, top + row_h + gap, SC_RIGHT, bot),
    ]


def sc_tag(d, img, box, text, ell_w=None):
    """직각 흰색 인덱스 태그(둥근 모서리 없음)."""
    f = rc.get_fonts().get(22, 800)
    tx = text
    maxw = (ell_w if ell_w else (box[2] - box[0] - 28)) - 26
    tx = _ellipsize_font(d, tx, f, max(maxw, 60))
    tw = d.textlength(tx, font=f)
    x1 = box[0] + 14
    y2 = box[3] - 14
    y1 = y2 - 40
    d.rectangle([x1, y1, x1 + tw + 26, y2], fill=WHITE)
    _check_bb((x1, y1, x1 + tw + 26, y2), "sc_tag")
    d.text((x1 + 13, y1 + 20), tx, font=f, fill=INK, anchor="lm", stroke_width=rc.Fonts.stroke_for(22, 800),
           stroke_fill=INK)


def build_collage(ctx, state):
    boxes = sc_boxes(ctx.n)
    preps_cover = []
    for i in range(ctx.n):
        b = boxes[i] if i < len(boxes) else boxes[-1]
        preps_cover.append(make_prep(state, ctx.products, i, b, zmax=1.24))
    cuts = [{"kind": "cover", "dur": PER_CUT, "boxes": boxes, "preps": preps_cover}]
    th_w = (SC_W - 12 * (ctx.n - 1)) // ctx.n
    for i in range(ctx.n):
        tp = make_prep(state, ctx.products, i, SC_BIG, zmax=1.26)
        thumbs = []
        for j in range(ctx.n):
            pre = make_prep(state, ctx.products, j, (0, 0, th_w, 150), zmax=1.06)
            thumbs.append(pre.crop(1.0, 0.5, 0.5))
        cuts.append({
            "kind": "item", "dur": PER_CUT, "idx": i, "prep": tp, "thumbs": thumbs,
            "th_w": th_w, "title": ctx.chip(i), "name": ctx.name(i), "desc": ctx.desc(i),
        })
    # close thumbs & list
    closethumbs = []
    for j in range(ctx.n):
        pre = make_prep(state, ctx.products, j, (0, 0, 150, 150), zmax=1.06)
        closethumbs.append(pre.crop(1.0, 0.5, 0.5))
    cuts.append({"kind": "close", "dur": PER_CUT, "thumbs": closethumbs})
    return cuts


def sc_head(d, right):
    st(d, (SC_PAD, 140), right, 24, INK, weight=800)
    st(d, (W - SC_PAD, 140), "@todaykitty.kr", 24, INK, anchor="ra", weight=800)
    d.line([(SC_LEFT, 182), (SC_RIGHT, 182)], fill=INK, width=3)


def scene_collage(cut, u, ctx, opts):
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img, "RGBA")
    kind = cut["kind"]
    t = smooth(u)
    if kind == "cover":
        sc_head(d, "KITTY CURATION · %d PICKS" % ctx.n)
        for i, (b, pre) in enumerate(zip(cut["boxes"], cut["preps"])):
            ph = pre.crop(kzoom(u, 0.20), 0.5, 0.5)
            img.paste(ph, (b[0], b[1]))
            d = ImageDraw.Draw(img, "RGBA")
            sc_tag(d, img, b, "%02d %s" % (i + 1, ctx.chip(i)))
        lines, size = fit_sans(d, ctx.title_flat, SC_W, 62, 1, 44, 900)
        y = 1368
        if len(ctx.title_lines) == 2:
            s2 = fit_size_lines(d, ctx.title_lines, lambda s: rc.get_fonts().get(s, 900), SC_W, 62, 46)
            for ln in ctx.title_lines:
                st(d, (SC_LEFT, y), ln, s2, INK, weight=900)
                y += int(round(s2 * 1.16))
        else:
            st(d, (SC_LEFT, y), lines[0], size, INK, weight=900)
            y += int(round(size * 1.16))
        st(d, (SC_LEFT, y + 6), _ellipsize_font(d, ctx.sub, rc.get_fonts().get(26, 600), SC_W), 26, (85, 85, 85),
           weight=600)
        st(d, (SC_LEFT, 1608), "댓글 [%s] → %d종 구매처 한 번에" % (ctx.kw, ctx.n), 28, INK, weight=800)
        d.line([(SC_LEFT, 1594), (SC_RIGHT, 1594)], fill=(225, 225, 225), width=2)
        return img

    if kind == "item":
        sc_head(d, "KITTY CURATION · %d PICKS" % ctx.n)
        ph = cut["prep"].crop(kzoom(u, 0.22), 0.5, 0.5)
        img.paste(ph, (SC_BIG[0], SC_BIG[1]))
        d = ImageDraw.Draw(img, "RGBA")
        sc_tag(d, img, SC_BIG, "%02d %s" % (cut["idx"] + 1, cut["title"]))
        # 작은 썸네일 줄
        ty = SC_BIG[3] + 12
        for j, th in enumerate(cut["thumbs"]):
            bx = (SC_LEFT + j * (cut["th_w"] + 12), ty, SC_LEFT + j * (cut["th_w"] + 12) + cut["th_w"], ty + 150)
            paste_thumb(img, th, bx, border=(INK if j == cut["idx"] else (215, 215, 215)), width=(4 if j == cut["idx"] else 2))
            d = ImageDraw.Draw(img, "RGBA")
            f = rc.get_fonts().get(20, 800)
            d.rectangle([bx[0] + 8, bx[1] + 8, bx[0] + 50, bx[1] + 38], fill=WHITE)
            d.text((bx[0] + 29, bx[1] + 23), "%02d" % (j + 1), font=f, fill=INK, anchor="mm")
        # 제목 블록
        lines, size = fit_sans(d, cut["title"], SC_W, 58, 1, 42, 900)
        st(d, (SC_LEFT, 1282), lines[0], size, INK, weight=900)
        st(d, (SC_LEFT, 1282 + int(size * 1.2) + 2), _ellipsize_font(d, cut["name"], rc.get_fonts().get(27, 600), SC_W),
           27, (90, 90, 90), weight=600)
        dlines, dsz = fit_sans(d, cut["desc"], SC_W, 26, 1, 22, 600)
        st(d, (SC_LEFT, 1282 + int(size * 1.2) + 44), dlines[0], dsz, (60, 60, 60), weight=600)
        d.line([(SC_LEFT, 1594), (SC_RIGHT, 1594)], fill=(225, 225, 225), width=2)
        st(d, (SC_LEFT, 1608), "댓글 [%s] → %d종 구매처 한 번에" % (ctx.kw, ctx.n), 28, INK, weight=800)
        mt(d, SC_RIGHT, 1632, "%02d / %02d" % (cut["idx"] + 2, ctx.n + 2), 22, (130, 130, 130), anchor="r", tracking=1.2)
        return img

    # close
    sc_head(d, "KITTY CURATION · %d PICKS" % ctx.n)
    lines, size = fit_sans(d, "저장하고 천천히 골라", SC_W, 58, 1, 44, 900)
    st(d, (SC_LEFT, 212), "한 번에 정리한 %d종" % ctx.n, 56, INK, weight=900)
    y = 300
    for i in range(ctx.n):
        bx = (SC_LEFT, y, SC_LEFT + 136, y + 136)
        paste_thumb(img, cut["thumbs"][i], bx, border=(215, 215, 215), width=2)
        d = ImageDraw.Draw(img, "RGBA")
        mt(d, SC_LEFT + 160, y + 40, "%02d" % (i + 1), 26, RED, tracking=1.6)
        st(d, (SC_LEFT + 210, y + 16), ctx.chip(i), 36, INK, weight=800)
        st(d, (SC_LEFT + 210, y + 68), _ellipsize_font(d, ctx.name(i), rc.get_fonts().get(25, 600), SC_W - 220),
           25, (100, 100, 100), weight=600)
        st(d, (SC_RIGHT, y + 20), ctx.store(i), 24, (120, 120, 120), anchor="ra", weight=700)
        y += 152
        d.line([(SC_LEFT, y), (SC_RIGHT, y)], fill=(230, 230, 230), width=2)
        y += 20
    y += 26
    st(d, (SC_LEFT, y), "댓글에", 30, (90, 90, 90), weight=700)
    st(d, (SC_LEFT, y + 44), "[%s]" % ctx.kw, 76, INK, weight=900)
    st(d, (SC_LEFT, y + 148), "남기면 DM으로 구매 링크를 보내 드려요", 32, INK, weight=800)
    mt(d, SC_LEFT, 1632, "@todaykitty.kr · todaykitty.kr", 22, (120, 120, 120), tracking=1.2)
    return push_in(img, 1.0 + 0.025 * t)


# ===========================================================================
# 4. 아카이브 필름 (archive_film)
# ===========================================================================
AF_FRAME = (76, 196, W - 76, 1204)
AF_PHOTO = (104, 224, W - 104, 1104)          # 872 × 880


def af_head(d, right="TODAYKITTY.KR"):
    mt(d, 76, 168, "ARCHIVE NO. %s" % "2026-12", 23, CREAM_MONO, tracking=2.0)
    mt(d, W - 76, 168, right, 23, CREAM_MONO, anchor="r", tracking=2.0)


def af_foot(d, left, dline=CREAM_LINE):
    d.line([(76, 1584), (W - 76, 1584)], fill=dline, width=2)
    st(d, (76, 1602), left, 26, (74, 71, 66), weight=700)
    mt(d, W - 76, 1622, "@todaykitty.kr", 23, (74, 71, 66), anchor="r", tracking=1.6)


def af_polaroid(d, img):
    d.rectangle([(84, 204), (W - 68, 1214)], fill=(229, 224, 213))
    d.rectangle(AF_FRAME, fill=WHITE)


def build_archive(ctx, state):
    cuts = [{
        "kind": "cover", "dur": PER_CUT,
        "prep": make_prep(state, ctx.products, 0, AF_PHOTO, zmax=1.30),
        "cap_l": "%s — %s" % (ctx.chip(0), ctx.store(0)),
        "cap_r": "FILM 01 / %02d" % ctx.n,
        "title_lines": ctx.title_lines, "sub": ctx.sub,
        "foot_l": "댓글 [%s] → 구매처 링크" % ctx.kw,
    }]
    for i in range(ctx.n):
        cuts.append({
            "kind": "item", "dur": PER_CUT, "idx": i,
            "prep": make_prep(state, ctx.products, i, AF_PHOTO, zmax=1.30),
            "cap_l": "%s — %s" % (ctx.chip(i), ctx.store(i)),
            "cap_r": "FILM %02d / %02d" % (i + 1, ctx.n),
            "title": ctx.name(i), "sub": ctx.desc(i),
            "foot_l": "댓글 [%s] → 구매처 링크" % ctx.kw,
        })
    fw = (W - 152 - 16 * (ctx.n - 1)) // ctx.n
    fh = 230 if ctx.n >= 4 else 270
    thumbs = []
    for i in range(ctx.n):
        pre = make_prep(state, ctx.products, i, (0, 0, fw - 24, fh), zmax=1.06)
        thumbs.append(pre.crop(1.0, 0.5, 0.5))
    cuts.append({"kind": "close", "dur": PER_CUT, "fw": fw, "fh": fh, "thumbs": thumbs})
    return cuts


def scene_archive(cut, u, ctx, opts):
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img, "RGBA")
    kind = cut["kind"]
    t = smooth(u)
    if kind in ("cover", "item"):
        af_head(d)
        af_polaroid(d, img)
        ph = cut["prep"].crop(kzoom(u, 0.24), 0.5, 0.5)
        img.paste(ph, (AF_PHOTO[0], AF_PHOTO[1]))
        d = ImageDraw.Draw(img, "RGBA")
        mt(d, 104, 1148, cut["cap_l"], 24, (85, 85, 85), tracking=1.2)
        mt(d, W - 104, 1148, cut["cap_r"], 24, (85, 85, 85), anchor="r", tracking=1.2)
        if kind == "cover":
            s = fit_size_lines(d, cut["title_lines"], serif_font, W - 152, 74, 52)
            y = 1252
            for ln in cut["title_lines"]:
                sft(d, (76, y), ln, s, (28, 27, 25), weight=700)
                y += int(round(s * 1.16))
            st(d, (76, y + 10), _ellipsize_font(d, cut["sub"], rc.get_fonts().get(28, 600), W - 152), 28,
               (90, 86, 79), weight=600)
        else:
            lines, size = fit_serif(d, cut["title"], W - 152, 68, 1, 44)
            sft(d, (76, 1252), lines[0], size, (28, 27, 25), weight=700)
            dlines, dsz = fit_sans(d, cut["sub"], W - 152, 28, 1, 22, 600)
            st(d, (76, 1252 + int(size * 1.2) + 8), dlines[0], dsz, (90, 86, 79), weight=600)
        af_foot(d, cut["foot_l"])
        return img

    # close — 필름 스트립
    af_head(d)
    mt(d, 76, 218, "END OF ROLL — SAVE IT", 24, (122, 48, 36), tracking=2.4)
    y = 254
    for ln in ("저장해 두고", "천천히 골라 봐"):
        sft(d, (74, y), ln, 78, (28, 27, 25), weight=700)
        y += int(round(78 * 1.15))
    d.line([(76, y + 8), (W - 76, y + 8)], fill=(190, 184, 173), width=2)
    sy = y + 34
    fw, fh = cut["fw"], cut["fh"]
    for i in range(ctx.n):
        fx = 76 + i * (fw + 16)
        d.rectangle([(fx, sy), (fx + fw, sy + fh + 56)], fill=WHITE)
        d.rectangle([(fx + 1, sy + 1), (fx + fw - 1, sy + fh + 55)], outline=(215, 209, 198), width=2)
        paste_thumb(img, cut["thumbs"][i], (fx + 12, sy + 12, fx + fw - 12, sy + 12 + fh))
        d = ImageDraw.Draw(img, "RGBA")
        mt(d, fx + 14, sy + fh + 42, "%02d" % (i + 1), 22, (110, 106, 99), tracking=1.4)
        mt(d, fx + fw - 14, sy + fh + 42, ctx.store(i), 18, (110, 106, 99), anchor="r", tracking=0.8)
    y = sy + fh + 56 + 34
    for i in range(ctx.n):
        sft(d, (76, y), "%02d" % (i + 1), 30, (122, 48, 36), weight=700)
        st(d, (76 + 58, y - 2), ctx.chip(i), 32, (28, 27, 25), weight=800)
        st(d, (W - 76, y + 2), ctx.store(i), 24, (110, 106, 99), anchor="ra", weight=600)
        y += 52
    y += 14
    st(d, (76, y), "댓글에 [%s] 남기면" % ctx.kw, 32, (28, 27, 25), weight=800)
    st(d, (76, y + 48), "DM으로 구매 링크를 보내 드려요", 32, (28, 27, 25), weight=700)
    mt(d, 76, y + 104, "@todaykitty.kr · todaykitty.kr", 23, (90, 86, 79), tracking=1.2)
    af_foot(d, "ARCHIVE NO. 2026-12")
    return push_in(img, 1.0 + 0.025 * t)


# ===========================================================================
# 5. 볼드 레드 포스터 (bold_red_poster)
# ===========================================================================
BR_FRAME = (68, 470, W - 68, 1450)
BR_PHOTO = (74, 476, W - 74, 1444)             # 932 × 968


def br_head(d, right="RED EDITION"):
    mt(d, 68, 170, "TODAYKITTY SPECIAL", 24, WHITE, tracking=2.2)
    mt(d, W - 68, 170, right, 24, WHITE, anchor="r", tracking=2.2)
    d.line([(68, 186), (W - 68, 186)], fill=(255, 255, 255, 110), width=2)


def build_red(ctx, state):
    cuts = [{
        "kind": "cover", "dur": PER_CUT,
        "prep": make_prep(state, ctx.products, 0, BR_PHOTO, zmax=1.32),
        "title_lines": ctx.title_lines, "sub": ctx.sub, "cta": "[%s] → DM" % ctx.kw,
    }]
    for i in range(ctx.n):
        cuts.append({
            "kind": "item", "dur": PER_CUT, "idx": i,
            "prep": make_prep(state, ctx.products, i, BR_PHOTO, zmax=1.30),
            "num": "ITEM %02d / %02d" % (i + 1, ctx.n),
            "title": ctx.chip(i), "name": ctx.name(i), "desc": ctx.desc(i),
            "cta": "[%s] → DM" % ctx.kw,
        })
    cuts.append({"kind": "close", "dur": PER_CUT})
    return cuts


def scene_red(cut, u, ctx, opts):
    img = Image.new("RGB", (W, H), RED)
    d = ImageDraw.Draw(img, "RGBA")
    kind = cut["kind"]
    t = smooth(u)
    if kind == "cover":
        br_head(d)
        s = fit_size_lines(d, cut["title_lines"], lambda x: rc.get_fonts().get(x, 900), W - 136, 104, 66)
        y = 212
        for ln in cut["title_lines"]:
            st(d, (66, y), ln, s, WHITE, weight=900)
            y += int(round(s * 1.06))
        d.rectangle(BR_FRAME, fill=WHITE)
        ph = cut["prep"].crop(kzoom(u, 0.26), 0.5, 0.5)
        img.paste(ph, (BR_PHOTO[0], BR_PHOTO[1]))
        d = ImageDraw.Draw(img, "RGBA")
        d.line([(68, 1494), (W - 68, 1494)], fill=PINK_LINE, width=2)
        st(d, (68, 1512), _ellipsize_font(d, cut["sub"], rc.get_fonts().get(34, 800), W - 136), 34, WHITE, weight=800)
        mt(d, 68, 1622, cut["cta"], 26, WHITE, tracking=1.6)
        mt(d, W - 68, 1622, "todaykitty.kr", 24, (255, 225, 230), anchor="r", tracking=1.4)
        return img

    if kind == "item":
        br_head(d)
        mt(d, 68, 232, cut["num"], 26, WHITE, tracking=2.2)
        lines, size = fit_sans(d, cut["title"], W - 136, 84, 1, 50, 900)
        st(d, (66, 250), lines[0], size, WHITE, weight=900)
        d.rectangle(BR_FRAME, fill=WHITE)
        fx = 0.46 if cut["idx"] % 2 == 0 else 0.54
        ph = cut["prep"].crop(kzoom(u, 0.22, 1.02), fx, 0.5)
        img.paste(ph, (BR_PHOTO[0], BR_PHOTO[1]))
        d = ImageDraw.Draw(img, "RGBA")
        d.line([(68, 1494), (W - 68, 1494)], fill=PINK_LINE, width=2)
        st(d, (68, 1510), _ellipsize_font(d, cut["name"], rc.get_fonts().get(30, 800), W - 136), 30, WHITE, weight=800)
        st(d, (68, 1554), _ellipsize_font(d, cut["desc"], rc.get_fonts().get(26, 600), W - 136), 26, (255, 215, 222),
           weight=600)
        mt(d, 68, 1626, cut["cta"], 26, WHITE, tracking=1.6)
        mt(d, W - 68, 1626, "todaykitty.kr", 24, (255, 225, 230), anchor="r", tracking=1.4)
        return img

    # close
    br_head(d)
    mt(d, 68, 246, "SAVE THIS POSTER", 26, (255, 225, 230), tracking=2.4)
    y = 268
    for ln in ("댓글 남기면", "[%s]" % ctx.kw):
        s = fit_size_lines(d, [ln], lambda x: rc.get_fonts().get(x, 900), W - 136, 110, 70)
        st(d, (66, y), ln, s, WHITE, weight=900)
        y += int(round(s * 1.08))
    d.line([(68, y + 14), (W - 68, y + 14)], fill=PINK_LINE, width=2)
    y += 40
    for i in range(ctx.n):
        st(d, (68, y), "%02d" % (i + 1), 30, (255, 215, 222), weight=800)
        st(d, (146, y - 4), _ellipsize_font(d, "%s · %s" % (ctx.chip(i), ctx.store(i)),
                                              rc.get_fonts().get(36, 800), W - 232), 36, WHITE, weight=800)
        y += 66
    y = max(y + 10, 760)
    d.line([(68, y), (W - 68, y)], fill=(255, 255, 255, 110), width=2)
    st(d, (68, y + 24), "DM으로 구매 링크를 보내 드려요", 38, WHITE, weight=800)
    st(d, (68, y + 92), "@todaykitty.kr · todaykitty.kr", 30, (255, 225, 230), weight=700)
    # 하단 빅 워드마크
    ws = fit_size_lines(d, ["TODAYKITTY.KR"], lambda x: rc.get_fonts().get(x, 900), W - 136, 120, 72)
    st(d, (66, 1290), "TODAYKITTY.KR", ws, WHITE, weight=900)
    mt(d, 68, 1626, "오늘의키티 · todaykitty.kr", 24, (255, 225, 230), tracking=1.6)
    return push_in(img, 1.0 + 0.025 * t)


# ===========================================================================
# 6. 모노 블랙 럭셔리 (mono_black)
# ===========================================================================
MB_PHOTO = (88, 220, W - 88, 1290)              # 904 × 1070 (표지)
MB_ITEM_PHOTO = (88, 350, W - 88, 1420)        # 904 × 1070 (상품)


def mb_head(d, right):
    mt(d, 88, 168, "TODAYKITTY.KR", 23, (150, 150, 150), tracking=2.2)
    mt(d, W - 88, 168, right, 23, (150, 150, 150), anchor="r", tracking=2.2)
    d.line([(88, 184), (W - 88, 184)], fill=(255, 255, 255, 110), width=1)


def mb_frame(d, box):
    d.rectangle([box[0] - 1, box[1] - 1, box[2], box[3]], outline=(150, 150, 150), width=2)


def build_mono(ctx, state):
    cuts = [{
        "kind": "cover", "dur": PER_CUT,
        "prep": make_prep(state, ctx.products, 0, MB_PHOTO, zmax=1.32),
        "head_r": "GALLERY — NO. 01", "title_lines": ctx.title_lines, "sub": ctx.sub,
        "cta": "댓글 [%s] → DM 링크" % ctx.kw,
    }]
    for i in range(ctx.n):
        cuts.append({
            "kind": "item", "dur": PER_CUT, "idx": i,
            "prep": make_prep(state, ctx.products, i, MB_ITEM_PHOTO, zmax=1.30),
            "head_r": "GALLERY — NO. %02d / %02d" % (i + 1, ctx.n),
            "title": ctx.chip(i), "name": ctx.name(i), "desc": ctx.desc(i),
            "cta": "댓글 [%s] → DM 링크" % ctx.kw,
        })
    cuts.append({"kind": "close", "dur": PER_CUT, "head_r": "GALLERY — INDEX"})
    return cuts


def scene_mono(cut, u, ctx, opts):
    img = Image.new("RGB", (W, H), BLACK)
    d = ImageDraw.Draw(img, "RGBA")
    kind = cut["kind"]
    t = smooth(u)
    if kind == "cover":
        mb_head(d, cut["head_r"])
        mb_frame(d, MB_PHOTO)
        ph = cut["prep"].crop(kzoom(u, 0.26), 0.5, 0.5)
        img.paste(ph, (MB_PHOTO[0], MB_PHOTO[1]))
        d = ImageDraw.Draw(img, "RGBA")
        s = fit_size_lines(d, cut["title_lines"], serif_font, W - 176, 82, 54)
        y = 1322
        for ln in cut["title_lines"]:
            sft(d, (86, y), ln, s, (244, 244, 244), weight=700)
            y += int(round(s * 1.15))
        st(d, (88, y + 8), _ellipsize_font(d, cut["sub"], rc.get_fonts().get(27, 600), W - 176), 27,
           (154, 154, 154), weight=600)
        d.line([(88, 1596), (W - 88, 1596)], fill=(255, 255, 255, 90), width=1)
        mt(d, 88, 1628, cut["cta"], 23, (208, 208, 208), tracking=1.4)
        mt(d, W - 88, 1628, "todaykitty.kr", 22, (142, 142, 142), anchor="r", tracking=1.4)
        return img

    if kind == "item":
        mb_head(d, cut["head_r"])
        lines, size = fit_serif(d, cut["title"], W - 176, 60, 1, 40)
        sft(d, (86, 206), lines[0], size, (244, 244, 244), weight=700)
        st(d, (88, 282), _ellipsize_font(d, cut["name"], rc.get_fonts().get(26, 600), W - 176), 26,
           (154, 154, 154), weight=600)
        mb_frame(d, MB_ITEM_PHOTO)
        fx = 0.46 if cut["idx"] % 2 == 0 else 0.54
        ph = cut["prep"].crop(kzoom(u, 0.22, 1.02), fx, 0.5)
        img.paste(ph, (MB_ITEM_PHOTO[0], MB_ITEM_PHOTO[1]))
        d = ImageDraw.Draw(img, "RGBA")
        mt(d, 88, 1462, "NO. %02d — %s" % (cut["idx"] + 1, ctx.chip(cut["idx"])), 24, (201, 201, 201), tracking=1.4)
        mt(d, W - 88, 1462, ctx.store(cut["idx"]), 22, (142, 142, 142), anchor="r", tracking=1.4)
        d.line([(88, 1488), (W - 88, 1488)], fill=(255, 255, 255, 70), width=1)
        st(d, (88, 1508), _ellipsize_font(d, cut["desc"], rc.get_fonts().get(27, 600), W - 176), 27,
           (190, 190, 190), weight=600)
        d.line([(88, 1596), (W - 88, 1596)], fill=(255, 255, 255, 90), width=1)
        mt(d, 88, 1628, cut["cta"], 23, (208, 208, 208), tracking=1.4)
        mt(d, W - 88, 1628, "%02d / %02d" % (cut["idx"] + 2, ctx.n + 2), 22, (142, 142, 142), anchor="r", tracking=1.4)
        return img

    # close
    mb_head(d, cut["head_r"])
    mt(d, W / 2, 264, "SAVE FOR LATER", 23, (170, 170, 170), anchor="m", tracking=4.4)
    y = 316
    for ln in ("저장해 두고", "천천히 골라 봐"):
        sft(d, (W / 2, y), ln, 82, (244, 244, 244), anchor="ma", weight=700)
        y += int(round(82 * 1.15))
    y += 10
    d.line([(140, y), (W - 140, y)], fill=(255, 255, 255, 90), width=1)
    y += 34
    for i in range(ctx.n):
        sft(d, (140, y), "%02d" % (i + 1), 36, (201, 201, 201), weight=700)
        st(d, (232, y + 2), ctx.chip(i), 36, (244, 244, 244), weight=800)
        st(d, (W - 140, y + 10), ctx.store(i), 22, (142, 142, 142), anchor="ra", weight=600)
        y += 68
    y += 22
    d.line([(140, y), (W - 140, y)], fill=(255, 255, 255, 90), width=1)
    y += 44
    kw = "[%s]" % ctx.kw
    f = serif_font(88)
    tw = d.textlength(kw, font=f)
    bx1, bx2 = W / 2 - tw / 2 - 40, W / 2 + tw / 2 + 40
    d.rectangle([bx1, y, bx2, y + 122], outline=(201, 201, 201), width=2)
    sft(d, (W / 2, y + 14), kw, 88, (244, 244, 244), anchor="ma", weight=700)
    y += 168
    st(d, (W / 2, y), "댓글 남기면 DM으로 구매 링크를 보내 드려요", 30, (201, 201, 201), anchor="ma", weight=600)
    y += 76
    st(d, (W / 2, y), "@todaykitty.kr", 34, (244, 244, 244), anchor="ma", weight=800)
    mt(d, W / 2, y + 62, "todaykitty.kr", 23, (142, 142, 142), anchor="m", tracking=1.6)
    d.line([(88, 1596), (W - 88, 1596)], fill=(255, 255, 255, 90), width=1)
    mt(d, 88, 1628, "TODAYKITTY.KR", 23, (170, 170, 170), tracking=1.4)
    mt(d, W - 88, 1628, "todaykitty.kr", 22, (142, 142, 142), anchor="r", tracking=1.4)
    return push_in(img, 1.0 + 0.025 * t)


# ===========================================================================
# 7. 2단 매거진 스프레드 (dual_spread)
# ===========================================================================
DS_PHOTO = (0, 0, W, 1040)


def ds_photo_head(d, right, on_photo=True):
    """상단 실사 위 흰색 로고 라인(사진 어두운 부분에서도 읽히게 옅은 그림자)."""
    for dx, dy in ((2, 2),):
        d.text((64 + dx, 140 + dy), "TODAYKITTY.KR", font=rc.get_fonts().get(24, 800), fill=(0, 0, 0, 110),
               stroke_width=2, stroke_fill=(0, 0, 0, 110))
    st(d, (64, 140), "TODAYKITTY.KR", 24, WHITE, weight=800)
    for dx, dy in ((2, 2),):
        d.text((W - 64 + dx, 140 + dy), right, font=rc.get_fonts().get(24, 800), fill=(0, 0, 0, 110), anchor="ra",
               stroke_width=2, stroke_fill=(0, 0, 0, 110))
    st(d, (W - 64, 140), right, 24, WHITE, anchor="ra", weight=800)


def ds_foot(d, left, right):
    d.line([(64, 1596), (W - 64, 1596)], fill=(226, 226, 226), width=2)
    st(d, (64, 1612), left, 22, (120, 120, 120), weight=600)
    mt(d, W - 64, 1630, right, 22, (120, 120, 120), anchor="r", tracking=1.6)


def build_spread(ctx, state):
    cuts = [{
        "kind": "cover", "dur": PER_CUT,
        "prep": make_prep(state, ctx.products, 0, DS_PHOTO, zmax=1.32),
        "head_r": "THE SPREAD — 01",
        "title_lines": ctx.title_lines, "sub": ctx.sub,
    }]
    for i in range(ctx.n):
        cuts.append({
            "kind": "item", "dur": PER_CUT, "idx": i,
            "prep": make_prep(state, ctx.products, i, DS_PHOTO, zmax=1.30),
            "head_r": "THE SPREAD — %02d" % (i + 2),
            "kicker": "ITEM %02d / %02d · %s" % (i + 2, ctx.n + 2, ctx.store(i)),
            "title": ctx.chip(i), "name": ctx.name(i), "desc": ctx.desc(i),
        })
    cuts.append({"kind": "close", "dur": PER_CUT, "head_r": "THE SPREAD — INDEX"})
    return cuts


def scene_spread(cut, u, ctx, opts):
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img, "RGBA")
    kind = cut["kind"]
    t = smooth(u)
    if kind == "cover":
        ph = cut["prep"].crop(kzoom(u, 0.26), 0.5, 0.45)
        img.paste(ph, (0, 0))
        img = composite(img, v_scrim(0, 250, 0.42, 0.0))
        d = ImageDraw.Draw(img, "RGBA")
        ds_photo_head(d, cut["head_r"])
        mt(d, 64, 1100, "THE KITTY SPREAD", 24, RED, tracking=3.2)
        s = fit_size_lines(d, cut["title_lines"], serif_font, W - 128, 94, 60)
        y = 1132
        for ln in cut["title_lines"]:
            sft(d, (60, y), ln, s, INK, weight=700)
            y += int(round(s * 1.13))
        st(d, (64, y + 8), _ellipsize_font(d, cut["sub"], rc.get_fonts().get(30, 600), W - 128), 30, (85, 85, 85),
           weight=600)
        d.line([(64, 1430), (W - 64, 1430)], fill=(225, 225, 225), width=2)
        st(d, (64, 1450), "댓글 [%s] → DM 링크" % ctx.kw, 30, INK, weight=800)
        mt(d, W - 64, 1474, "01 / %02d" % (ctx.n + 2), 24, (130, 130, 130), anchor="r", tracking=1.6)
        ds_foot(d, "오늘의키티 · todaykitty.kr", "SAVE & SHARE")
        return img

    if kind == "item":
        fx = 0.46 if cut["idx"] % 2 == 0 else 0.54
        ph = cut["prep"].crop(kzoom(u, 0.22, 1.02), fx, 0.45)
        img.paste(ph, (0, 0))
        img = composite(img, v_scrim(0, 250, 0.42, 0.0))
        d = ImageDraw.Draw(img, "RGBA")
        ds_photo_head(d, cut["head_r"])
        sft(d, (46, 1066), "%02d" % (cut["idx"] + 1), 196, RED, weight=700)
        x = 330
        mw = W - 64 - x
        mt(d, x, 1100, cut["kicker"], 22, RED, tracking=1.6)
        lines, size = fit_sans(d, cut["title"], mw, 52, 1, 36, 900)
        st(d, (x, 1120), lines[0], size, INK, weight=900)
        y = 1120 + int(round(size * 1.18)) + 8
        nlines, nsize = fit_sans(d, cut["name"], mw, 28, 1, 20, 600)
        st(d, (x, y), nlines[0], nsize, (80, 80, 80), weight=600)
        y += 40
        dlines, dsz = fit_sans(d, cut["desc"], mw, 27, 2, 21, 600)
        y = draw_lines_sans(d, dlines, x, y, dsz, (95, 95, 95), weight=600, gap=1.3)
        d.line([(64, 1550), (W - 64, 1550)], fill=(225, 225, 225), width=2)
        st(d, (64, 1570), "댓글 [%s] → DM 링크" % ctx.kw, 28, INK, weight=800)
        mt(d, W - 64, 1592, "%02d / %02d" % (cut["idx"] + 2, ctx.n + 2), 24, (130, 130, 130), anchor="r", tracking=1.6)
        ds_foot(d, "오늘의키티 · todaykitty.kr", "SAVE & SHARE")
        return img

    # close
    d.line([(64, 140), (W - 64, 140)], fill=(120, 120, 120), width=2)
    mt(d, 64, 184, "THE KITTY SPREAD — INDEX", 24, RED, tracking=3.2)
    y = 210
    for ln in ("저장해 두고", "천천히 골라 봐"):
        sft(d, (60, y), ln, 86, INK, weight=700)
        y += int(round(86 * 1.15))
    d.line([(64, y + 10), (W - 64, y + 10)], fill=(225, 225, 225), width=2)
    y += 40
    for i in range(ctx.n):
        sft(d, (60, y), "%02d" % (i + 1), 46, RED, weight=700)
        st(d, (150, y + 6), ctx.chip(i), 38, INK, weight=800)
        st(d, (W - 64, y + 14), ctx.store(i), 24, (130, 130, 130), anchor="ra", weight=600)
        st(d, (150, y + 54), _ellipsize_font(d, ctx.name(i), rc.get_fonts().get(25, 600), W - 220), 25,
           (105, 105, 105), weight=600)
        y += 92
    y = max(y + 14, 980)
    st(d, (64, y), "댓글에", 30, (90, 90, 90), weight=700)
    st(d, (64, y + 42), "[%s]" % ctx.kw, 80, INK, weight=900)
    st(d, (64, y + 160), "남기면 DM으로 구매 링크를 보내 드려요", 32, INK, weight=700)
    ds_foot(d, "오늘의키티 · todaykitty.kr", "SAVE & SHARE")
    return push_in(img, 1.0 + 0.025 * t)


# ===========================================================================
# 8. 소프트 아이보리 에디트 (soft_ivory)
# ===========================================================================
SI_ITEM_PHOTO = (PAD, 210, W - PAD, 1210)     # 952 × 1000 (상품 — 표지와 지면 구도를 다르게)
SI_COVER_PHOTO = (PAD, 510, W - PAD, 1540)    # 952 × 1030 (표지)


def si_head(d, left, right):
    mt(d, PAD, 168, left, 24, BURGUNDY, tracking=2.2)
    mt(d, W - PAD, 168, right, 24, BURGUNDY, anchor="r", tracking=2.2)
    d.line([(PAD, 186), (W - PAD, 186)], fill=IVORY_LINE, width=2)


def si_foot(d, left, right):
    d.line([(PAD, 1572), (W - PAD, 1572)], fill=IVORY_LINE, width=2)
    st(d, (PAD, 1590), left, 25, CHARCOAL, weight=600)
    st(d, (W - PAD, 1590), right, 26, BURGUNDY, anchor="ra", weight=800)


def build_ivory(ctx, state):
    cuts = [{
        "kind": "cover", "dur": PER_CUT,
        "prep": make_prep(state, ctx.products, 0, SI_COVER_PHOTO, zmax=1.40),
        "kicker": "SOFT IVORY — %s" % (ctx.badge or "EDIT"),
        "title_lines": ctx.title_lines, "sub": ctx.sub,
        "foot_l": "%s · %s" % (ctx.chip(0), ctx.store(0)),
        "foot_r": "댓글 [%s] → 링크" % ctx.kw,
    }]
    for i in range(ctx.n):
        cuts.append({
            "kind": "item", "dur": PER_CUT, "idx": i,
            "prep": make_prep(state, ctx.products, i, SI_ITEM_PHOTO, zmax=1.30),
            "kicker": "NO. %02d — %s" % (i + 1, ctx.chip(i)),
            "title": ctx.name(i), "sub": ctx.desc(i),
            "foot_l": ctx.store_note(i) or ctx.store(i),
            "foot_r": "댓글 [%s] → 링크" % ctx.kw,
        })
    cuts.append({"kind": "close", "dur": PER_CUT})
    return cuts


def scene_ivory(cut, u, ctx, opts):
    img = Image.new("RGB", (W, H), IVORY)
    d = ImageDraw.Draw(img, "RGBA")
    kind = cut["kind"]
    t = smooth(u)
    if kind == "cover":
        si_head(d, "SOFT IVORY EDIT", "TODAYKITTY.KR")
        st(d, (PAD, 206), cut["kicker"], 28, BURGUNDY, weight=800)
        s = fit_size_lines(d, cut["title_lines"], serif_font, W - PAD * 2, 86, 56)
        y = 252
        for ln in cut["title_lines"]:
            sft(d, (PAD - 2, y), ln, s, BURGUNDY, weight=700)
            y += int(round(s * 1.14))
        st(d, (PAD, y + 8), _ellipsize_font(d, cut["sub"], rc.get_fonts().get(30, 600), W - PAD * 2), 30, CHARCOAL,
           weight=600)
        ph = cut["prep"].crop(kzoom(u, 0.34), 0.5, 0.5)
        img.paste(ph, (SI_COVER_PHOTO[0], SI_COVER_PHOTO[1]))
        d = ImageDraw.Draw(img, "RGBA")
        d.rectangle(SI_COVER_PHOTO, outline=IVORY_LINE, width=2)
        si_foot(d, _ellipsize_font(d, cut["foot_l"], rc.get_fonts().get(25, 600), 560), cut["foot_r"])
        return img

    if kind == "item":
        si_head(d, "SOFT IVORY EDIT", "TODAYKITTY.KR")
        fx = 0.46 if cut["idx"] % 2 == 0 else 0.54
        ph = cut["prep"].crop(kzoom(u, 0.26, 1.02), fx, 0.5)
        img.paste(ph, (SI_ITEM_PHOTO[0], SI_ITEM_PHOTO[1]))
        d = ImageDraw.Draw(img, "RGBA")
        d.rectangle(SI_ITEM_PHOTO, outline=IVORY_LINE, width=2)
        st(d, (PAD, 1236), cut["kicker"], 28, BURGUNDY, weight=800)
        lines, size = fit_serif(d, cut["title"], W - PAD * 2, 66, 1, 42)
        sft(d, (PAD - 2, 1276), lines[0], size, CHARCOAL, weight=700)
        st(d, (PAD, 1276 + int(round(size * 1.2)) + 4),
           _ellipsize_font(d, cut["sub"], rc.get_fonts().get(27, 600), W - PAD * 2), 27, (106, 90, 94), weight=600)
        si_foot(d, _ellipsize_font(d, cut["foot_l"], rc.get_fonts().get(25, 600), 560), cut["foot_r"])
        return img

    # close
    si_head(d, "SOFT IVORY EDIT", "TODAYKITTY.KR")
    mt(d, PAD, 240, "KEEP THIS EDIT", 25, BURGUNDY, tracking=3.2)
    y = 268
    for ln in ("저장해 두고", "천천히 골라 봐"):
        sft(d, (PAD - 2, y), ln, 86, BURGUNDY, weight=700)
        y += int(round(86 * 1.15))
    d.line([(PAD, y + 10), (W - PAD, y + 10)], fill=IVORY_LINE, width=2)
    y += 42
    for i in range(ctx.n):
        sft(d, (PAD - 2, y), "%02d" % (i + 1), 40, BURGUNDY, weight=700)
        st(d, (PAD + 76, y + 4), ctx.chip(i), 36, CHARCOAL, weight=800)
        st(d, (W - PAD, y + 10), ctx.store(i), 24, (140, 116, 120), anchor="ra", weight=600)
        st(d, (PAD + 76, y + 48), _ellipsize_font(d, ctx.name(i), rc.get_fonts().get(25, 600), W - PAD * 2 - 90),
           25, (106, 90, 94), weight=600)
        y += 94
    d.line([(PAD, y + 4), (W - PAD, y + 4)], fill=IVORY_LINE, width=2)
    y = max(y + 40, 1000)
    st(d, (PAD, y), "댓글에", 30, (106, 90, 94), weight=700)
    st(d, (PAD, y + 42), "[%s]" % ctx.kw, 76, BURGUNDY, weight=900)
    st(d, (PAD, y + 158), "남기면 DM으로 구매 링크를 보내 드려요", 32, CHARCOAL, weight=700)
    si_foot(d, "@todaykitty.kr · todaykitty.kr", "TODAYKITTY.KR")
    return push_in(img, 1.0 + 0.025 * t)


# ===========================================================================
# 9. 카탈로그 인덱스 (catalog_index)
# ===========================================================================
CI_PHOTO_COVER = (PAD, 456, W - PAD, 1486)    # 952 × 1030
CI_PHOTO_ITEM = (PAD, 206, W - PAD, 1330)     # 952 × 1124


def ci_index(d, item, store, kw):
    mt(d, PAD, 168, item, 24, INK, tracking=1.8)
    st(d, (W - PAD, 142), "KEYWORD  %s" % kw, 24, (70, 70, 70), anchor="ra", weight=700)
    # 가운데 스펙 칸
    st(d, (430, 142), "STORE  %s" % store, 24, (70, 70, 70), weight=700)
    d.line([(PAD, 186), (W - PAD, 186)], fill=INK, width=2)


def ci_foot(d, left, right):
    d.line([(PAD, 1578), (W - PAD, 1578)], fill=(200, 200, 200), width=2)
    st(d, (PAD, 1596), left, 28, INK, weight=800)
    mt(d, W - PAD, 1620, right, 22, (120, 120, 120), anchor="r", tracking=1.4)


def build_catalog(ctx, state):
    cuts = [{
        "kind": "cover", "dur": PER_CUT,
        "prep": make_prep(state, ctx.products, 0, CI_PHOTO_COVER, zmax=1.42),
        "item": "ITEM 01 / %02d" % (ctx.n + 2), "store": ctx.store(0),
        "title_lines": ctx.title_lines, "sub": ctx.sub,
        "sum_l": "01 — %s · %s" % (ctx.chip(0), ctx.store(0)),
        "sum_r": "01 / %02d" % (ctx.n + 2),
    }]
    for i in range(ctx.n):
        cuts.append({
            "kind": "item", "dur": PER_CUT, "idx": i,
            "prep": make_prep(state, ctx.products, i, CI_PHOTO_ITEM, zmax=1.30),
            "item": "ITEM %02d / %02d" % (i + 2, ctx.n + 2), "store": ctx.store(i),
            "title": ctx.chip(i), "name": ctx.name(i), "desc": ctx.desc(i),
        })
    cuts.append({"kind": "close", "dur": PER_CUT,
                 "item": "INDEX", "store": "%d STORES" % len(set(ctx.store(i) for i in range(ctx.n)))})
    return cuts


def scene_catalog(cut, u, ctx, opts):
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img, "RGBA")
    kind = cut["kind"]
    t = smooth(u)
    if kind == "cover":
        ci_index(d, cut["item"], cut["store"], ctx.kw)
        s = fit_size_lines(d, cut["title_lines"], serif_font, W - PAD * 2, 76, 52)
        y = 206
        for ln in cut["title_lines"]:
            sft(d, (PAD - 2, y), ln, s, INK, weight=700)
            y += int(round(s * 1.16))
        st(d, (PAD, y + 6), _ellipsize_font(d, cut["sub"], rc.get_fonts().get(28, 600), W - PAD * 2), 28, (85, 85, 85),
           weight=600)
        ph = cut["prep"].crop(kzoom(u, 0.36), 0.5, 0.5)
        img.paste(ph, (CI_PHOTO_COVER[0], CI_PHOTO_COVER[1]))
        d = ImageDraw.Draw(img, "RGBA")
        st(d, (PAD, 1502), _ellipsize_font(d, cut["sum_l"], rc.get_fonts().get(28, 800), 640), 28, INK, weight=800)
        mt(d, W - PAD, 1524, cut["sum_r"], 22, (120, 120, 120), anchor="r", tracking=1.4)
        ci_foot(d, "댓글 [%s] → DM 링크" % ctx.kw, "TODAYKITTY.KR")
        return img

    if kind == "item":
        ci_index(d, cut["item"], cut["store"], ctx.kw)
        fx = 0.46 if cut["idx"] % 2 == 0 else 0.54
        ph = cut["prep"].crop(kzoom(u, 0.26, 1.02), fx, 0.5)
        img.paste(ph, (CI_PHOTO_ITEM[0], CI_PHOTO_ITEM[1]))
        d = ImageDraw.Draw(img, "RGBA")
        lines, size = fit_sans(d, cut["title"], W - PAD * 2, 54, 1, 38, 900)
        st(d, (PAD, 1352), lines[0], size, INK, weight=900)
        y = 1352 + int(round(size * 1.2)) + 2
        st(d, (PAD, y), _ellipsize_font(d, cut["name"], rc.get_fonts().get(27, 600), W - PAD * 2), 27, (70, 70, 70),
           weight=600)
        dlines, dsz = fit_sans(d, cut["desc"], W - PAD * 2, 27, 2, 21, 600)
        draw_lines_sans(d, dlines, PAD, y + 42, dsz, (95, 95, 95), weight=600, gap=1.3)
        ci_foot(d, "댓글 [%s] → DM 링크" % ctx.kw, "%02d / %02d" % (cut["idx"] + 2, ctx.n + 2))
        return img

    # close
    ci_index(d, cut["item"], cut["store"], ctx.kw)
    mt(d, PAD, 232, "CATALOG INDEX — SAVE FOR LATER", 23, RED, tracking=2.4)
    y = 256
    for ln in ("저장용 목차",):
        sft(d, (PAD - 2, y), ln, 84, INK, weight=700)
        y += int(round(84 * 1.15))
    d.line([(PAD, y + 4), (W - PAD, y + 4)], fill=INK, width=2)
    y += 22
    mt(d, PAD, y + 22, "ITEM", 20, (120, 120, 120), tracking=1.8)
    mt(d, 190, y + 22, "PRODUCT", 20, (120, 120, 120), tracking=1.8)
    mt(d, W - PAD, y + 22, "STORE", 20, (120, 120, 120), anchor="r", tracking=1.8)
    y += 40
    d.line([(PAD, y), (W - PAD, y)], fill=(190, 190, 190), width=1)
    y += 14
    for i in range(ctx.n):
        mt(d, PAD, y + 38, "%02d" % (i + 1), 28, RED, tracking=1.2)
        st(d, (190, y + 10), ctx.chip(i), 34, INK, weight=800)
        st(d, (190, y + 54), _ellipsize_font(d, ctx.name(i), rc.get_fonts().get(24, 600), W - PAD - 190 - 120),
           24, (110, 110, 110), weight=600)
        st(d, (W - PAD, y + 18), ctx.store(i), 24, (90, 90, 90), anchor="ra", weight=700)
        y += 96
        d.line([(PAD, y), (W - PAD, y)], fill=(225, 225, 225), width=1)
        y += 8
    y = max(y + 26, 1000)
    st(d, (PAD, y), "댓글에", 30, (90, 90, 90), weight=700)
    st(d, (PAD, y + 42), "[%s]" % ctx.kw, 78, INK, weight=900)
    st(d, (PAD, y + 160), "남기면 DM으로 구매 링크를 보내 드려요", 32, INK, weight=700)
    ci_foot(d, "@todaykitty.kr · todaykitty.kr", "TODAYKITTY.KR")
    return push_in(img, 1.0 + 0.025 * t)


# ===========================================================================
# 10. 저널 헤드라인 (journal_press)
# ===========================================================================
JP_PHOTO_COVER = (PAD, 546, W - PAD, 1470)    # 952 × 924
JP_PHOTO_ITEM = (PAD, 586, W - PAD, 1464)      # 952 × 878


def jp_rules_top(d):
    d.rectangle([PAD, 132, W - PAD, 136], fill=J_INK)
    d.rectangle([PAD, 143, W - PAD, 144], fill=J_INK)


def jp_rules_mid(d, y):
    d.rectangle([PAD, y, W - PAD, y + 1], fill=J_INK)
    d.rectangle([PAD, y + 8, W - PAD, y + 12], fill=J_INK)


def jp_rules_bottom(d, y):
    d.rectangle([PAD, y, W - PAD, y + 1], fill=J_INK)
    d.rectangle([PAD, y + 8, W - PAD, y + 12], fill=J_INK)


def jp_mast(d, center, right):
    sft(d, (W / 2, 152), center, 30, J_INK, anchor="ma", weight=700)
    mt(d, PAD, 178, "TODAYKITTY JOURNAL", 20, (70, 70, 70), tracking=1.6)
    mt(d, W - PAD, 178, right, 20, (70, 70, 70), anchor="r", tracking=1.6)


def build_journal(ctx, state):
    cuts = [{
        "kind": "cover", "dur": PER_CUT,
        "prep": make_prep(state, ctx.products, 0, JP_PHOTO_COVER, zmax=1.34),
        "center": "오늘의키티 저널", "right": ctx.day_dot,
        "title_lines": ctx.title_lines, "sub": ctx.sub,
        "cap_l": "%s · %s" % (ctx.chip(0), ctx.store(0)), "cap_r": "PHOTO 01 / %02d" % ctx.n,
    }]
    for i in range(ctx.n):
        cuts.append({
            "kind": "item", "dur": PER_CUT, "idx": i,
            "prep": make_prep(state, ctx.products, i, JP_PHOTO_ITEM, zmax=1.30),
            "center": "오늘의키티 저널", "right": "ARTICLE %02d / %02d" % (i + 1, ctx.n),
            "title": ctx.chip(i), "name": ctx.name(i), "desc": ctx.desc(i),
            "cap_l": "%s · %s" % (ctx.name(i), ctx.store(i)), "cap_r": "PHOTO %02d / %02d" % (i + 1, ctx.n),
        })
    cuts.append({"kind": "close", "dur": PER_CUT, "center": "오늘의키티 저널", "right": ctx.day_dot})
    return cuts


def scene_journal(cut, u, ctx, opts):
    img = Image.new("RGB", (W, H), JOURNAL)
    d = ImageDraw.Draw(img, "RGBA")
    kind = cut["kind"]
    t = smooth(u)
    if kind == "cover":
        jp_rules_top(d)
        jp_mast(d, cut["center"], cut["right"])
        d.line([(PAD, 206), (W - PAD, 206)], fill=J_INK, width=1)
        s = fit_size_lines(d, cut["title_lines"], serif_font, W - PAD * 2, 96, 60)
        y = 230
        for ln in cut["title_lines"]:
            sft(d, (PAD - 2, y), ln, s, J_INK, weight=800)
            y += int(round(s * 1.13))
        st(d, (PAD, y + 8), _ellipsize_font(d, cut["sub"], rc.get_fonts().get(30, 600), W - PAD * 2), 30, (70, 70, 70),
           weight=600)
        jp_rules_mid(d, 506)
        ph = cut["prep"].crop(kzoom(u, 0.28), 0.5, 0.5)
        img.paste(ph, (JP_PHOTO_COVER[0], JP_PHOTO_COVER[1]))
        d = ImageDraw.Draw(img, "RGBA")
        st(d, (PAD, 1490), _ellipsize_font(d, cut["cap_l"], rc.get_fonts().get(24, 600), 620), 24, (85, 85, 85),
           weight=600)
        mt(d, W - PAD, 1512, cut["cap_r"], 21, (85, 85, 85), anchor="r", tracking=1.4)
        jp_rules_bottom(d, 1552)
        st(d, (PAD, 1576), "댓글 [%s] → DM 링크" % ctx.kw, 28, J_INK, weight=800)
        mt(d, W - PAD, 1600, "todaykitty.kr", 22, (85, 85, 85), anchor="r", tracking=1.4)
        return img

    if kind == "item":
        jp_rules_top(d)
        jp_mast(d, cut["center"], cut["right"])
        d.line([(PAD, 206), (W - PAD, 206)], fill=J_INK, width=1)
        lines, size = fit_serif(d, cut["title"], W - PAD * 2, 86, 1, 48)
        sft(d, (PAD - 2, 226), lines[0], size, J_INK, weight=800)
        y = 226 + int(round(size * 1.32)) + 4
        st(d, (PAD, y), _ellipsize_font(d, cut["name"], rc.get_fonts().get(28, 700), W - PAD * 2), 28, (60, 60, 60),
           weight=700)
        dlines, dsz = fit_sans(d, cut["desc"], W - PAD * 2, 26, 1, 21, 600)
        st(d, (PAD, y + 44), dlines[0], dsz, (95, 95, 95), weight=600)
        jp_rules_mid(d, 542)
        fx = 0.46 if cut["idx"] % 2 == 0 else 0.54
        ph = cut["prep"].crop(kzoom(u, 0.24, 1.02), fx, 0.5)
        img.paste(ph, (JP_PHOTO_ITEM[0], JP_PHOTO_ITEM[1]))
        d = ImageDraw.Draw(img, "RGBA")
        st(d, (PAD, 1484), _ellipsize_font(d, cut["cap_l"], rc.get_fonts().get(24, 600), 650), 24, (85, 85, 85),
           weight=600)
        mt(d, W - PAD, 1506, cut["cap_r"], 21, (85, 85, 85), anchor="r", tracking=1.4)
        jp_rules_bottom(d, 1534)
        st(d, (PAD, 1556), "댓글 [%s] → DM 링크" % ctx.kw, 28, J_INK, weight=800)
        mt(d, W - PAD, 1580, "%02d / %02d" % (cut["idx"] + 2, ctx.n + 2), 22, (85, 85, 85), anchor="r", tracking=1.4)
        return img

    # close
    jp_rules_top(d)
    jp_mast(d, cut["center"], cut["right"])
    d.line([(PAD, 206), (W - PAD, 206)], fill=J_INK, width=1)
    y = 232
    for ln in ("저장해 두고", "천천히 골라 봐"):
        sft(d, (PAD - 2, y), ln, 92, J_INK, weight=800)
        y += int(round(92 * 1.14))
    jp_rules_mid(d, y + 6)
    y += 44
    mt(d, PAD, y + 24, "IN THIS ISSUE — %d STORIES" % ctx.n, 22, (90, 90, 90), tracking=2.0)
    y += 48
    for i in range(ctx.n):
        sft(d, (PAD - 2, y), "%02d" % (i + 1), 34, J_INK, weight=700)
        st(d, (PAD + 70, y + 2), ctx.chip(i), 34, J_INK, weight=800)
        st(d, (W - PAD, y + 10), ctx.store(i), 23, (100, 100, 100), anchor="ra", weight=600)
        st(d, (PAD + 70, y + 42), _ellipsize_font(d, ctx.name(i), rc.get_fonts().get(24, 600), W - PAD * 2 - 80),
           24, (110, 110, 110), weight=600)
        y += 86
        d.line([(PAD, y - 6), (W - PAD, y - 6)], fill=(214, 212, 206), width=1)
        y += 4
    y = max(y + 22, 980)
    st(d, (PAD, y), "댓글에", 30, (90, 90, 90), weight=700)
    st(d, (PAD, y + 42), "[%s]" % ctx.kw, 80, J_INK, weight=900)
    st(d, (PAD, y + 162), "남기면 DM으로 구매 링크를 보내 드려요", 32, J_INK, weight=700)
    jp_rules_bottom(d, 1552)
    st(d, (PAD, 1576), "@todaykitty.kr · todaykitty.kr", 26, (70, 70, 70), weight=700)
    mt(d, W - PAD, 1600, "TODAYKITTY JOURNAL", 20, (70, 70, 70), anchor="r", tracking=1.4)
    return push_in(img, 1.0 + 0.025 * t)


# ===========================================================================
# 빌드 · 씬 디스패치
# ===========================================================================
BUILDERS = {
    "editorial_white": build_editorial,
    "fullbleed_lookbook": build_lookbook,
    "split_collage": build_collage,
    "archive_film": build_archive,
    "bold_red_poster": build_red,
    "mono_black": build_mono,
    "dual_spread": build_spread,
    "soft_ivory": build_ivory,
    "catalog_index": build_catalog,
    "journal_press": build_journal,
}
SCENES = {
    "editorial_white": scene_editorial,
    "fullbleed_lookbook": scene_lookbook,
    "split_collage": scene_collage,
    "archive_film": scene_archive,
    "bold_red_poster": scene_red,
    "mono_black": scene_mono,
    "dual_spread": scene_spread,
    "soft_ivory": scene_ivory,
    "catalog_index": scene_catalog,
    "journal_press": scene_journal,
}


def build_cuts(piece, products, theme, opts, state):
    ctx = Ctx(piece, products, opts)
    cuts = BUILDERS[theme](ctx, state)
    return ctx, cuts


# ===========================================================================
# 렌더 · 검증
# ===========================================================================
def render_frames(ctx, cuts, theme, opts, frames_dir, flash):
    frames_dir = pathlib.Path(frames_dir)
    frames_dir.mkdir(parents=True, exist_ok=True)
    bounds = []
    acc = 0.0
    for c in cuts:
        acc += float(c["dur"])
        bounds.append(round(acc, 4))
    total_dur = acc
    total_frames = int(round(total_dur * FPS))
    white = Image.new("RGB", (W, H), WHITE)
    scene = SCENES[theme]
    for f in range(total_frames):
        t = f / FPS
        ci = 0
        while ci < len(cuts) - 1 and t >= bounds[ci] - 1e-6:
            ci += 1
        start = 0.0 if ci == 0 else bounds[ci - 1]
        dur = float(cuts[ci]["dur"])
        u = clamp((t - start) / dur)
        img = scene(cuts[ci], u, ctx, opts)
        if img.mode != "RGB":
            img = img.convert("RGB")
        local = f - int(round(start * FPS))
        if flash and ci > 0 and local in (0, 1):
            img = Image.blend(img, white, 0.30 if local == 0 else 0.10)
        img.save(frames_dir / ("%05d.jpg" % (f + 1)), "JPEG", quality=92, subsampling=2, optimize=False)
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
    check_dir = pathlib.Path(check_dir)
    if check_dir.exists():
        for old in check_dir.glob("frame-*.jpg"):
            old.unlink()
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

    # 모션 검사 — 0.4초 vs 0.8초
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="hk10-check-", dir=str(FRAME_TMP.parent)))
    a = rr.still(path, 0.4, tmp / "a.jpg")
    b = rr.still(path, 0.8, tmp / "b.jpg")
    with Image.open(a) as ia, Image.open(b) as ib:
        diff = ImageStat.Stat(ImageChops.difference(ia.convert("L"), ib.convert("L"))).mean[0]
    report["motion_diff_0.4s"] = round(diff, 2)
    if diff < 1.5:
        bad("0.4초 간격 프레임 차이 %.2f — 사실상 정지 화면" % diff)
    shutil.rmtree(tmp, ignore_errors=True)

    fr = frame_trace(path, box=32)
    report["frames"] = len(fr)
    expected_frames = int(round(total * FPS))
    if abs(len(fr) - expected_frames) > 2:
        bad("프레임 수 %d (기대 %d)" % (len(fr), expected_frames))
    df = [0.0] + [sum(abs(a - b) for a, b in zip(fr[i - 1], fr[i])) / float(len(fr[i]))
                  for i in range(1, len(fr))]
    marks_out, bad_marks = [], []
    for i, bt in enumerate(boundary_times, 1):
        f = int(round(bt * FPS))
        if f >= len(df):
            marks_out.append({"at": round(bt, 2), "frame": f, "diff": None})
            bad_marks.append(i)
            continue
        window = df[max(0, f - 1):min(len(df), f + 3)]
        peak = max(window)
        peak_at = max(0, f - 1) + window.index(peak)
        marks_out.append({"at": round(bt, 2), "frame": f, "diff": round(peak, 1), "peak_frame": peak_at})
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


# ===========================================================================
# 프리뷰(컷별 대표 프레임 → 컨택트시트) · 안전영역 검사
# ===========================================================================
def render_preview(piece, products, theme, opts, out_dir):
    global SAFE_CHECK
    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    state = {"images": {}}
    ctx, cuts = build_cuts(piece, products, theme, opts, state)
    VIOLATIONS.clear()
    SAFE_CHECK = True
    tiles = []
    try:
        for ci, cut in enumerate(cuts):
            for tag, uu in (("a", 0.02), ("b", 0.98)):
                img = SCENES[theme](cut, uu, ctx, opts)
                img = img.convert("RGB")
                if tag == "b":
                    p = out_dir / ("%s-%02d%s.png" % (opts.item_id, ci + 1, tag))
                    img.save(p)
                    tiles.append((ci + 1, tag, img.copy()))
    finally:
        SAFE_CHECK = False
    # 컨택트시트: 컷별 a(시작)만, 가로 5~6컷 × 2줄
    tw = 300
    th = int(round(tw * H / W))
    per_row = min(len(tiles), 6)
    rows = (len(tiles) + per_row - 1) // per_row
    sheet = Image.new("RGB", (per_row * (tw + 8) + 8, rows * (th + 8) + 8), (40, 40, 40))
    for i, (ci, tag, im) in enumerate(tiles):
        r, c = divmod(i, per_row)
        sheet.paste(im.resize((tw, th), Image.Resampling.LANCZOS), (8 + c * (tw + 8), 8 + r * (th + 8)))
    sp = out_dir / ("%s-%s-sheet.jpg" % (opts.item_id, theme))
    sheet.save(sp, "JPEG", quality=88)
    return sp, list(VIOLATIONS)


# ===========================================================================
# main
# ===========================================================================
def render_one(item_json, item_id, theme, out_root, opts_ns):
    pack = json.loads(pathlib.Path(item_json).read_text(encoding="utf-8"))
    pieces = pack.get("pieces") or pack.get("items") or []
    piece = next((p for p in pieces if p.get("id") == item_id), None)
    if piece is None:
        raise SystemExit("[x] 편을 찾을 수 없습니다: %s (%s)" % (item_id, item_json))
    if theme not in THEMES:
        raise SystemExit("[x] 알 수 없는 테마: %s (가능: %s)" % (theme, ", ".join(THEME_ORDER)))
    date = opts_ns.date or pack.get("date") or datetime.now(TZ).date().isoformat()
    if not opts_ns.date:
        opts_ns.date = date
    opts_ns.hub_label = re.sub(r"^https?://", "", opts_ns.hub or rr.DEFAULT_HUB).rstrip("/")
    opts_ns.keyword = rr.reel_keyword(piece)
    opts_ns.theme = theme

    products = rr.pack_products(piece)
    dev_issues = rc.dev_problems_for({"편": piece, "상품": products}, "릴스")
    if dev_issues:
        msg = "[x] 개발·내부 용어가 화면에 남아 있습니다 — 렌더를 멈춥니다: %s" % "; ".join(map(str, dev_issues))
        raise SystemExit(msg)
    blob = json.dumps({**{k: piece.get(k) for k in ("cover_title", "reel_hook", "reel_hook_sub", "subtitle", "badge")},
                        "items": piece.get("items")}, ensure_ascii=False)
    price_hits = re.findall(r"\d[\d,]*\s*원(?!칙)", blob)
    if price_hits:
        raise SystemExit("[x] 화면 문구에 금액 표기(실시간 가격 미기입 원칙): %s" % price_hits)

    state = {"images": {}}
    ctx, cuts = build_cuts(piece, products, theme, opts_ns, state)
    cut_durs = [float(c["dur"]) for c in cuts]
    total_dur = sum(cut_durs)
    if not (MIN_DURATION - 1e-6 <= total_dur <= MAX_DURATION + 1e-6):
        raise SystemExit("[x] 총 길이 %.2f초 — %g~%g초여야 합니다" % (total_dur, MIN_DURATION, MAX_DURATION))

    out_root = pathlib.Path(out_root)
    out_dir = out_root if out_root.name == date else out_root / date
    out_path = out_dir / ("%s.mp4" % item_id)
    frame_root = FRAME_TMP.parent if FRAME_TMP.parent.exists() else None
    frames_dir = pathlib.Path(tempfile.mkdtemp(prefix="hk10-frames-%s-" % item_id, dir=str(frame_root)))
    try:
        flash = theme in ("fullbleed_lookbook", "bold_red_poster", "mono_black")
        total_frames, total_dur, boundaries = render_frames(ctx, cuts, theme, opts_ns, frames_dir, flash=flash)
        rr.encode(frames_dir, out_path, total_dur, opts_ns)
    finally:
        shutil.rmtree(frames_dir, ignore_errors=True)
    cover_path = out_dir / ("%s-cover.jpg" % item_id)
    rr.still(out_path, 0.0, cover_path)

    report = {
        "item": item_id, "title": piece.get("title"), "file": str(out_path), "cover": str(cover_path),
        "template": theme, "theme": theme, "theme_index": THEMES[theme]["idx"],
        "template_label": THEMES[theme]["label"], "theme_en": THEMES[theme]["en"],
        "duration": round(total_dur, 3), "frames": total_frames, "fps": FPS, "size": [W, H],
        "cuts": len(cuts), "cut_kinds": [c["kind"] for c in cuts], "cut_seconds": cut_durs,
        "boundaries": boundaries,
        "keyword": opts_ns.keyword,
        "hook": {"main": " / ".join(ctx.title_lines), "sub": ctx.sub, "practical": ""},
        "products": [p.get("name") for p in products],
        "recommended_slot": piece.get("recommended_slot"), "growth_score": piece.get("growth_score"),
        "growth_reason": piece.get("growth_reason"),
        "bgm": None, "audio": "ambient(무음 방지)",
        "ok": True,
    }
    if not opts_ns.no_check:
        check = verify_video(out_path, cut_durs, boundaries)
        report["verify"] = check
        report["ok"] = check["ok"]
    (out_dir / ("%s.json" % item_id)).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return report


def run_manifest(manifest_path, out_root, jobs, opts_ns):
    plan = json.loads(pathlib.Path(manifest_path).read_text(encoding="utf-8"))

    def one(entry):
        cmd = [sys.executable, str(pathlib.Path(__file__).resolve()),
               "--item-json", entry["item_json"], "--item-id", entry["item_id"],
               "--theme", entry["theme"], "--date", entry["date"], "--out", out_root,
               "--handle", opts_ns.handle, "--hub", opts_ns.hub, "--ambient", str(opts_ns.ambient),
               "--crf", str(opts_ns.crf), "--json"]
        if opts_ns.no_check:
            cmd.append("--no-check")
        p = subprocess.run(cmd, cwd=str(REPO), capture_output=True, text=True)
        return entry["item_id"], p.returncode, (p.stdout or "").strip().splitlines()[-1:] , (p.stderr or "").strip()[-400:]

    results = []
    with ThreadPoolExecutor(max_workers=max(1, jobs)) as ex:
        for res in ex.map(one, plan):
            results.append(res)
            print("· %s rc=%d %s" % (res[0], res[1], (res[3] or "")[:200]), flush=True)
    bad = [r for r in results if r[1] != 0]
    print("done %d/%d ok" % (len(results) - len(bad), len(results)))
    return 1 if bad else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="오늘의키티 릴스 — 10가지 매거진·룩북 테마 렌더러")
    ap.add_argument("--item-json")
    ap.add_argument("--item-id")
    ap.add_argument("--theme", choices=THEME_ORDER)
    ap.add_argument("--date", default=None)
    ap.add_argument("--out", default=str(REPO / "assets" / "reels"))
    ap.add_argument("--handle", default=rr.DEFAULT_HANDLE)
    ap.add_argument("--hub", default=rr.DEFAULT_HUB)
    ap.add_argument("--ambient", type=float, default=0.05)
    ap.add_argument("--crf", type=int, default=20)
    ap.add_argument("--no-check", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--preview-dir", default=None, help="컷별 대표 프레임 + 컨택트시트만 만들고 종료")
    ap.add_argument("--manifest", default=None, help="여러 편 일괄 렌더 plan.json")
    ap.add_argument("--jobs", type=int, default=3)
    opts = ap.parse_args(argv)
    opts.hub_label = re.sub(r"^https?://", "", opts.hub or rr.DEFAULT_HUB).rstrip("/")

    if opts.manifest:
        opts.bgm = None
        opts.bgm_volume = 0.5
        return run_manifest(opts.manifest, opts.out, opts.jobs, opts)

    if not (opts.item_json and opts.item_id and opts.theme):
        raise SystemExit("[x] --item-json · --item-id · --theme 가 필요합니다 (또는 --manifest)")
    if opts.preview_dir:
        pack = json.loads(pathlib.Path(opts.item_json).read_text(encoding="utf-8"))
        piece = next(p for p in (pack.get("pieces") or pack.get("items") or []) if p.get("id") == opts.item_id)
        opts.date = opts.date or pack.get("date") or datetime.now(TZ).date().isoformat()
        opts.keyword = rr.reel_keyword(piece)
        opts.theme = opts.theme
        products = rr.pack_products(piece)
        sp, viol = render_preview(piece, products, opts.theme, opts, opts.preview_dir)
        print("preview:", sp, "· safe violations:", len(viol))
        for v in viol[:20]:
            print("  !", v)
        return 0 if not viol else 3

    opts.bgm = None
    opts.bgm_volume = 0.5
    report = render_one(opts.item_json, opts.item_id, opts.theme, opts.out, opts)
    if opts.json:
        print(json.dumps(report, ensure_ascii=False))
    else:
        print("=" * 74)
        print("릴스(10테마) · %s · %s" % (opts.item_id, report["title"]))
        print("테마:", report["theme_index"], report["template_label"], "(%s)" % report["theme"])
        print("컷:", " + ".join(report["cut_kinds"]), "→ %d컷 · %.2f초" % (report["cuts"], report["duration"]))
        if "verify" in report:
            v = report["verify"]
            print("검증:", "통과" if v["ok"] else "실패 — " + "; ".join(v["problems"]))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
