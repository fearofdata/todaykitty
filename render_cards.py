#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
헬로키티 허브 카드뉴스 → 1080×1350 JPEG 렌더러
====================================================
`data.json` 의 아이템 하나를 골라 인스타그램 캐러셀용 카드를 **서버에서 직접** 그려
`assets/cards/YYYY-MM-DD/1.jpg …` 로 저장한다.

2026-12-12 확정 구성 — 팩(insta-pack)은 **1상품 1장**
- 팩 항목에 `items[]` 가 있으면: 표지(1, 상품 사진 콜라주) + 상품 N장 + 마무리(랩업·todaykitty.kr·CTA) = **N+2장**
- `items[]` 가 없으면: 기존 단일 아이템 5장(cover·table·detail·guide·cta)
- 기본 테마는 밀크 화이트 라이트(milk): 거의 순수 흰 배경 + 다크 차콜 본문 + 로즈 레드 #E6004C 포인트

왜 굳이 서버 렌더링인가?
- Instagram Graph API 캐러셀은 **공개 HTTPS JPEG URL** 만 받는다(PNG·로컬 파일 불가).
  그래서 카드 파일을 GitHub Pages(=저장소에 커밋) 경로에 미리 만들어 두고, 그 URL 을 발행 스크립트에 넘긴다.
- 이 환경에는 Chromium/Playwright 가 없고 Pillow + 한글 폰트(Noto Sans CJK KR)가 있으므로
  card-generator.html 의 레이아웃·팔레트를 Pillow 로 그대로 옮겨 그린다(미리보기와 같은 디자인 언어).

사용법
------
    python3 render_cards.py --id seven-wreath-set
    python3 render_cards.py --latest --date 2026-12-12
    python3 render_cards.py --item-json insta-pack-2026-12-12.json --item-id pack-1212-weekend-new
    python3 render_cards.py --id seven-wreath-set --out assets/cards --quality 92 --json
    python3 render_cards.py --verify assets/cards/2026-12-12/pack-1212-weekend-new

옵션
----
    --id ID            data.json 아이템 id
    --latest           --id 대신 data.json 에서 date 가 가장 최근인 아이템 사용
    --date YYYY-MM-DD  출력 폴더 날짜 (기본: 오늘, Asia/Seoul)
    --out DIR          기준 폴더 (기본: 이 폴더의 assets/cards)
    --handle TEXT      카드 우상단 계정 핸들 (기본: @todaykitty.kr)
    --brand TEXT       카드 좌상단 브랜드 문구
    --accent HEX       강조색 (기본: #E6004C)
    --theme milk|light|dark  배경 테마 (기본: milk · light는 milk 별칭)
    --hub URL          CTA 카드에 넣을 허브 주소
    --image PATH       표지·디테일 카드에 넣을 실물 컷(직접 찍은 사진/공식 제공 이미지)
    --quality N        JPEG 품질 (기본 92)
    --verify DIR       렌더 없이 해당 폴더의 카드 규격(1080×1350 JPEG)만 검사
    --json             결과를 JSON 한 줄로 출력(자동화용)

폰트
----
    기본: /usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf
    환경변수 HK_FONT_REGULAR / HK_FONT_BOLD 로 교체 가능(Pretendard 등).
    Bold 파일이 없으면 외곽선(stroke)으로 굵기를 흉내 낸다.
"""

from __future__ import annotations

import argparse
import contextlib
import json
import os
import pathlib
import sys
from datetime import date, datetime
from zoneinfo import ZoneInfo

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps

HERE = pathlib.Path(__file__).resolve().parent
DATA_PATH = HERE / "data.json"
TZ = ZoneInfo("Asia/Seoul")

W, H = 1080, 1350
PAD = 72
# 인스타 프로필 3열 그리드는 4:5(1080×1350) 카드의 좌우를 잘라 중앙 3:4로 보여 준다.
# 표지(1.jpg)는 이 안전 여백(x = 135~945) 안에 로고·제목·사진을 모두 넣어야 1글자도 안 잘린다.
SAFE_X = 135

DEFAULT_HANDLE = "@todaykitty.kr"
DEFAULT_BRAND = "오늘의키티"
# A안 리본 로고(확정본). 카드 좌상단 브랜드 블록에 쓴다.
LOGO_PATH = os.environ.get("HK_LOGO") or str(HERE / "assets" / "logo" / "todaykitty-logo-transparent.png")
DEFAULT_ACCENT = "#E6004C"
DEFAULT_HUB = "https://todaykitty.kr"
DEFAULT_THEME = "milk"

# 공식 채널 (2026-12-12 확정) — 캡션·CTA 카드에 같은 값으로 들어간다.
PROFILE_LINK = "https://todaykitty.kr"
PROFILE_LINK_LABEL = "todaykitty.kr"
INSTAGRAM_URL = "https://www.instagram.com/todaykitty.kr/"
CONTACT_EMAIL = "todaykitty.kr@gmail.com"

FONT_CANDIDATES_REGULAR = [
    os.environ.get("HK_FONT_REGULAR", ""),
    "/workspace/assets/fonts/NotoSansKR-Regular.ttf",
    "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/nanum/NanumGothic.ttf",
    "/System/Library/Fonts/AppleSDGothicNeo.ttc",
]
FONT_CANDIDATES_BOLD = [
    os.environ.get("HK_FONT_BOLD", ""),
    "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Bold.otf",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/truetype/nanum/NanumGothicBold.ttf",
]
EMOJI_FONT = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

# 2026-12-12 확정: 기본 테마는 거의 순수 밀크 화이트(#FFFDFD~#FFF9FA) + 다크 차콜 본문 + 로즈 레드 포인트.
PAL = {
    "dark": {
        "bg": (22, 23, 27), "bg2": (33, 35, 44),
        "ink": (255, 255, 255), "sub": (183, 186, 199), "muted": (127, 132, 147),
        "line": (255, 255, 255, 26), "card": (255, 255, 255, 13), "dot": (255, 255, 255, 13),
        "glow": 0.42,
    },
    "milk": {
        "bg": (255, 254, 254), "bg2": (255, 250, 251),
        "ink": (30, 27, 28), "sub": (94, 88, 90), "muted": (152, 144, 147),
        "line": (30, 20, 25, 24), "card": (255, 255, 255, 244), "dot": (30, 20, 25, 8),
        "glow": 0.03,
    },
}
# 이전 라이트 테마(진한 핑크 크림)는 폐기 — light 요청도 밀크 화이트로 그린다.
PAL["light"] = PAL["milk"]


# ---------------------------------------------------------------------------
# 색 / 폰트 유틸
# ---------------------------------------------------------------------------
def hex_rgb(value: str):
    value = (value or DEFAULT_ACCENT).lstrip("#")
    if len(value) == 3:
        value = "".join(c * 2 for c in value)
    try:
        return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))
    except ValueError:
        return hex_rgb(DEFAULT_ACCENT)


def rgba(color, alpha: float):
    r, g, b = color[:3]
    return (r, g, b, max(0, min(255, int(round(alpha * 255)))))


def first_existing(paths):
    for path in paths:
        if path and pathlib.Path(path).exists():
            return path
    return None


class Fonts:
    def __init__(self):
        self.regular_path = first_existing(FONT_CANDIDATES_REGULAR)
        self.bold_path = first_existing(FONT_CANDIDATES_BOLD)
        if not self.regular_path:
            raise SystemExit("[x] 한글 폰트를 찾을 수 없습니다. HK_FONT_REGULAR 환경변수로 지정하세요.")
        self._cache = {}

    def get(self, size: int, weight: int = 500):
        size = max(8, int(round(size)))
        bold = weight >= 700 and bool(self.bold_path)
        key = (size, bold)
        if key not in self._cache:
            path = self.bold_path if bold else self.regular_path
            self._cache[key] = ImageFont.truetype(path, size)
        return self._cache[key]

    @staticmethod
    def stroke_for(size: int, weight: int) -> int:
        """Bold 폰트가 없을 때 굵기를 흉내 내는 외곽선 두께."""
        if weight >= 900:
            return max(1, int(round(size * 0.035)))
        if weight >= 700:
            return max(1, int(round(size * 0.022)))
        return 0


FONTS: Fonts | None = None


def get_fonts():
    global FONTS
    if FONTS is None:
        FONTS = Fonts()
    return FONTS


# ---------------------------------------------------------------------------
# 텍스트 배치
# ---------------------------------------------------------------------------
def text_width(draw, txt: str, size: int, weight: int = 500) -> float:
    font = get_fonts().get(size, weight)
    return draw.textlength(txt, font=font)


def wrap_text(draw, txt: str, max_w: float, size: int, weight: int = 500):
    """한글 위주 줄바꿈: 공백 단위로 붙여 보고, 넘치면 글자 단위로 자른다."""
    txt = (txt or "").replace("\n", " ")
    lines, cur = [], ""
    for word in txt.split(" "):
        candidate = word if not cur else cur + " " + word
        if text_width(draw, candidate, size, weight) <= max_w:
            cur = candidate
            continue
        if cur:
            lines.append(cur)
            cur = ""
        # 단어 하나가 폭을 넘는 경우 글자 단위로 자른다
        buf = ""
        for ch in word:
            if text_width(draw, buf + ch, size, weight) <= max_w:
                buf += ch
            else:
                if buf:
                    lines.append(buf)
                buf = ch
        cur = buf
    if cur:
        lines.append(cur)
    return lines or [""]


def fit_text(draw, txt: str, max_w: float, max_lines: int, max_size: int,
             min_size: int, weight: int = 500):
    """폭·줄수에 맞는 가장 큰 글자 크기와 줄 목록을 돌려준다."""
    size = max_size
    while size > min_size:
        lines = wrap_text(draw, txt, max_w, size, weight)
        if len(lines) <= max_lines:
            return lines, size
        size -= 2
    return wrap_text(draw, txt, max_w, min_size, weight)[:max_lines], min_size


def wrap_paragraphs(draw, txt: str, max_w: float, size: int, weight: int = 500):
    """\n 으로 끊은 문단을 각각 줄바꿈해 이어 붙인다(직접 넣은 줄바꿈을 살린다)."""
    out = []
    for seg in str(txt or "").split("\n"):
        out.extend(wrap_text(draw, seg, max_w, size, weight))
    return out or [""]


def fit_multiline(draw, txt: str, max_w: float, max_lines: int, max_size: int,
                  min_size: int, weight: int = 500):
    """문단 줄바꿈을 지키면서 폭·줄수에 맞는 가장 큰 글자 크기를 찾는다."""
    size = max_size
    while size > min_size:
        lines = wrap_paragraphs(draw, txt, max_w, size, weight)
        if len(lines) <= max_lines:
            return lines, size
        size -= 2
    return wrap_paragraphs(draw, txt, max_w, min_size, weight)[:max_lines], min_size


def ellipsize(draw, txt: str, max_w: float, size: int, weight: int = 500) -> str:
    txt = str(txt or "")
    if text_width(draw, txt, size, weight) <= max_w:
        return txt
    cut = txt
    while cut and text_width(draw, cut + "…", size, weight) > max_w:
        cut = cut[:-1]
    return (cut + "…") if cut else ""


def draw_lines(draw, lines, x: float, y_top: float, line_h: float, color,
               size: int, weight: int = 500, align: str = "left", max_w: float = 0):
    """줄 목록을 그리고 다음 y 를 돌려준다. align: left|center|right"""
    font = get_fonts().get(size, weight)
    stroke = Fonts.stroke_for(size, weight)
    y = y_top
    for line in lines:
        if align == "center":
            draw.text((x, y), line, font=font, fill=color, anchor="ma",
                      stroke_width=stroke, stroke_fill=color)
        elif align == "right":
            draw.text((x, y), line, font=font, fill=color, anchor="ra",
                      stroke_width=stroke, stroke_fill=color)
        else:
            draw.text((x, y), line, font=font, fill=color, anchor="la",
                      stroke_width=stroke, stroke_fill=color)
        y += line_h
    return y


def pill(draw, txt: str, x: float, y: float, *, size: int = 24, weight: int = 800,
         fill=None, stroke=None, color=None, pad_x: int = 20, align: str = "left",
         pad_y: int = 12):
    font = get_fonts().get(size, weight)
    width = draw.textlength(txt, font=font)
    box_w = width + pad_x * 2
    box_h = size + pad_y * 2
    left = x if align == "left" else x - box_w
    top = y
    draw.rounded_rectangle([left, top, left + box_w, top + box_h], radius=box_h / 2,
                           fill=fill, outline=stroke, width=2 if stroke else 0)
    draw.text((left + box_w / 2, top + box_h / 2 - size * 0.04), txt, font=font,
              fill=color, anchor="mm",
              stroke_width=Fonts.stroke_for(size, weight), stroke_fill=color)
    return box_h


# ---------------------------------------------------------------------------
# 배경 / 공통 프레임
# ---------------------------------------------------------------------------
def paint_base(theme: str, accent):
    """배경(RGB)을 만든다. 이후 모든 그리기는 ImageDraw.Draw(img, "RGBA") 로 알파 합성한다."""
    p = PAL[theme]
    img = Image.new("RGB", (W, H), p["bg"])
    draw = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        col = tuple(int(p["bg"][i] + (p["bg2"][i] - p["bg"][i]) * t) for i in range(3))
        draw.line([(0, y), (W, y)], fill=col)

    # 우상단 강조색 글로우: 반지름에 따라 선형으로 사라지는 마스크(사각 경계 없음)
    cx, cy, radius = int(W * 0.86), -110, 900
    gradient = Image.radial_gradient("L").resize((radius * 2, radius * 2))
    glow_a = p.get("glow", 0.42)
    lut = [max(0, min(255, int(255 * glow_a * (1 - 1.41421356 * (v / 255))))) for v in range(256)]
    mask = gradient.point(lut)
    patch = Image.new("RGBA", (radius * 2, radius * 2), rgba(accent, 255))
    patch.putalpha(mask)
    glow_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    glow_layer.alpha_composite(patch, (cx - radius, cy - radius))
    img = Image.alpha_composite(img.convert("RGBA"), glow_layer).convert("RGB")

    # 도트 그리드
    draw = ImageDraw.Draw(img, "RGBA")
    dot = p["dot"]
    y = 44
    while y < H:
        x = 44
        while x < W:
            draw.ellipse([x - 1.5, y - 1.5, x + 1.5, y + 1.5], fill=dot)
            x += 52
        y += 52
    return img


_LOGO_CACHE: dict = {}


def logo_mark(height: int):
    """A안 리본 로고 PNG에서 리본 마크만 잘라 height 에 맞춰 돌려준다.

    원본은 리본(위) + '오늘의키티' 워드마크(아래) 2단 구성이다. 카드에서는 워드마크가
    작아지면 뭉개지므로 리본 마크만 쓰고, 브랜드 문구는 카드 폰트로 직접 그린다.
    로고 파일이 없거나 깨져 있으면 None 을 돌려주고 브랜드 문구만 그린다.
    """
    if height in _LOGO_CACHE:
        return _LOGO_CACHE[height]
    mark = None
    try:
        raw = Image.open(LOGO_PATH).convert("RGBA")
        w, h = raw.size
        top = raw.crop((0, 0, w, int(h * 0.66)))  # 리본 블록까지만(워드마크 제외)
        box = top.split()[-1].getbbox()
        if box:
            mark = raw.crop(box)
            ratio = height / mark.height
            mark = mark.resize((max(1, int(mark.width * ratio)), height), Image.LANCZOS)
    except Exception:  # noqa: BLE001 - 로고가 없어도 카드는 계속 그린다
        mark = None
    _LOGO_CACHE[height] = mark
    return mark


def draw_brand(img, draw, p, accent, brand: str, handle: str, handle_left: bool = False):
    """좌상단 브랜드 블록: 리본 로고 + 오늘의키티 / @todaykitty.kr.

    인스타 캐러셀은 우상단에 장수 아이콘을 겹쳐 그리므로 브랜드는 좌상단에만 두고
    우상단은 배지 자리로 비워 둔다(handle_left 는 예전 옵션 호환용).
    """
    mark = logo_mark(58)
    x = PAD
    if mark is not None:
        img.paste(mark, (int(x), 58), mark)
        x += mark.width + 16
    draw.text((x, 76), brand, font=get_fonts().get(28, 700), fill=p["ink"], anchor="lm",
              stroke_width=Fonts.stroke_for(28, 700), stroke_fill=p["ink"])
    if handle:
        draw.text((x, 106), handle, font=get_fonts().get(20, 600), fill=p["muted"], anchor="lm")
    return ImageDraw.Draw(img, "RGBA")


def draw_footer(draw, p, item, page_no: int, total: int, source: str | None = None):
    draw.line([(PAD, H - 96), (W - PAD, H - 96)], fill=p["line"], width=1)
    if source:
        src = source
    else:
        src = "출처 · " + (item.get("store") or "판매처 확인")
        if item.get("date_label"):
            src += " / " + item["date_label"]
    draw.text((PAD, H - 58), src, font=get_fonts().get(21, 500), fill=p["muted"], anchor="lm")
    draw.text((W - PAD, H - 58), "%02d / %02d" % (page_no, total), font=get_fonts().get(22, 700),
              fill=p["muted"], anchor="rm")


def dday_text(item):
    dd = item.get("dday") or {}
    today = datetime.now(TZ).date()
    pre = (dd.get("label") + " ") if dd.get("label") else ""

    def parse(value):
        try:
            return date.fromisoformat(value)
        except (TypeError, ValueError):
            return None

    start, end = parse(dd.get("from")), parse(dd.get("to"))
    if dd.get("type") == "always" or (not start and not end):
        return "상시 판매" if dd.get("type") == "always" else "진행 중"
    if end:
        left = (end - today).days
        if left < 0:
            return "종료"
        if left == 0:
            return pre + "D-DAY"
        return pre + "D-" + str(left)
    since = (today - start).days
    if since < 0:
        return (pre if pre else "오픈 ") + "D" + str(since)
    if since == 0:
        return "오늘 시작"
    return "진행 중 D+" + str(since)


def channel_text(item):
    ct = item.get("channel_type")
    return "온라인+매장" if ct == "both" else "온라인" if ct == "online" else "매장"


def load_item(item_id: str | None, latest: bool, path: str | None = None):
    source = pathlib.Path(path) if path else DATA_PATH
    if not source.exists():
        raise SystemExit("[x] 아이템 파일 없음: %s" % source)
    data = json.loads(source.read_text(encoding="utf-8"))
    items = data.get("items") or data.get("pieces") or ([data] if data.get("id") else [])
    if not items:
        raise SystemExit("[x] items/pieces 가 비어 있습니다: %s" % source)
    if item_id:
        for item in items:
            if item.get("id") == item_id:
                return item
        raise SystemExit("[x] %s 에 id=%s 아이템이 없습니다" % (source.name, item_id))
    if latest:
        return max(items, key=lambda it: (it.get("date") or "", it.get("id") or ""))
    return items[0]


def build_slides(item):
    """편의 구성: items[] 가 있으면 표지(1) + 상품 N장 + 마무리(1) = N+2장.

    인스타 캐러셀 한도(10장) 안에서 편별 항목 수에 맞춰 자연스럽게 늘어난다.
    items[] 가 없는 예전 단일 아이템은 기존 5장 구성(cover·table·detail·guide·cta)을 그대로 쓴다.
    """
    prods = [x for x in (item.get("items") or []) if isinstance(x, dict)]
    if prods:
        n = len(prods)
        slides = [{"layout": "bundle", "items": prods}]
        if item.get("teaser"):
            # 티저 퍼널: 표지 1 + 맛보기 N(사진·훅 한 줄, 체크리스트는 목록으로) + todaykitty.kr 랩업 1
            for prod in prods:
                layout = "checklist" if prod.get("bullets") else "teaser"
                slides.append({"layout": layout, "item": prod})
            slides.append({"layout": "closing", "items": prods})
            return slides
        for prod in prods:
            layout = "checklist" if prod.get("bullets") else "product"
            slides.append({"layout": layout, "item": prod})
        slides.append({"layout": "closing", "items": prods})
        return slides
    return [slide_for(item, i) for i in range(5)]


def slide_for(item, index):
    slides = item.get("card_slides") or []
    defaults = [
        {"type": "cover", "layout": "cover", "tag": item.get("category", "신상"),
         "title": item.get("title", ""), "subtitle": item.get("subtitle", "")},
        {"type": "table", "layout": "table", "title": "가격표"},
        {"type": "detail", "layout": "detail", "title": "실물 포인트"},
        {"type": "guide", "layout": "guide", "title": "재고 확인 가이드"},
        {"type": "cta", "layout": "cta", "title": "댓글에 [키티] 남겨주세요"},
    ]
    base = defaults[index] if index < len(defaults) else {"layout": "detail"}
    if index < len(slides) and isinstance(slides[index], dict):
        merged = dict(base)
        merged.update(slides[index])
        return merged
    return base


# ---------------------------------------------------------------------------
# 레이아웃
# ---------------------------------------------------------------------------
def draw_slide_cover(img, draw, item, slide, p, accent, state):
    pill(draw, slide.get("tag") or item.get("category") or "신상", PAD, 158, size=24, weight=800,
         fill=rgba(accent, 0.16), stroke=rgba(accent, 0.5), color=accent)
    pill(draw, dday_text(item), W - PAD, 158, size=26, weight=900, fill=accent,
         color=(255, 255, 255), align="right")

    # 비주얼: 실물 컷이 있으면 사진, 없으면 이모지 원
    if state.get("photo") is not None:
        box = (PAD, 262, W - PAD, 262 + 492)
        draw_photo(img, state["photo"], box, radius=26, accent=accent)
        draw = ImageDraw.Draw(img, "RGBA")
        text_top = 804
    else:
        cx, cy, r = W // 2, 508, 98
        for i in range(28, 0, -1):
            ratio = i / 28
            draw.ellipse([cx - r * ratio, cy - r * ratio, cx + r * ratio, cy + r * ratio],
                         fill=rgba(accent, 0.10 * (1 - ratio) + 0.02))
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=rgba(accent, 0.55), width=3)
        draw.text((cx, cy), item.get("icon") or "🎀", font=emoji_font(92), anchor="mm",
                  embedded_color=True)
        text_top = 804

    inner_w = W - PAD * 2
    lines, size = fit_text(draw, slide.get("title") or item.get("title") or "", inner_w, 2, 96, 56, 900)
    after = draw_lines(draw, lines, PAD, text_top, size * 1.14, p["ink"], size, 900, "left")

    sub = slide.get("subtitle") or item.get("subtitle") or ""
    if sub:
        s_lines, s_size = fit_text(draw, sub, inner_w, 2, 32, 24, 500)
        draw_lines(draw, s_lines, PAD, after + 20, s_size * 1.36, p["sub"], s_size, 500, "left")

    price = item.get("price") or ""
    if not price and item.get("content_type") in ("popup", "fandom"):
        # 팝업·팬덤 항목은 가격이 아니라 일정을 큰 글씨로 보여 준다.
        price = item.get("date_label") or "일정 확인"
    if not price:
        price = "가격 미확인"
    draw.text((PAD, 1132), price, font=get_fonts().get(58, 900), fill=accent, anchor="la",
              stroke_width=Fonts.stroke_for(58, 900), stroke_fill=accent)
    if item.get("store"):
        store_txt = item["store"] + ((" · " + item["sale_method"]) if item.get("sale_method") else "")
        draw.text((W - PAD, 1152), store_txt, font=get_fonts().get(23, 700), fill=p["muted"], anchor="ra")


def draw_slide_table(img, draw, item, slide, p, accent, state):
    lines, size = fit_text(draw, slide.get("title") or "한눈에 보는 가격표", 880, 2, 62, 42, 900)
    y = draw_lines(draw, lines, PAD, 178, size * 1.16, p["ink"], size, 900, "left")

    note = slide.get("note") or " · ".join(x for x in [item.get("date_label"), item.get("store")] if x)
    if note:
        n_lines, _ = fit_text(draw, note, 900, 1, 25, 19, 500)
        draw.text((PAD, y + 12), n_lines[0], font=get_fonts().get(25, 500), fill=p["muted"], anchor="la")

    rows = (item.get("price_table") or [])[:7]
    if not rows:
        rows = [{"name": r[0], "released": "", "price": r[1], "channel": ""} for r in (item.get("specs") or [])]
        if not rows:
            rows = [{"name": item.get("title", ""), "released": "", "price": item.get("price") or "가격 미확인",
                     "channel": ""}]

    top = 386
    col_x = [PAD, 492, 648, 836]
    col_w = [400, 140, 172, 172]
    for label, x in zip(["품명", "발매일", "가격", "온·오프라인"], col_x):
        draw.text((x, top), label, font=get_fonts().get(21, 700), fill=p["muted"], anchor="lm")

    draw.line([(PAD, top + 30), (W - PAD, top + 30)], fill=p["line"], width=2)

    row_top = top + 46
    avail = H - 190 - row_top
    row_h = min(104, int(avail / max(len(rows), 1)))
    name_size = 25 if len(rows) > 5 else 28

    for i, row in enumerate(rows):
        ry = row_top + i * row_h
        if i % 2 == 1:
            fill = rgba((255, 255, 255), 0.028) if state["theme"] == "dark" else rgba(accent, 0.045)
            draw.rounded_rectangle([64, ry + 4, W - 64, ry + row_h - 4], radius=12, fill=fill)

        name_lines = wrap_text(draw, row.get("name", ""), col_w[0], name_size, 700)
        if len(name_lines) > 2:
            name_lines = [name_lines[0], name_lines[1][:-1] + "…"] if len(name_lines[1]) > 1 else [name_lines[0]]
        block_h = len(name_lines) * name_size * 1.25
        ny = ry + row_h / 2 - block_h / 2 + name_size * 0.9
        for line in name_lines:
            draw.text((col_x[0], ny), line, font=get_fonts().get(name_size, 700), fill=p["ink"], anchor="lm",
                      stroke_width=Fonts.stroke_for(name_size, 700), stroke_fill=p["ink"])
            ny += name_size * 1.25

        draw.text((col_x[1], ry + row_h / 2), row.get("released") or "-",
                  font=get_fonts().get(22, 600), fill=p["muted"], anchor="lm")
        draw.text((col_x[2], ry + row_h / 2), row.get("price") or "-",
                  font=get_fonts().get(24, 900), fill=accent, anchor="lm",
                  stroke_width=Fonts.stroke_for(24, 900), stroke_fill=accent)
        draw.text((col_x[3], ry + row_h / 2), row.get("channel") or "-",
                  font=get_fonts().get(21, 600), fill=p["sub"], anchor="lm")

    draw.text((PAD, H - 124), "가격은 확인 시점 기준 · 판매처 사정에 따라 달라질 수 있습니다",
              font=get_fonts().get(20, 500), fill=p["muted"], anchor="ls")

    row_end = row_top + len(rows) * row_h
    if row_end < H - 400:
        info_top = row_end + 34
        bw = (W - PAD * 2 - 32) / 3
        boxes = [
            ("판매 방식", item.get("sale_method") or "판매처 확인"),
            ("구매 채널", channel_text(item)),
            ("재고 확인", (item.get("stock_guide") or {}).get("app") or "매장 문의"),
        ]
        for i, (label, value) in enumerate(boxes):
            bx = PAD + i * (bw + 16)
            draw.rounded_rectangle([bx, info_top, bx + bw, info_top + 116], radius=16,
                                   fill=p["card"], outline=p["line"], width=2)
            draw.text((bx + 18, info_top + 18), label, font=get_fonts().get(19, 700),
                      fill=p["muted"], anchor="la")
            v_lines, v_size = fit_text(draw, value, bw - 36, 1, 27, 18, 800)
            draw.text((bx + 18, info_top + 52), v_lines[0], font=get_fonts().get(v_size, 800),
                      fill=p["ink"], anchor="la")


def draw_slide_detail(img, draw, item, slide, p, accent, state):
    lines, size = fit_text(draw, slide.get("title") or "실물 포인트", 900, 2, 62, 42, 900)
    draw_lines(draw, lines, PAD, 178, size * 1.16, p["ink"], size, 900, "left")

    bullets = slide.get("bullets") or [("%s · %s" % (r[0], r[1])) for r in (item.get("specs") or [])[:3]]
    bullets = bullets[:5]
    start_y = 330
    if state.get("photo") is not None:
        draw_photo(img, state["photo"], (PAD, 320, W - PAD, 320 + 400), radius=24, accent=accent)
        draw = ImageDraw.Draw(img, "RGBA")
        start_y = 780

    avail = H - 180 - start_y
    count = max(len(bullets), 1)
    text_w = 780
    base_size = 36 if len(bullets) > 3 else 40

    prepared = []
    for bullet in bullets:
        b_lines, b_size = fit_text(draw, bullet, text_w, 3, base_size, 26, 600)
        prepared.append({"lines": b_lines, "size": b_size, "block_h": len(b_lines) * b_size * 1.3})
    total_h = sum(x["block_h"] for x in prepared)
    gap = min(90, max(26, (avail - total_h) / count))
    content_h = total_h + gap * max(count - 1, 0)
    # 내용이 적으면 위쪽에 붙이고, 넘칠 때만 중앙 정렬
    cy = start_y + min(48, max(0, (avail - content_h) / 2))

    for i, block in enumerate(prepared):
        draw.ellipse([106 - 27, cy + 30 - 27, 106 + 27, cy + 30 + 27],
                     fill=rgba(accent, 0.16), outline=rgba(accent, 0.55), width=2)
        draw.text((106, cy + 31), "%02d" % (i + 1), font=get_fonts().get(23, 900),
                  fill=accent, anchor="mm",
                  stroke_width=Fonts.stroke_for(23, 900), stroke_fill=accent)
        draw_lines(draw, block["lines"], 156, cy + 30 - block["block_h"] / 2 + block["size"] * 0.12,
                   block["size"] * 1.3, p["ink"], block["size"], 600, "left")
        cy += block["block_h"] + gap


def draw_slide_guide(img, draw, item, slide, p, accent, state):
    lines, size = fit_text(draw, slide.get("title") or "재고 확인 가이드", 900, 2, 62, 42, 900)
    y = draw_lines(draw, lines, PAD, 178, size * 1.16, p["ink"], size, 900, "left")

    sg = item.get("stock_guide") or {}
    app = slide.get("app") or sg.get("app") or "판매처 앱"
    pill(draw, "앱 · " + app, PAD, y + 34, size=24, weight=800,
         fill=rgba(accent, 0.16), stroke=rgba(accent, 0.5), color=accent)

    steps = (slide.get("steps") or sg.get("steps") or [])[:4]
    box_top = max(y + 100, 400)
    tip = slide.get("tip") or sg.get("tip") or ""
    tip_h = 118 if tip else 0
    avail = H - 190 - tip_h - box_top
    step_h = min(150, int(avail / max(len(steps), 1)) - 14)

    for i, step in enumerate(steps):
        by = box_top + i * (step_h + 16)
        draw.rounded_rectangle([PAD, by, W - PAD, by + step_h], radius=18,
                               fill=p["card"], outline=p["line"], width=2)
        draw.text((104, by + step_h / 2), str(i + 1), font=get_fonts().get(30, 900),
                  fill=rgba(accent, 0.9), anchor="lm",
                  stroke_width=Fonts.stroke_for(30, 900), stroke_fill=rgba(accent, 0.9))
        s_lines, s_size = fit_text(draw, step, 800, 2, 31, 24, 600)
        block_h = len(s_lines) * s_size * 1.3
        draw_lines(draw, s_lines, 156, by + step_h / 2 - block_h / 2 + s_size * 0.1,
                   s_size * 1.3, p["ink"], s_size, 600, "left")

    if tip:
        ty = H - 190 - 118
        draw.rounded_rectangle([PAD, ty, W - PAD, ty + 112], radius=16, fill=rgba(accent, 0.07))
        draw.rounded_rectangle([PAD, ty, PAD + 6, ty + 112], radius=3, fill=accent)
        draw.text((96, ty + 16), "TIP", font=get_fonts().get(20, 800), fill=accent, anchor="la",
                  stroke_width=Fonts.stroke_for(20, 800), stroke_fill=accent)
        t_lines, t_size = fit_text(draw, tip, 840, 2, 25, 19, 500)
        draw_lines(draw, t_lines, 96, ty + 46, t_size * 1.35, p["sub"], t_size, 500, "left")


def draw_slide_cta(img, draw, item, slide, p, accent, state):
    # 배경 이모지 워터마크 (작은 컬러 이모지를 키워서 은은하게)
    try:
        tile = Image.new("RGBA", (200, 200), (0, 0, 0, 0))
        ImageDraw.Draw(tile).text((100, 100), item.get("icon") or "🎀", font=emoji_font(120),
                                  anchor="mm", embedded_color=True)
        tile = tile.resize((430, 430), Image.LANCZOS)
        alpha = tile.split()[3].point(lambda v: int(v * (0.10 if state["theme"] == "dark" else 0.16)))
        tile.putalpha(alpha)
        watermark = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        watermark.alpha_composite(tile, (W // 2 - 215, 1090 - 215))
        img.paste(Image.alpha_composite(img.convert("RGBA"), watermark).convert("RGB"), (0, 0))
        draw = ImageDraw.Draw(img, "RGBA")
    except Exception:  # noqa: BLE001 - 이모지 폰트가 없으면 워터마크만 생략
        pass

    lines, size = fit_text(draw, slide.get("title") or "댓글에 [키티] 남겨주세요", 900, 3, 88, 52, 900)
    after = draw_lines(draw, lines, W / 2, 300, size * 1.2, p["ink"], size, 900, "center")

    body = slide.get("body") or "재고 조회 링크와 판매처 바로가기를 DM으로 보내드려요"
    b_lines, b_size = fit_text(draw, body, 840, 3, 36, 26, 500)
    by = after + 36
    draw_lines(draw, b_lines, W / 2, by, b_size * 1.42, p["sub"], b_size, 500, "center")

    box_y = max(by + len(b_lines) * b_size * 1.42 + 54, 800)
    box_w, box_h = 620, 104
    box_x = (W - box_w) / 2
    draw.rounded_rectangle([box_x, box_y, box_x + box_w, box_y + box_h], radius=52,
                           fill=rgba(accent, 0.14), outline=rgba(accent, 0.6), width=2)
    draw.text((W / 2, box_y + box_h / 2 + 2), "댓글에 [키티] 남기기", font=get_fonts().get(38, 900),
              fill=accent, anchor="mm",
              stroke_width=Fonts.stroke_for(38, 900), stroke_fill=accent)

    draw.text((W / 2, box_y + box_h + 92), state["handle"], font=get_fonts().get(52, 900),
              fill=p["ink"], anchor="mm",
              stroke_width=Fonts.stroke_for(52, 900), stroke_fill=p["ink"])

    # 프로필 링크(리틀리) — 워터마크 위에 겹치므로 얇은 알약 배경을 깔아 가독성을 확보한다.
    link_font = get_fonts().get(26, 600)
    link_y = box_y + box_h + 150
    link_w = draw.textlength(PROFILE_LINK_LABEL, font=link_font)
    pill = (0, 0, 0, 96) if state["theme"] == "dark" else (255, 255, 255, 168)
    draw.rounded_rectangle([W / 2 - link_w / 2 - 26, link_y - 30, W / 2 + link_w / 2 + 26, link_y + 30],
                           radius=30, fill=pill)
    draw.text((W / 2, link_y + 1), PROFILE_LINK_LABEL, font=link_font, fill=p["sub"], anchor="mm")

    if state.get("hub"):
        draw.text((W / 2, box_y + box_h + 194), state["hub"], font=get_fonts().get(22, 500),
                  fill=p["muted"], anchor="mm")


def soft_shadow(img, box, radius: int, blur: int = 18, alpha: int = 26, offset: int = 10):
    """흰 배경에서 사진이 뜨도록 부드러운 그림자를 깐다."""
    x1, y1, x2, y2 = [int(v) for v in box]
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([x1, y1 + offset, x2, y2 + offset], radius=radius, fill=alpha)
    mask = mask.filter(ImageFilter.GaussianBlur(blur))
    overlay = Image.new("RGBA", img.size, (86, 58, 70, 255))
    overlay.putalpha(mask)
    img.paste(Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB"), (0, 0))


def draw_photo(img, photo, box, radius: int, accent, fit: str = "cover", focus: float = 0.5):
    """사진을 둥근 박스에 채운다(cover) 또는 흰 카드 안에 넣는다(contain).

    focus는 cover 로 잘라낼 때 어느 쪽을 보여 줄지 정한다(0=왼쪽, 0.5=가운데, 1=오른쪽).
    """
    soft_shadow(img, box, radius)
    if photo.mode not in ("RGB", "RGBA"):
        # 팔레트(P) + transparency 등은 RGBA로 정규화해야 알파가 살아난다.
        photo = photo.convert("RGBA")
    x1, y1, x2, y2 = [int(v) for v in box]
    bw, bh = x2 - x1, y2 - y1
    if fit == "contain":
        layer = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        ph = photo.copy().convert("RGBA") if photo.mode != "RGBA" else photo.copy()
        ratio = min(bw / ph.width, bh / ph.height)
        ph = ph.resize((max(1, int(ph.width * ratio)), max(1, int(ph.height * ratio))), Image.LANCZOS)
        layer.alpha_composite(ph.convert("RGBA"), ((bw - ph.width) // 2, (bh - ph.height) // 2))
        base = img.crop((x1, y1, x2, y2)).convert("RGBA")
        merged = Image.alpha_composite(base, layer)
        mask = Image.new("L", (bw, bh), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, bw - 1, bh - 1], radius=radius, fill=255)
        img.paste(merged.convert("RGB"), (x1, y1), mask)
        ImageDraw.Draw(img, "RGBA").rounded_rectangle([x1, y1, x2, y2], radius=radius,
                                                     outline=rgba(accent, 0.22), width=2)
        return
    ph = photo.copy()
    ratio = max(bw / ph.width, bh / ph.height)
    ph = ph.resize((max(1, int(ph.width * ratio)), max(1, int(ph.height * ratio))), Image.LANCZOS)
    left = int((ph.width - bw) * max(0.0, min(1.0, focus)))
    top = int((ph.height - bh) * 0.5)
    ph = ph.crop((left, top, left + bw, top + bh))
    mask = Image.new("L", (bw, bh), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, bw - 1, bh - 1], radius=radius, fill=255)
    if ph.mode == "RGBA":
        # 투명 상품 컷: 박스 뒤 배경에 그대로 합성해야 흰 사각형이 남지 않는다.
        base = img.crop((x1, y1, x2, y2)).convert("RGBA")
        merged = Image.alpha_composite(base, ph)
        img.paste(merged.convert("RGB"), (x1, y1), mask)
    else:
        img.paste(ph.convert("RGB"), (x1, y1), mask)
    ImageDraw.Draw(img, "RGBA").rounded_rectangle([x1, y1, x2, y2], radius=radius,
                                                 outline=rgba(accent, 0.28), width=2)


def emoji_font(size: int):
    """컬러 이모지 폰트는 비트맵 크기가 고정(136px)이라 요청 크기와 무관하게 로드한다."""
    try:
        return ImageFont.truetype(EMOJI_FONT, 109)
    except Exception:  # noqa: BLE001
        return get_fonts().get(max(24, size // 2), 900)


def load_photo(state, path):
    """아이템 이미지를 캐시해 불러온다(경로는 저장소 기준 상대 경로)."""
    if not path:
        return None
    cache = state.setdefault("images", {})
    if path in cache:
        return cache[path]
    target = pathlib.Path(path)
    if not target.is_absolute():
        target = HERE / path
    photo = None
    if target.exists():
        try:
            raw = Image.open(target)
            # 투명 PNG(상품 컷)는 알파를 살려 둔다 — 흰 배경에 합성해 쓴다.
            photo = raw.convert("RGBA") if (raw.mode in ("RGBA", "LA") or "transparency" in raw.info) else raw.convert("RGB")
        except Exception:  # noqa: BLE001 - 깨진 파일은 사진 없는 항목으로 처리
            photo = None
    cache[path] = photo
    return photo


def collage_boxes(n: int, top: int, bottom: int, gap: int = 16):
    """표지 밸들 그리드(2x2 등) 칸 위치를 개수에 맞춰 돌려준다."""
    full_w = W - PAD * 2
    height = bottom - top
    if n <= 1:
        return [(PAD, top, W - PAD, bottom)]
    if n == 2:
        col_w = (full_w - gap) // 2
        return [(PAD, top, PAD + col_w, bottom), (PAD + col_w + gap, top, W - PAD, bottom)]
    if n == 3:
        col_w = (full_w - gap) // 2
        row_h = (height - gap) // 2
        return [(PAD, top, PAD + col_w, top + row_h),
                (PAD + col_w + gap, top, W - PAD, top + row_h),
                (PAD, top + row_h + gap, W - PAD, bottom)]
    if n == 4:
        col_w = (full_w - gap) // 2
        row_h = (height - gap) // 2
        return [(PAD, top, PAD + col_w, top + row_h),
                (PAD + col_w + gap, top, W - PAD, top + row_h),
                (PAD, top + row_h + gap, PAD + col_w, bottom),
                (PAD + col_w + gap, top + row_h + gap, W - PAD, bottom)]
    if n == 5:
        col_w = (full_w - gap * 2) // 3
        row_h = (height - gap) // 2
        half_w = (full_w - gap) // 2
        return [(PAD, top, PAD + col_w, top + row_h),
                (PAD + col_w + gap, top, PAD + (col_w + gap) * 2, top + row_h),
                (PAD + (col_w + gap) * 2, top, W - PAD, top + row_h),
                (PAD, top + row_h + gap, PAD + half_w, bottom),
                (PAD + half_w + gap, top + row_h + gap, W - PAD, bottom)]
    cols = 3
    col_w = (full_w - gap * (cols - 1)) // cols
    row_h = (height - gap) // 2
    boxes = []
    for i in range(n):
        row, col = divmod(i, cols)
        if row > 1:
            break
        x1 = PAD + col * (col_w + gap)
        y1 = top + row * (row_h + gap)
        boxes.append((x1, y1, x1 + col_w, y1 + row_h))
    return boxes


def tile_chip(draw, img, box, label: str, index: int, p, accent, top=None):
    """사진 위에 상품 이름 칩을 깐다(번호는 포인트 컬러). top 을 주면 그 높이에 둔다."""
    if not label:
        return
    x1, _, x2, y2 = box
    size = 20
    weight = 800
    num = str(index)
    num_face = get_fonts().get(19, 900)
    name_face = get_fonts().get(size, weight)
    num_w = draw.textlength(num, font=num_face)
    max_name = (x2 - x1) - 96 - num_w
    txt = ellipsize(draw, label, max_name, size, weight)
    name_w = draw.textlength(txt, font=name_face)
    chip_h = 42
    left = x1 + 14
    if top is None:
        top = y2 - 14 - chip_h
    draw.rounded_rectangle([left, top, left + num_w + name_w + 46, top + chip_h], radius=chip_h / 2,
                           fill=(255, 255, 255, 240))
    draw.text((left + 18, top + chip_h / 2 + 1), num, font=num_face, fill=accent, anchor="lm",
              stroke_width=Fonts.stroke_for(19, 900), stroke_fill=accent)
    draw.text((left + 18 + num_w + 12, top + chip_h / 2 + 1), txt, font=name_face, fill=p["ink"], anchor="lm",
              stroke_width=Fonts.stroke_for(size, weight), stroke_fill=p["ink"])


def draw_slide_bundle(img, draw, item, slide, p, accent, state):
    """1장: 이번 편에 소개할 상품 원본 사진을 묶은 표지(전체 번들링)."""
    prods = slide.get("items") or []
    n = len(prods)
    tag = slide.get("tag") or item.get("category") or "정리"
    pill(draw, tag, PAD, 150, size=24, weight=800, fill=rgba(accent, 0.07),
         stroke=rgba(accent, 0.40), color=accent)
    pill_label = slide.get("pill") or item.get("bundle_pill") or ""
    if pill_label:
        pill(draw, pill_label, W - PAD, 150, size=24, weight=900, fill=accent,
             color=(255, 255, 255), align="right")

    title = slide.get("title") or item.get("cover_title") or item.get("title") or ""
    inner = W - PAD * 2
    lines, size = fit_multiline(draw, title, inner, 2, 84, 48, 900)
    after = draw_lines(draw, lines, PAD, 214, size * 1.14, p["ink"], size, 900, "left")

    sub = slide.get("subtitle") or item.get("subtitle") or ""
    if sub:
        s_lines, s_size = fit_text(draw, sub, inner, 2, 30, 22, 500)
        after = draw_lines(draw, s_lines, PAD, after + 14, s_size * 1.36, p["sub"], s_size, 500, "left")

    top = int(max(after + 36, 496))
    bottom = 1148
    for i, (prod, box) in enumerate(zip(prods, collage_boxes(n, top, bottom))):
        photo = load_photo(state, prod.get("image"))
        radius = 22
        chip_top = None
        if photo is None:
            draw.rounded_rectangle(box, radius=radius, fill=(255, 255, 255, 246),
                                   outline=p["line"], width=2)
            bullets = [b for b in (prod.get("bullets") or []) if b]
            if bullets:
                # 체크리스트 항목은 빈 카드 대신 체크 목록 미리보기를 그린다(세로 가운데).
                bx1, by1, bx2, by2 = box
                shown = bullets[:3]
                block = len(shown) * 40 + 22 + 42
                ly = by1 + int(max(24, (by2 - by1 - block) / 2))
                for j, b in enumerate(shown):
                    label = ellipsize(draw, b, (bx2 - bx1) - 92, 21, 600)
                    draw.rounded_rectangle([bx1 + 26, ly, bx1 + 40, ly + 14], radius=4,
                                           outline=rgba(accent, 0.55), width=2)
                    draw.text((bx1 + 52, ly + 7), label, font=get_fonts().get(21, 600),
                              fill=p["sub"], anchor="lm")
                    ly += 40
                chip_top = ly + 22
                if len(bullets) > 3:
                    draw.text((bx1 + 26 + 96, ly + 6), "+ %d" % (len(bullets) - 3),
                              font=get_fonts().get(19, 700), fill=p["muted"], anchor="lm")
            else:
                preview = ellipsize(draw, prod.get("chip") or prod.get("name") or "",
                                    (box[2] - box[0]) - 60, 28, 800)
                draw.text(((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), preview,
                          font=get_fonts().get(28, 800), fill=p["sub"], anchor="mm")
        else:
            draw_photo(img, photo, box, radius=radius, accent=accent, fit=prod.get("cover_fit") or "cover",
                       focus=prod.get("cover_focus", 0.5))
            draw = ImageDraw.Draw(img, "RGBA")
        if n > 1:
            tile_chip(draw, img, box, prod.get("chip") or prod.get("name") or "", i + 1, p, accent,
                      top=chip_top)

    summary = slide.get("summary") or item.get("summary") or ""
    if summary:
        draw.text((PAD, 1176), summary, font=get_fonts().get(23, 600), fill=p["muted"], anchor="lm")
        date_label = item.get("date_label") or ""
        # 요약과 날짜가 겹치면 날짜는 생략한다(좌상단 요약 우선).
        room = (W - PAD * 2) - text_width(draw, summary, 23, 600) - 28
        same = date_label and (date_label in summary or summary in date_label)
        if date_label and not same and text_width(draw, date_label, 21, 500) <= room:
            draw.text((W - PAD, 1176), date_label, font=get_fonts().get(21, 500),
                      fill=p["muted"], anchor="rm")


def contain_box(photo, stage):
    """사진 비율을 지키며 stage 안에 꽉 차게 들어가는 사각형을 돌려준다(빈 테두리 방지)."""
    x1, y1, x2, y2 = stage
    bw, bh = x2 - x1, y2 - y1
    ratio = min(bw / photo.width, bh / photo.height, 1.25)
    w, h = int(photo.width * ratio), int(photo.height * ratio)
    left = x1 + (bw - w) // 2
    top = y1 + (bh - h) // 2
    return (left, top, left + w, top + h)


def draw_slide_product(img, draw, item, slide, p, accent, state):
    """중간 장: 상품 딱 하나 — 원본 사진 크게 + 짧은 소개."""
    prod = slide.get("item") or {}
    store = prod.get("store") or ""
    if store:
        pill(draw, ellipsize(draw, store, 420, 21, 700), W - PAD, 146, size=21, weight=700,
             fill=(255, 255, 255, 236), stroke=p["line"], color=p["muted"], align="right", pad_y=10)

    photo = load_photo(state, prod.get("image"))
    fit = prod.get("fit") or "cover"
    stage_top, stage_h = 212, 608
    box = (PAD, stage_top, W - PAD, stage_top + stage_h)
    if photo is not None and fit == "contain":
        box = contain_box(photo, box)
        fit = "cover"
    if photo is None:
        draw.rounded_rectangle(box, radius=26, fill=(255, 255, 255, 246), outline=p["line"], width=2)
        preview = ellipsize(draw, prod.get("name") or "", 760, 30, 800)
        draw.text((W / 2, (box[1] + box[3]) / 2), preview, font=get_fonts().get(30, 800),
                  fill=p["sub"], anchor="mm")
    else:
        draw_photo(img, photo, box, radius=26, accent=accent, fit=fit, focus=prod.get("focus", 0.5))
        draw = ImageDraw.Draw(img, "RGBA")

    y = 864
    name = prod.get("name") or item.get("title") or ""
    lines, size = fit_multiline(draw, name, 936, 2, 56, 34, 900)
    y = draw_lines(draw, lines, PAD, y, size * 1.18, p["ink"], size, 900, "left")

    price = prod.get("price") or ""
    if price:
        p_size = 46 if len(price) <= 14 else 38
        draw.text((PAD, y + 8), price, font=get_fonts().get(p_size, 900), fill=accent, anchor="la",
                  stroke_width=Fonts.stroke_for(p_size, 900), stroke_fill=accent)
        y += 8 + p_size * 1.2

    meta = prod.get("meta") or ""
    if meta:
        draw.text((PAD, y + 8), ellipsize(draw, meta, 936, 24, 500), font=get_fonts().get(24, 500),
                  fill=p["muted"], anchor="la")
        y += 8 + 32

    descs = [d for d in (prod.get("desc") or []) if d][:2]
    if descs:
        draw.line([(PAD, y + 18), (PAD + 56, y + 18)], fill=rgba(accent, 0.55), width=3)
        dy = y + 38
        for desc in descs:
            d_lines, d_size = fit_text(draw, desc, 936, 1, 27, 20, 500)
            draw.text((PAD, dy), d_lines[0], font=get_fonts().get(d_size, 500), fill=p["sub"], anchor="la")
            dy += 40


def draw_slide_teaser(img, draw, item, slide, p, accent, state):
    """중간 장(티저): 사진 + 상품명 + 핵심 훅 한 줄만.

    상세 스펙·전 품목 가격표는 인스타 카드에 넣지 않고 todaykitty.kr 로 넘긴다(티저 퍼널).
    가격은 호기심을 당기는 한 줄이라 함께 둔다.
    """
    prod = slide.get("item") or {}
    store = prod.get("store") or ""
    if store:
        pill(draw, ellipsize(draw, store, 430, 21, 700), W - PAD, 146, size=21, weight=700,
             fill=(255, 255, 255, 236), stroke=p["line"], color=p["muted"], align="right", pad_y=10)

    photo = load_photo(state, prod.get("image"))
    fit = prod.get("fit") or "cover"

    # 사진 높이를 먼저 정한 뒤, 사진+텍스트 묶음을 세로 가운데로 놓는다(가로로 긴 상품컷 대응).
    max_w, max_h = W - PAD * 2, 664
    if photo is not None and fit == "contain":
        ratio = min(max_w / photo.width, max_h / photo.height)
        photo_w, photo_h = int(photo.width * ratio), int(photo.height * ratio)
    else:
        photo_w, photo_h = max_w, max_h

    name = prod.get("name") or item.get("title") or ""
    lines, size = fit_multiline(draw, name, 936, 2, 52, 34, 900)
    price = prod.get("price") or ""
    p_size = 42 if len(price) <= 14 else 34
    descs = prod.get("desc") or []
    if isinstance(descs, str):
        descs = [descs]
    hook = prod.get("hook") or next((d for d in descs if d), "")
    h_lines, h_size = fit_text(draw, hook, 936, 1, 30, 21, 500) if hook else ([], 0)
    meta = ellipsize(draw, prod.get("meta") or "", 936, 23, 500)

    text_h = len(lines) * size * 1.16
    if price:
        text_h += 12 + p_size * 1.05
    if hook:
        text_h += 22 + h_size * 1.2
    if meta:
        text_h += 34
    block_h = photo_h + 44 + text_h
    photo_top = 200 + max(0, (1120 - 200 - block_h) / 2)
    box = ((W - photo_w) / 2, photo_top, (W + photo_w) / 2, photo_top + photo_h)

    if photo is None:
        draw.rounded_rectangle(box, radius=28, fill=(255, 255, 255, 240), outline=p["line"], width=2)
        preview = ellipsize(draw, name, 760, 30, 800)
        draw.text((W / 2, (box[1] + box[3]) / 2), preview, font=get_fonts().get(30, 800),
                  fill=p["sub"], anchor="mm")
    elif fit == "contain":
        draw_photo(img, photo, box, radius=22, accent=accent, fit="contain")
        draw = ImageDraw.Draw(img, "RGBA")
    else:
        draw_photo(img, photo, box, radius=28, accent=accent, fit=fit, focus=prod.get("focus", 0.5))
        draw = ImageDraw.Draw(img, "RGBA")

    y = box[3] + 44
    y = draw_lines(draw, lines, PAD, y, size * 1.16, p["ink"], size, 900, "left")

    if price:
        draw.text((PAD, y + 12), price, font=get_fonts().get(p_size, 900), fill=accent, anchor="la",
                  stroke_width=Fonts.stroke_for(p_size, 900), stroke_fill=accent)
        y += 12 + p_size * 1.05

    if hook:
        draw.text((PAD, y + 22), h_lines[0], font=get_fonts().get(h_size, 500), fill=p["sub"], anchor="la")
        y += 22 + h_size * 1.2

    if meta:
        draw.text((PAD, y + 14), meta, font=get_fonts().get(23, 500), fill=p["muted"], anchor="la")


def draw_slide_checklist(img, draw, item, slide, p, accent, state):
    """중간 장: 사진 대신 체크리스트 — 방문 전에 확인할 것들을 번호 목록으로.

    팩 항목에 `bullets` 배열이 있으면 이 레이아웃으로 그린다(사진 없이 글자만).
    """
    prod = slide.get("item") or {}
    store = prod.get("store") or ""
    if store:
        pill(draw, ellipsize(draw, store, 460, 21, 700), W - PAD, 146, size=21, weight=700,
             fill=(255, 255, 255, 236), stroke=p["line"], color=p["muted"], align="right", pad_y=10)

    name = prod.get("name") or item.get("title") or ""
    lines, size = fit_multiline(draw, name, 936, 2, 64, 40, 900)
    y = draw_lines(draw, lines, PAD, 214, size * 1.16, p["ink"], size, 900, "left")

    meta = prod.get("meta") or ""
    if meta:
        m_lines, m_size = fit_text(draw, meta, 936, 1, 26, 19, 500)
        draw.text((PAD, y + 10), m_lines[0], font=get_fonts().get(m_size, 500), fill=p["muted"], anchor="la")
        y += 10 + 32

    bullets = [b for b in (prod.get("bullets") or []) if b][:5]
    top = int(max(y + 34, 430))
    avail = 1130 - top
    row_h = int(min(avail / max(1, len(bullets)), 190))
    for i, text in enumerate(bullets):
        ry = top + i * row_h
        badge = 44
        draw.rounded_rectangle([PAD, ry + 2, PAD + badge, ry + 2 + badge], radius=14,
                               fill=rgba(accent, 0.09), outline=rgba(accent, 0.42), width=2)
        draw.text((PAD + badge / 2, ry + 2 + badge / 2 + 1), str(i + 1), font=get_fonts().get(21, 900),
                  fill=accent, anchor="mm", stroke_width=Fonts.stroke_for(21, 900), stroke_fill=accent)
        b_lines, b_size = fit_multiline(draw, text, 830, 2, 29, 22, 600)
        draw_lines(draw, b_lines, PAD + 66, ry + 6, b_size * 1.34, p["ink"], b_size, 600, "left")
        if i < len(bullets) - 1:
            draw.line([(PAD + 66, ry + row_h - 14), (W - PAD, ry + row_h - 14)], fill=p["line"], width=1)

    note = prod.get("note") or ""
    if note:
        draw.text((PAD, 1150), ellipsize(draw, note, 936, 21, 500), font=get_fonts().get(21, 500),
                  fill=p["muted"], anchor="lm")


def draw_slide_closing(img, draw, item, slide, p, accent, state):
    """마지막 장: 오늘 소개한 것 랩업 + todaykitty.kr 소개 + 댓글/DM CTA."""
    closing = item.get("closing") or {}
    prods = slide.get("items") or []
    n = len(prods)
    title = closing.get("title") or "전 품목은\ntodaykitty.kr에"
    lines, size = fit_multiline(draw, title, 936, 2, 66, 42, 900)
    y = draw_lines(draw, lines, PAD, 166, size * 1.16, p["ink"], size, 900, "left")

    rows = [(prod.get("name") or "", prod.get("price") or "") for prod in prods][:6]
    row_h = 64
    card_h = 236
    rows_h = len(rows) * row_h
    block_h = rows_h + 26 + card_h + 40 + 74 + 36 + 34
    spare = 1170 - y - block_h
    row_top = int(y + max(26, spare / 2)) if spare > 0 else int(y + 26)

    for i, (name, price) in enumerate(rows):
        ry = row_top + i * row_h
        draw.text((PAD, ry + row_h / 2 - 1), "%02d" % (i + 1), font=get_fonts().get(20, 900),
                  fill=accent, anchor="lm", stroke_width=Fonts.stroke_for(20, 900), stroke_fill=accent)
        name_w = 600 if price else 820
        draw.text((PAD + 44, ry + row_h / 2 - 1), ellipsize(draw, name, name_w, 27, 700),
                  font=get_fonts().get(27, 700), fill=p["ink"], anchor="lm",
                  stroke_width=Fonts.stroke_for(27, 700), stroke_fill=p["ink"])
        if price:
            p_size = 25 if len(price) <= 14 else 21
            draw.text((W - PAD, ry + row_h / 2 - 1), price, font=get_fonts().get(p_size, 900),
                      fill=accent, anchor="rm", stroke_width=Fonts.stroke_for(p_size, 900), stroke_fill=accent)
        draw.line([(PAD, ry + row_h - 1), (W - PAD, ry + row_h - 1)], fill=p["line"], width=1)

    card_top = row_top + rows_h + 26
    draw.rounded_rectangle([PAD, card_top, W - PAD, card_top + card_h], radius=24,
                           fill=(255, 255, 255, 248), outline=p["line"], width=2)
    draw.text((PAD + 32, card_top + 30), "프로필 링크", font=get_fonts().get(20, 800), fill=accent,
              stroke_width=Fonts.stroke_for(20, 800), stroke_fill=accent)
    draw.text((PAD + 32, card_top + 62), "todaykitty.kr", font=get_fonts().get(40, 900),
              fill=p["ink"], stroke_width=Fonts.stroke_for(40, 900), stroke_fill=p["ink"])
    page_lines = closing.get("page_lines") or ["전 판매처 가격 비교", "상시 베스트 · 신상·팝업 모아보기"]
    ly = card_top + 126
    for line in page_lines[:3]:
        draw.ellipse([PAD + 36, ly + 12 - 3, PAD + 36 + 6, ly + 12 + 3], fill=rgba(accent, 0.65))
        draw.text((PAD + 52, ly), line, font=get_fonts().get(24, 500), fill=p["sub"], anchor="la")
        ly += 34

    cta = closing.get("cta") or "댓글에 [키티] 남기면 링크 DM"
    tw = draw.textlength(cta, font=get_fonts().get(30, 900))
    cta_h = 74
    cta_y = card_top + card_h + 40
    left = (W - (tw + 76)) / 2
    draw.rounded_rectangle([left, cta_y, left + tw + 76, cta_y + cta_h], radius=cta_h / 2,
                           fill=rgba(accent, 0.09), outline=rgba(accent, 0.55), width=2)
    draw.text((W / 2, cta_y + cta_h / 2 + 1), cta, font=get_fonts().get(30, 900), fill=accent, anchor="mm",
              stroke_width=Fonts.stroke_for(30, 900), stroke_fill=accent)
    draw.text((W / 2, cta_y + cta_h + 36), state["handle"] + " · todaykitty.kr",
              font=get_fonts().get(25, 600), fill=p["muted"], anchor="mm")


LAYOUTS = {
    "bundle": draw_slide_bundle,
    "product": draw_slide_product,
    "teaser": draw_slide_teaser,
    "checklist": draw_slide_checklist,
    "closing": draw_slide_closing,
    "cover": draw_slide_cover,
    "table": draw_slide_table,
    "detail": draw_slide_detail,
    "guide": draw_slide_guide,
    "cta": draw_slide_cta,
}


# ---------------------------------------------------------------------------
# 캡션
# ---------------------------------------------------------------------------
DISCLOSURE = ("본 게시물은 제휴(어필리에이트) 링크를 포함할 수 있으며, "
              "이를 통한 구매 시 일정 수수료를 받을 수 있습니다.")


def build_caption(item, hub: str = ""):
    if item.get("caption"):
        # 팩(insta-pack)처럼 캡션을 직접 쓴 항목은 그 문구를 그대로 쓴다.
        return item["caption"][:2200]
    lines = []
    title = item.get("title") or ""
    price = item.get("price") or ""
    lines.append(("%s %s" % (title, price)).strip())
    if item.get("subtitle"):
        lines.append(item["subtitle"])
    lines.append("")

    table = (item.get("price_table") or [])[:4]
    if table:
        lines.append("[가격/구성]")
        for row in table:
            parts = [row.get("name", "")]
            if row.get("price"):
                parts.append(row["price"])
            if row.get("released"):
                parts.append(row["released"])
            lines.append("· " + " / ".join(p for p in parts if p))
        lines.append("")

    guide = (item.get("stock_guide") or {})
    if guide.get("steps"):
        lines.append("[재고 확인]")
        for i, step in enumerate(guide["steps"][:3], 1):
            lines.append("%d. %s" % (i, step))
        lines.append("")

    if item.get("sale_note"):
        lines.append("· " + item["sale_note"])
    if hub:
        lines.append("자세한 정보와 판매처 링크: " + hub)
    lines.append("")
    lines.append("댓글에 [키티] 남겨주시면 재고 조회 링크를 DM으로 보내드려요.")
    lines.append("프로필 링크: %s (판매처 링크 모음)" % PROFILE_LINK_LABEL)
    lines.append("제휴·문의: %s" % CONTACT_EMAIL)
    lines.append("")
    lines.append("#헬로키티 #산리오 #신상 #굿즈 #콜라보")
    lines.append(DISCLOSURE)
    return "\n".join(lines)[:2200]


# ---------------------------------------------------------------------------
# 렌더 / 검증
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def safe_margin(on: bool = True):
    """표지를 그리는 동안 좌우 여백을 안전 여백(SAFE_X)으로 넓힌다."""
    global PAD
    old = PAD
    if on:
        PAD = SAFE_X
    try:
        yield
    finally:
        PAD = old


def render(item, out_dir: pathlib.Path, opts):
    fonts = get_fonts()
    theme = opts.theme
    accent = hex_rgb(opts.accent)
    p = PAL[theme]
    state = {
        "theme": theme, "handle": opts.handle, "hub": opts.hub or "",
        "photo": None,
    }
    if opts.image:
        path = pathlib.Path(opts.image)
        if not path.exists():
            raise SystemExit("[x] 이미지 없음: %s" % path)
        state["photo"] = Image.open(path).convert("RGB")

    out_dir.mkdir(parents=True, exist_ok=True)
    slides = build_slides(item)
    total = len(slides)
    written = []
    for index, slide in enumerate(slides):
        layout = slide.get("layout") or slide.get("type") or "detail"
        painter = LAYOUTS.get(layout, draw_slide_detail)

        is_cover = layout in ("cover", "bundle")
        with safe_margin(is_cover):
            img = paint_base(theme, accent)
            draw = ImageDraw.Draw(img, "RGBA")
            draw = draw_brand(img, draw, p, accent, opts.brand, opts.handle,
                              handle_left=getattr(opts, "handle_left", False))
            painter(img, draw, item, slide, p, accent, state)
            draw = ImageDraw.Draw(img, "RGBA")
            source = None
            prod = slide.get("item")
            if isinstance(prod, dict) and prod.get("store"):
                source = "출처 · " + prod["store"]
                if item.get("date_label"):
                    source += " / " + item["date_label"]
            draw_footer(draw, p, item, index + 1, total, source=source)

        path = out_dir / ("%d.jpg" % (index + 1))
        img.convert("RGB").save(path, "JPEG", quality=opts.quality, optimize=True,
                                subsampling=1, dpi=(72, 72))
        written.append(path)

    meta = {
        "item_id": item.get("id"),
        "title": item.get("title"),
        "date": opts.date,
        "generated_at": datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S"),
        "size": [W, H],
        "format": "JPEG",
        "slides": total,
        "handle": opts.handle,
        "theme": theme,
        "accent": opts.accent,
        "hub": opts.hub or "",
        "files": [rel_path(pth) for pth in written],
        "caption": build_caption(item, opts.hub or ""),
        "disclosure": DISCLOSURE,
    }
    (out_dir / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    (out_dir / "caption.txt").write_text(meta["caption"], encoding="utf-8")
    return written, meta


def rel_path(path: pathlib.Path) -> str:
    """허브 폴더 기준 상대 경로(배포 후 URL 경로와 같게)."""
    try:
        return str(path.resolve().relative_to(HERE))
    except ValueError:
        return str(path)


def verify_dir(target: pathlib.Path, count: int | None = None):
    report = []
    ok = True
    if count is None:
        present = []
        for path in target.glob("*.jpg"):
            try:
                present.append(int(path.stem))
            except ValueError:
                continue
        count = max(present) if present else 5
    for i in range(1, count + 1):
        path = target / ("%d.jpg" % i)
        if not path.exists():
            report.append({"file": str(path), "ok": False, "error": "파일 없음"})
            ok = False
            continue
        with Image.open(path) as img:
            entry = {
                "file": str(path), "ok": img.size == (W, H) and img.format == "JPEG",
                "size": list(img.size), "format": img.format,
                "mode": img.mode, "bytes": path.stat().st_size,
            }
            if not entry["ok"]:
                ok = False
            report.append(entry)
    return ok, report


def main(argv=None):
    parser = argparse.ArgumentParser(description="헬로키티 카드뉴스 5장 JPEG 렌더러")
    parser.add_argument("--id", help="data.json 아이템 id")
    parser.add_argument("--latest", action="store_true", help="가장 최근 date 아이템 사용")
    parser.add_argument("--item-json", help="data.json 대신 읽을 JSON 파일(items/pieces 배열 또는 단일 아이템)")
    parser.add_argument("--item-id", help="--item-json 안에서 고를 아이템 id")
    parser.add_argument("--date", help="출력 폴더 날짜 (기본: 오늘)")
    parser.add_argument("--out", default=str(HERE / "assets" / "cards"), help="기준 폴더")
    parser.add_argument("--handle", default=DEFAULT_HANDLE)
    parser.add_argument("--brand", default=DEFAULT_BRAND)
    parser.add_argument("--accent", default=DEFAULT_ACCENT)
    parser.add_argument("--theme", default=DEFAULT_THEME, choices=["milk", "light", "dark"])
    parser.add_argument("--hub", default=DEFAULT_HUB)
    parser.add_argument("--image", help="실물 컷 이미지 경로(선택)")
    parser.add_argument("--quality", type=int, default=92)
    parser.add_argument("--handle-left", action="store_true",
                        help="핸들을 좌상단 브랜드 옆에 붙인다(인스타 우상단 캐러셀 아이콘 회피)")
    parser.add_argument("--verify", help="렌더 없이 해당 폴더 규격 검사")
    parser.add_argument("--json", action="store_true", help="결과 JSON 출력")
    opts = parser.parse_args(argv)

    if opts.verify:
        target = pathlib.Path(opts.verify)
        ok, report = verify_dir(target)
        if opts.json:
            print(json.dumps({"ok": ok, "files": report}, ensure_ascii=False))
        else:
            for entry in report:
                print("%-40s %s %s %s" % (pathlib.Path(entry["file"]).name,
                                          "OK" if entry["ok"] else "FAIL",
                                          entry.get("size"), entry.get("format")))
            print("검증:", "통과" if ok else "실패")
        return 0 if ok else 1

    opts.date = opts.date or datetime.now(TZ).date().isoformat()
    if not opts.hub:
        opts.hub = os.environ.get("GITHUB_PAGES_BASE_URL", DEFAULT_HUB)
    item = load_item(opts.id or opts.item_id, opts.latest, opts.item_json)
    out_base = pathlib.Path(opts.out)
    if out_base.name == opts.date:
        out_dir = out_base
    elif item.get("items"):
        # 팩(1편에 여러 상품)은 날짜 폴더 안에 편 id 폴더로 나눠 저장한다(대기실·발행 경로와 동일).
        out_dir = out_base / opts.date / str(item.get("id") or "pack")
    else:
        out_dir = out_base / opts.date
    written, meta = render(item, out_dir, opts)
    ok, report = verify_dir(out_dir, len(written))

    if opts.json:
        print(json.dumps({"ok": ok, "item": item.get("id"), "dir": str(out_dir),
                          "files": [str(p) for p in written], "caption_chars": len(meta["caption"]),
                          "verify": report}, ensure_ascii=False))
    else:
        print("=" * 74)
        print("카드 렌더 · %s · %s" % (item.get("id"), item.get("title")))
        print("=" * 74)
        for entry in report:
            print("%-8s %s  %s  %6.1f KB  %s" % (
                pathlib.Path(entry["file"]).name,
                "OK  " if entry["ok"] else "FAIL",
                "%dx%d" % tuple(entry["size"]) if entry.get("size") else "-",
                entry.get("bytes", 0) / 1024,
                pathlib.Path(entry["file"]).parent.name))
        print("-" * 74)
        print("출력: %s" % out_dir)
        print("메타: %s · 캡션 %d자" % (out_dir / "meta.json", len(meta["caption"])))
        print("검증:", "통과 (1080x1350 JPEG × %d)" % len(written) if ok else "실패")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
