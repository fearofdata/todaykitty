#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
헬로키티 릴스(1080×1920 · 9:16) 렌더러
======================================
`render_cards.py`(1080×1350 카드)와 **같은 팔레트·폰트·문구 규칙**을 쓰면서, 인스타 릴스용
세로 영상 MP4를 서버에서 바로 만든다. 카드뉴스가 '저장·아카이브용'이라면 이쪽은
'비팔로워 유입용'이다 — 탐색 탭·릴스 탭 추천을 타기 위한 주력 포맷(주 4~5회).

2026-12-12 확정 구성
- 1080×1920 · 30fps · H.264(yuv420p) · **11~13.5초 짧은 루프형**(정지 화면 1장 금지)
- 컷은 **한 화면 2.2초 이상** 하드컷: 후킹(2.2s) + 대표 상품 3~4컷(각 2.5s) + CTA(2.5s)
  (12/12 사용자 피드백 "릴스 화면 전환 너무 빨라 2초" → 1.5초 편성 폐지, 컷당 최소 2.2초 고정)
- 컷마다 캔 번스(느린 줌·팬) + 자막 페이드/라이즈 + 상단 진행 바 → 매 프레임이 실제로 움직인다
- 좌측 상단 `@todaykitty.kr` 로고 고정 · **우측 상단은 비움**(외부 워터마크 절대 금지)
- **0.0초 프레임이 곧 인스타 프로필 3열 그리드 썸네일** — 첫 컷(훅)은 페이드인 없이 100% 불투명으로 시작
  (페이드인을 넣으면 그리드에 백지로 보인다 · 2026-12-12 확정)
- 밀크 화이트(#FFFFFF/#FFF7FA) + 로즈(#E6004C) 브랜드 톤
- 첫 2.2초 후킹 자막은 아이템 데이터(제목·개수·가격대·판매처·완판/2차 사실)에서만 만든다
- 마지막 2.5초 CTA: `팔로우 + 댓글 [{키워드}] → 구매처 링크 DM` (기본 `키티`, `dm_keyword` 반영)
- 오디오: `--bgm` 있으면 BGM 믹싱, 없으면 **무음 방지용 초저볼륨 앰비언트(AAC)** 트랙을 깐다.
  (오디오 스트림이 없으면 인스타 업로드에서 음소거 영상으로 취급될 수 있다)

사용법
------
    python3 render_reels.py --item-json insta-pack-2026-12-12.json --item-id pack-1212-weekend-new
    python3 render_reels.py --id seven-wreath-set --date 2026-12-12
    python3 render_reels.py --item-json insta-pack-2026-12-12.json --item-id pack-1212-weekend-new \
        --bgm assets/bgm/soft-loop.mp3 --cuts 4
    python3 render_reels.py --verify assets/reels/2026-12-12/pack-1212-weekend-new.mp4
    python3 render_reels.py --item-json insta-pack-2026-12-12.json --item-id pack-1212-weekend-new --json

옵션
----
    --item-json FILE   data.json 대신 읽을 JSON(insta-pack 등). items/pieces 배열 또는 단일 아이템
    --item-id ID       --item-json 안에서 고를 편 id
    --id ID            data.json 아이템 id
    --latest           data.json 에서 date 가 가장 최근인 아이템
    --date YYYY-MM-DD  출력 폴더 날짜 (기본: 오늘, Asia/Seoul)
    --out DIR          기준 폴더 (기본: 이 폴더의 assets/reels)
    --handle TEXT      좌상단 로고 핸들 (기본 @todaykitty.kr)
    --brand TEXT       로고 아래 작은 브랜드 줄 (기본 HELLO KITTY 신상)
    --hub URL          CTA 에 넣을 허브 주소 (기본 https://todaykitty.kr)
    --keyword TEXT     CTA 댓글 키워드 강제 지정(기본: dm_keyword → manychat_keyword → 키티)
    --accent HEX       강조색 (기본 #E6004C)
    --cuts N           대표 상품 컷 수 3~4 (기본 4, 티저 원칙)
    --per-cut SEC      컷 길이를 모든 컷에 똑같이 강제(기본: 표지 2.2 · 본문 2.5 · CTA 2.5초,
                       컷이 많으면 본문을 2.2초까지 줄여 총 13.5초 이하로 맞춘다). 2.2초 미만은 거부
    --bgm PATH         BGM 오디오 파일(루프·페이드 자동 처리)
    --bgm-volume F     BGM 볼륨 (기본 0.5)
    --ambient F        무음 방지 앰비언트 진폭 (기본 0.0040 ≈ -48dBFS)
    --crf N            x264 품질 (기본 20)
    --frames DIR       프레임 임시 폴더 (기본 임시 디렉터리)
    --keep-frames      렌더 프레임을 지우지 않고 남긴다
    --no-check         결과 검증(ffprobe·모션·스틸 추출) 생략
    --verify FILE      렌더 없이 완성된 MP4 규격만 검사
    --json             결과를 JSON 한 줄로 출력(자동화용)

폰트
----
    render_cards.py 와 동일: /usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf
    환경변수 HK_FONT_REGULAR / HK_FONT_BOLD 로 교체 가능. Bold 파일이 없으면 외곽선으로 굵기를 흉내 낸다.
"""

from __future__ import annotations

import argparse
import bisect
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

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageStat

HERE = pathlib.Path(__file__).resolve().parents[1]   # 저장소 루트
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import render_cards as rc  # noqa: E402  (같은 팔레트·폰트·텍스트 유틸을 그대로 쓴다)

TZ = ZoneInfo("Asia/Seoul")

W, H = 1080, 1920          # 9:16
FPS = 30
# 컷 길이(초) — 2026-12-12 사용자 피드백("전환 너무 빨라")으로 1.5초 편성을 폐지했다.
# 한 화면이 2.2초 미만이면 읽기 전에 넘어가므로 MIN_CUT_SEC 아래로는 내리지 않는다.
PER_CUT = 2.5              # 하위 호환용 기본값(본문 컷)
HOOK_SEC = 2.2             # 표지 컷(0초 썸네일)
BODY_SEC = 2.5             # 본문 상품 컷
CTA_SEC = 2.5              # 마무리 CTA 컷
MIN_CUT_SEC = 2.2          # 한 화면 최소 표시 시간
MAX_TARGET_SEC = 13.5      # 총 길이 목표 상한(넘으면 본문 컷을 MIN_CUT_SEC까지 줄인다)
PAD = 64
RADIUS = 28

DEFAULT_HANDLE = rc.DEFAULT_HANDLE            # @todaykitty.kr
DEFAULT_BRAND = "HELLO KITTY 신상"
DEFAULT_ACCENT = rc.DEFAULT_ACCENT            # #E6004C
DEFAULT_HUB = rc.DEFAULT_HUB                  # https://todaykitty.kr
DEFAULT_KEYWORD = "키티"

BG_TOP = (255, 255, 255)
BG_BOTTOM = (255, 247, 250)   # #FFF7FA
INK = (30, 27, 28)
SUB = (94, 88, 90)
MUTED = (152, 144, 147)
WHITE = (255, 255, 255)

MIN_DURATION, MAX_DURATION = 7.0, 15.0
# 후킹 칩으로 쓸 만한 '지금 봐야 하는 이유' — 우선순위 순서대로 본다
URGENT_STRONG = ("완판", "2차", "재입고", "재출시")
URGENT_WEAK = ("한정", "단독", "선착순")


# ---------------------------------------------------------------------------
# 작은 유틸
# ---------------------------------------------------------------------------
def clamp(v, lo=0.0, hi=1.0):
    return max(lo, min(hi, v))


def smooth(u: float) -> float:
    u = clamp(u)
    return u * u * (3 - 2 * u)


def rgba(color, alpha: float):
    return rc.rgba(color, alpha)


def paste_rgba(img: Image.Image, tile: Image.Image, xy):
    """RGBA 타일을 RGB 배경 위에 알파 합성(제자리)."""
    if tile is None:
        return img
    img.alpha_composite(tile, (int(xy[0]), int(xy[1]))) if img.mode == "RGBA" else None
    return img


def composite(img: Image.Image, layer: Image.Image) -> Image.Image:
    """RGB 이미지 위에 RGBA 레이어를 합성해 RGB로 돌려준다."""
    out = Image.alpha_composite(img.convert("RGBA"), layer)
    return out.convert("RGB")


# ---------------------------------------------------------------------------
# 아이템 / 상품 목록
# ---------------------------------------------------------------------------
def load_item(opts):
    return rc.load_item(opts.id or opts.item_id, opts.latest, opts.item_json)


def pack_products(item):
    prods = [p for p in (item.get("items") or []) if isinstance(p, dict)]
    if prods:
        return prods
    # 단일 아이템은 자기 자신을 1컷으로
    return [{
        "id": item.get("id"),
        "name": item.get("title") or "",
        "store": item.get("store") or "",
        "price": item.get("price") or "",
        "meta": item.get("subtitle") or "",
        "desc": [],
        "image": item.get("image") or "",
    }]


def product_stores(products):
    seen, out = set(), []
    for p in products:
        s = (p.get("store") or "").strip()
        if s and s not in seen:
            seen.add(s)
            out.append(s)
    return out


def urgency_fact(products):
    """상품 meta 에 적힌 '완판·2차·재입고' 같은 사실만 뽑아 후킹 칩으로 만든다(추측 금지)."""
    for terms in (URGENT_STRONG, URGENT_WEAK):
        for p in products:
            meta = p.get("meta") or ""
            if not any(t in meta for t in terms):
                continue
            sold = re.search(r"([\d][\d.,]*\s*(?:만|천)?\s*개)\s*(?:가\s*)?완판", meta)
            second = re.search(r"(\d{1,2}월\s*\d{1,2}일|\d{1,2}[./]\d{1,2})", meta) if "2차" in meta else None
            if sold and second:
                return "%s 완판 · 2차 %s" % (sold.group(1).replace(" ", ""), second.group(1))
            if second:
                return "2차 %s" % second.group(1)
            if sold:
                return "%s 완판" % sold.group(1).replace(" ", "")
            # 그 밖에는 meta 첫 구절만 (지어내지 않고 원문 그대로)
            return meta.split(",")[0].strip()
    return None


def build_hook(item, products, total_count=None):
    """첫 2.2초 후킹 자막 — 아이템 데이터만으로 조립한다.

    우선순위: 아이템의 `reel_hook`(손으로 다듬은 문구) > 자동 생성.
    자동 생성은 제목·상품 개수·가격대·판매처·완판/2차 사실만 쓴다.
    개수는 '이 편 전체 상품 수'(total_count)를 쓴다 — 컷은 대표 3~4개만 보여 주기 때문.
    """
    n = total_count or len(products)
    ct = (item.get("content_type") or "sale").strip()
    # 영역별 명사·단위 — 팩의 count_unit(종/곳)이 있으면 그 단위를 존중한다
    default_unit = "곳" if ct == "popup" else ("건" if ct == "fandom" else "종")
    raw_unit = (item.get("count_unit") or "").strip()
    unit = raw_unit if raw_unit in ("종", "곳") else default_unit
    noun = ("팝업" if unit == "곳" else
            ("화제" if ct == "fandom" else ("인기템" if ct == "bestseller" else "신상")))
    main = (item.get("reel_hook") or "").strip()
    if not main:
        tail = "%d%s" % (n, unit)
        # 실물 사진이 있는 상품 편만 '실물'을 붙인다(X 게시물 요약 편에는 붙이지 않는다)
        if unit == "종" and any(p.get("image") for p in products):
            tail += " 실물"
        if n >= 2:
            # 두 줄로 또렷하게 끊는다(자동 줄바꿈이 한 단어만 남기는 것을 막는다)
            head = "이번 주말 " if "주말" in (item.get("title") or "") else ""
            main = (("%s키티 %s\n%s" % (head, noun, tail)) if head
                    else ("키티 %s\n%s" % (noun, tail)))
        else:
            main = (item.get("title") or "오늘의 키티 %s" % noun).strip()

    sub = (item.get("reel_hook_sub") or "").strip()
    if not sub:
        bits = []
        price = (item.get("price") or "").strip()
        # '가격 미확인'·'이번 주말 2곳'처럼 가격이 아닌 값은 부제에서 뺀다
        if price and "미확인" not in price and not (ct == "popup" and re.search(r"\d+\s*곳", price)):
            bits.append(price)
        # 판매처가 아니라 X 핸들(@...)로 채워진 편은 판매처 줄에서 제외한다
        stores = [x for x in product_stores(products) if "@" not in x and not x.startswith("X ")]
        if stores:
            if len(stores) <= 3:
                bits.append(" · ".join(stores))
            else:
                bits.append("%s 외 %d곳" % (" · ".join(stores[:3]), len(stores) - 3))
        sub = " · ".join(bits)

    chips = []
    badge = (item.get("badge") or "").strip()
    if badge:
        chips.append(badge)
    fact = urgency_fact(products)
    if fact:
        chips.append(fact)
    return {"main": main, "sub": sub, "chips": chips}


def reel_keyword(item, override=None):
    if override:
        return override.strip().strip("[]")
    for key in ("dm_keyword", "manychat_keyword"):
        value = (item.get(key) or "").strip()
        if value:
            return value.strip("[]")
    return DEFAULT_KEYWORD


# ---------------------------------------------------------------------------
# 배경 / 공통 요소
# ---------------------------------------------------------------------------
def make_bg(accent, glow=(0.90, -0.05), strength=0.20, radius=1250) -> Image.Image:
    """밀크 화이트 그라데이션 + 로즈 글로우(사각 경계 없는 방사형 마스크)."""
    img = Image.new("RGB", (W, H), BG_TOP)
    draw = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        draw.line([(0, y), (W, y)],
                  fill=tuple(int(BG_TOP[i] + (BG_BOTTOM[i] - BG_TOP[i]) * t) for i in range(3)))

    cx, cy = int(W * glow[0]), int(H * glow[1])
    gradient = Image.radial_gradient("L").resize((radius * 2, radius * 2))
    lut = [max(0, min(255, int(255 * strength * (1 - 1.41421356 * (v / 255))))) for v in range(256)]
    mask = gradient.point(lut)
    patch = Image.new("RGBA", (radius * 2, radius * 2), rgba(accent, 1.0))
    patch.putalpha(mask)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    layer.alpha_composite(patch, (cx - radius, cy - radius))
    return composite(img, layer)


def rounded_mask(size, radius):
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], radius=radius, fill=255)
    return mask


def bake_shadow(base: Image.Image, box, radius=RADIUS, blur=22, alpha=30, offset=14) -> Image.Image:
    """사진 카드 그림자를 배경에 미리 구워 둔다(매 프레임 블러 비용 없이 같은 결과)."""
    x1, y1, x2, y2 = [int(v) for v in box]
    mask = Image.new("L", base.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([x1, y1 + offset, x2, y2 + offset], radius=radius, fill=alpha)
    mask = mask.filter(ImageFilter.GaussianBlur(blur))
    overlay = Image.new("RGBA", base.size, (86, 58, 70, 255))
    overlay.putalpha(mask)
    return composite(base, overlay)


def placeholder_tile(size, name: str = "", icon: str = "🎀") -> Image.Image:
    """사진이 없을 때 쓰는 안전 폴백 타일 — 회색 빈 칸 대신 브랜드 톤 카드."""
    w, h = max(64, int(size[0])), max(64, int(size[1]))
    img = Image.new("RGB", (w, h), (255, 244, 248))
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=24, fill=rgba((230, 0, 76), 0.05))
    try:
        d.text((w / 2, h * 0.42), icon or "🎀", font=rc.emoji_font(140), anchor="mm",
               embedded_color=True)
    except Exception:  # noqa: BLE001
        pass
    if name:
        lines, s_size = rc.fit_multiline(d, name, w - 80, 2, max(20, int(h * 0.06)),
                                         max(14, int(h * 0.045)), 800)
        block_h = len(lines) * s_size * 1.25
        rc.draw_lines(d, lines, w / 2, h * 0.66 - block_h / 2, s_size * 1.25,
                      (150, 140, 145), s_size, 800, "center")
    return img


def trim_white(photo: Image.Image, tol: int = 246, pad: float = 0.015) -> Image.Image:
    """상품컷의 빈 흰 여백을 잘라낸다(릴스 카드가 휑해지지 않게). 실패하면 원본 그대로."""
    try:
        src = photo.convert("RGB")
        mask = src.convert("L").point(lambda v: 255 if v < tol else 0)
        box = mask.getbbox()
        if not box:
            return photo
        bw, bh = src.size
        if (box[2] - box[0]) * (box[3] - box[1]) < 0.15 * bw * bh:
            return photo  # 너무 작은 영역만 남으면(로고 한 점 등) 자르지 않는다
        px, py = int((box[2] - box[0]) * pad), int((box[3] - box[1]) * pad)
        box = (max(0, box[0] - px), max(0, box[1] - py), min(bw, box[2] + px), min(bh, box[3] + py))
        return src.crop(box)
    except Exception:  # noqa: BLE001
        return photo


class PhotoPrep:
    """한 상품 사진을 컷마다 '캔 번스'로 움직일 수 있게 미리 확대해 둔다.

    - cover: 사진이 칸을 가득 채운다(잘라냄)
    - contain: 비율을 지켜 흰 칸 안에 넣는다(포스터·카드 이미지처럼 잘리면 안 되는 컷)
    프레임마다 원본을 다시 리사이즈하지 않고, 최대 줌 배율로 한 번만 키운 뒤 필요한 만큼만 잘라 쓴다.
    """

    def __init__(self, photo: Image.Image, box, zmax: float = 1.14, contain: bool = False):
        self.zmax = zmax
        self.box = box
        bw, bh = box[2] - box[0], box[3] - box[1]
        src = trim_white(photo if photo.mode == "RGB" else photo.convert("RGB"))
        if contain:
            # 칸 비율(zmax 배율)을 맞춘 캔버스를 만들어, 같은 사진을 흐리게 깔고 또렷한 원본을 맞춤해 올린다.
            # (포스터·카드 이미지처럼 잘리면 안 되는 컷에서 칸이 휑해지지 않는다)
            tw, th = max(bw, int(round(bw * zmax))), max(bh, int(round(bh * zmax)))
            k = max(tw / src.width, th / src.height)
            blur = src.resize((max(tw, int(round(src.width * k))),
                               max(th, int(round(src.height * k)))), Image.LANCZOS)
            left, top = (blur.width - tw) // 2, (blur.height - th) // 2
            canvas = blur.crop((left, top, left + tw, top + th)).filter(ImageFilter.GaussianBlur(38))
            canvas = Image.blend(canvas, Image.new("RGB", (tw, th), WHITE), 0.30)
            ratio = min(bw / src.width, bh / src.height) * 0.97
            rw, rh = max(1, int(round(src.width * ratio))), max(1, int(round(src.height * ratio)))
            canvas.paste(src.resize((rw, rh), Image.LANCZOS), ((tw - rw) // 2, (th - rh) // 2))
            self.base = canvas
        else:
            k = max(bw / src.width, bh / src.height) * zmax
            self.base = src.resize((max(bw, int(round(src.width * k))),
                                    max(bh, int(round(src.height * k)))), Image.LANCZOS)

    def crop(self, zoom: float, fx: float = 0.5, fy: float = 0.5) -> Image.Image:
        bw, bh = self.box[2] - self.box[0], self.box[3] - self.box[1]
        zoom = clamp(zoom, 1.0, self.zmax)
        cw = min(self.base.width, int(round(bw * self.zmax / zoom)))
        ch = min(self.base.height, int(round(bh * self.zmax / zoom)))
        left = int(round((self.base.width - cw) * clamp(fx)))
        top = int(round((self.base.height - ch) * clamp(fy)))
        return self.base.crop((left, top, left + cw, top + ch)).resize((bw, bh), Image.LANCZOS)


def want_contain(photo: Image.Image, box, wide: float = 1.45, tall: float = 0.62) -> bool:
    """칸 비율과 사진 비율이 크게 다르면 잘라내지 않고 'contain'으로 넣는다."""
    bw, bh = box[2] - box[0], box[3] - box[1]
    ar_img = photo.width / max(1, photo.height)
    ar_box = bw / max(1, bh)
    ratio = ar_img / ar_box
    # 가로로 아주 넓은 그래픽(포스터·카드 안내물)만 맞춤, 나머지 상품 사진은 채움(cover)
    return ratio > wide or ratio < tall


def paste_photo(img: Image.Image, photo: Image.Image, box, accent, mask):
    img.paste(photo, (int(box[0]), int(box[1])), mask)
    ImageDraw.Draw(img, "RGBA").rounded_rectangle(
        [box[0], box[1], box[2], box[3]], radius=RADIUS, outline=rgba(accent, 0.26), width=2)


def with_alpha(img: Image.Image, alpha: float, fn) -> Image.Image:
    """자막 페이드 — 투명 레이어에 그린 뒤 알파를 곱해 합성하고 RGB로 돌려준다."""
    if alpha <= 0.004:
        return img
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    fn(ImageDraw.Draw(layer, "RGBA"))
    if alpha < 0.996:
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * alpha)))
    return composite(img, layer)


def draw_logo(img, d, handle: str, brand: str, accent=INK):
    """좌측 상단 로고 — 카드뉴스와 같은 A안 리본 마크 + 핸들.

    우측 상단은 일부러 비운다(릴스 UI·아이콘 충돌 방지).
    리본 PNG가 없으면 예전처럼 점으로 대신한다.
    """
    mark = rc.logo_mark(52)
    if mark is not None:
        img.paste(mark, (int(PAD), 88), mark)
        x = PAD + mark.width + 16
    else:
        d.ellipse([PAD - 2, 96, PAD + 12, 110], fill=accent)
        x = PAD + 26
    d.text((x, 108), handle, font=rc.get_fonts().get(28, 800), fill=INK, anchor="lm")
    if brand:
        d.text((x, 144), brand, font=rc.get_fonts().get(19, 600), fill=MUTED, anchor="lm")


def draw_progress(d, progress: float, accent):
    d.rectangle([0, 0, W, 8], fill=rgba((30, 20, 25), 0.06))
    d.rectangle([0, 0, max(4, int(W * clamp(progress))), 8], fill=accent)


# ---------------------------------------------------------------------------
# 컷 1 — 후킹
# ---------------------------------------------------------------------------
HOOK_GRID_TOP_MIN, HOOK_GRID_BOTTOM = 560, 1500


def hook_boxes(n: int, top: int, bottom: int, gap: int = 18):
    """후킹 컷 상품 사진 그리드(2×2 기본, 5개 이상이면 3열)."""
    full_w = W - PAD * 2
    height = bottom - top
    if n <= 1:
        return [(PAD, top, W - PAD, bottom)]
    if n == 2:
        col_w = (full_w - gap) // 2
        return [(PAD, top, PAD + col_w, bottom), (PAD + col_w + gap, top, W - PAD, bottom)]
    if n == 3:
        # 카드 표지와 같은 2+1 배치 — 한 칸이 비어 보이지 않게 세 번째 타일은 전체 폭
        col_w = (full_w - gap) // 2
        row_h = (height - gap) // 2
        return [(PAD, top, PAD + col_w, top + row_h),
                (PAD + col_w + gap, top, W - PAD, top + row_h),
                (PAD, top + row_h + gap, W - PAD, bottom)]
    cols = 2 if n <= 4 else 3
    rows = 2
    col_w = (full_w - gap * (cols - 1)) // cols
    row_h = (height - gap) // rows
    boxes = []
    for i in range(min(n, cols * rows)):
        row, col = divmod(i, cols)
        x1 = PAD + col * (col_w + gap)
        y1 = top + row * (row_h + gap)
        boxes.append((x1, y1, x1 + col_w, y1 + row_h))
    return boxes


def hook_text_metrics(hook, max_w):
    """후킹 자막이 차지하는 높이를 미리 재서 사진 그리드 시작점을 정한다."""
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    lines, size = rc.fit_multiline(probe, hook["main"], max_w, 2, 92, 56, 900)
    h_main = len(lines) * size * 1.16
    h_sub = 0
    if hook["sub"]:
        s_lines, s_size = rc.fit_multiline(probe, hook["sub"], max_w, 2, 32, 23, 500)
        h_sub = 16 + len(s_lines) * s_size * 1.36
    return lines, size, h_main + h_sub


def scene_hook(img, cut, u, opts, accent):
    d = ImageDraw.Draw(img, "RGBA")
    hook = cut["hook"]
    draw_logo(img, d, opts.handle, opts.brand, accent)

    y = 208
    for i, chip in enumerate(hook["chips"][:2]):
        rc.pill(d, chip, PAD, y, size=23, weight=800,
                fill=accent if i == 1 else rgba(accent, 0.09),
                stroke=None if i == 1 else rgba(accent, 0.45),
                color=WHITE if i == 1 else accent, pad_y=11)
        y += 56

    max_w = W - PAD * 2
    _lines, _size, text_h = hook_text_metrics(hook, max_w)
    text_top = y + 22
    grid_top = int(min(max(text_top + text_h + 46, HOOK_GRID_TOP_MIN),
                       HOOK_GRID_BOTTOM - 2 * 260))

    # 0.0초부터 표지가 선명하게 떠 있어야 한다(인스타 프로필 3열 그리드 썸네일이 0초 프레임).
    # 페이드인을 두면 썸네일이 백지로 보이므로 훅 컷은 처음부터 100% 불투명.
    a = 1.0
    rise = 0

    def paint_text(d2):
        lines, size = rc.fit_multiline(d2, hook["main"], max_w, 2, 92, 56, 900)
        yy = text_top + rise
        yy = rc.draw_lines(d2, lines, PAD, yy, size * 1.16, INK, size, 900, "left")
        if hook["sub"]:
            s_lines, s_size = rc.fit_multiline(d2, hook["sub"], max_w, 2, 32, 23, 500)
            rc.draw_lines(d2, s_lines, PAD, yy + 16, s_size * 1.36, SUB, s_size, 500, "left")

    img = with_alpha(img, a, paint_text)

    # 상품 사진 그리드 — 타일이 조금씩 늦게 나타난다(움직임 + 시선 분산)
    boxes = hook_boxes(len(cut["photos"]), grid_top, HOOK_GRID_BOTTOM)
    for i, (prep, box, _prod) in enumerate(zip(cut["photos"], boxes, cut["products"])):
        t0 = 0.0
        ta = 1.0  # 0초 프레임부터 사진이 그대로 보이게(느린 줌만 남긴다)
        if ta <= 0.01:
            continue
        zoom = 1.02 + 0.07 * smooth((u - t0) / 0.9)
        crop = prep.crop(zoom, 0.5, 0.5)
        if ta < 0.99:
            crop = Image.blend(Image.new("RGB", crop.size, WHITE), crop, ta)
        slot = (box[0], box[1], box[2], box[3])
        img.paste(crop, (int(box[0]), int(box[1])), rounded_mask(crop.size, 22))
        ImageDraw.Draw(img, "RGBA").rounded_rectangle(slot, radius=22, outline=rgba(accent, 0.26), width=2)

    if opts.date_label:
        ImageDraw.Draw(img, "RGBA").text(
            (PAD, 1552), opts.date_label, font=rc.get_fonts().get(21, 500), fill=MUTED, anchor="lm")
    return img


# ---------------------------------------------------------------------------
# 컷 2..N — 대표 상품
# ---------------------------------------------------------------------------
PRODUCT_BOX = (PAD, 226, W - PAD, 1206)


def scene_product(img, cut, u, opts, accent):
    d = ImageDraw.Draw(img, "RGBA")
    prod = cut["product"]
    idx, total = cut["index"], cut["total"]
    draw_logo(img, d, opts.handle, opts.brand, accent)

    # 사진: 캔 번스(살짝 당겨지며 위로 흐른다) — 매 프레임이 실제로 다르다
    zoom = 1.02 + 0.12 * smooth(u * 0.92)
    crop = cut["prep"].crop(zoom, 0.5, 0.35 + 0.06 * smooth(u))
    paste_photo(img, crop, PRODUCT_BOX, accent, cut["mask"])

    d = ImageDraw.Draw(img, "RGBA")
    no_txt = "%02d / %02d" % (idx, total)
    f = rc.get_fonts().get(21, 800)
    tw = d.textlength(no_txt, font=f)
    d.rounded_rectangle([PRODUCT_BOX[0] + 22, PRODUCT_BOX[3] - 74, PRODUCT_BOX[0] + 46 + tw,
                         PRODUCT_BOX[3] - 24], radius=25, fill=(255, 255, 255, 232))
    d.text((PRODUCT_BOX[0] + 34, PRODUCT_BOX[3] - 49), no_txt, font=f, fill=INK, anchor="lm")

    a = smooth((u - 0.04) / 0.16)
    rise = int((1 - a) * 22)

    def paint(d2):
        y = 1248 + rise
        store = (prod.get("store") or "").strip()
        if store:
            rc.pill(d2, store, PAD, y, size=23, weight=800, fill=rgba(accent, 0.09),
                    stroke=rgba(accent, 0.45), color=accent, pad_y=11)
            y += 62
        lines, size = rc.fit_multiline(d2, prod.get("name") or "", W - PAD * 2, 2, 52, 34, 900)
        y = rc.draw_lines(d2, lines, PAD, y, size * 1.16, INK, size, 900, "left")
        price = (prod.get("price") or "").strip()
        if price:
            p_size = 52 if len(price) <= 14 else 42
            d2.text((PAD, y + 8), price, font=rc.get_fonts().get(p_size, 900), fill=accent,
                    anchor="la", stroke_width=rc.Fonts.stroke_for(p_size, 900), stroke_fill=accent)
            y += 8 + int(p_size * 1.2)
        meta = (prod.get("meta") or "").strip()
        if meta:
            d2.text((PAD, y + 2), rc.ellipsize(d2, meta, W - PAD * 2, 25, 500),
                    font=rc.get_fonts().get(25, 500), fill=MUTED, anchor="la")

    return with_alpha(img, a, paint)


# ---------------------------------------------------------------------------
# 마지막 컷 — CTA
# ---------------------------------------------------------------------------
def make_watermark(icon: str, size=520, alpha=0.12):
    try:
        tile = Image.new("RGBA", (300, 300), (0, 0, 0, 0))
        ImageDraw.Draw(tile).text((150, 150), icon or "🎀", font=rc.emoji_font(140),
                                  anchor="mm", embedded_color=True)
        tile = tile.resize((size, size), Image.LANCZOS)
        tile.putalpha(tile.getchannel("A").point(lambda v: int(v * alpha)))
        return tile
    except Exception:  # noqa: BLE001 - 이모지 폰트가 없으면 워터마크만 생략
        return None


def scene_cta(img, cut, u, opts, accent):
    wm = cut.get("watermark")
    if wm is not None:
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        layer.alpha_composite(wm, (W // 2 - wm.width // 2, 900 - wm.height // 2))
        img = composite(img, layer)

    d = ImageDraw.Draw(img, "RGBA")
    draw_logo(img, d, opts.handle, opts.brand, accent)

    kw = cut["keyword"]
    a = smooth(u / 0.22)
    rise = int((1 - a) * 34)
    pulse = 1.0 + 0.04 * smooth(min(1.0, u / 0.7))

    def paint(d2):
        y = 556 + rise
        d2.text((W / 2, y), "마지막 한 가지", font=rc.get_fonts().get(30, 700), fill=MUTED, anchor="mm")
        y += 100
        d2.text((W / 2, y), "팔로우 + 댓글", font=rc.get_fonts().get(82, 900), fill=INK, anchor="mm",
                stroke_width=rc.Fonts.stroke_for(82, 900), stroke_fill=INK)
        y += 138

        kw_size = int(round(92 * pulse))
        kw_font = rc.get_fonts().get(kw_size, 900)
        label = "[%s]" % kw
        tw = d2.textlength(label, font=kw_font)
        box_w, box_h = tw + 100, 150 * pulse
        left = W / 2 - box_w / 2
        d2.rounded_rectangle([left, y, left + box_w, y + box_h], radius=box_h / 2,
                             fill=rgba(accent, 0.10), outline=rgba(accent, 0.62), width=3)
        d2.text((W / 2, y + box_h / 2 + 2), label, font=kw_font, fill=accent, anchor="mm",
                stroke_width=rc.Fonts.stroke_for(kw_size, 900), stroke_fill=accent)
        y += box_h + 76

        d2.text((W / 2, y), "→ 구매처 링크 DM", font=rc.get_fonts().get(54, 900), fill=INK,
                anchor="mm", stroke_width=rc.Fonts.stroke_for(54, 900), stroke_fill=INK)
        y += 76
        d2.text((W / 2, y), "DM이 안 보이면 메시지 요청함 확인",
                font=rc.get_fonts().get(26, 600), fill=MUTED, anchor="mm")

    img = with_alpha(img, a, paint)

    a2 = smooth((u - 0.12) / 0.25)

    def paint_brand(d2):
        y = 1300
        d2.text((W / 2, y), opts.handle, font=rc.get_fonts().get(60, 900), fill=INK, anchor="mm",
                stroke_width=rc.Fonts.stroke_for(60, 900), stroke_fill=INK)
        y += 76
        link_font = rc.get_fonts().get(28, 600)
        label = opts.hub_label
        lw = d2.textlength(label, font=link_font)
        d2.rounded_rectangle([W / 2 - lw / 2 - 26, y - 30, W / 2 + lw / 2 + 26, y + 30],
                             radius=30, fill=(255, 255, 255, 176))
        d2.text((W / 2, y + 1), label, font=link_font, fill=SUB, anchor="mm")
        if opts.note:
            d2.text((W / 2, y + 94), rc.ellipsize(d2, opts.note, W - PAD * 2, 21, 500),
                    font=rc.get_fonts().get(21, 500), fill=MUTED, anchor="mm")

    return with_alpha(img, a2, paint_brand)


SCENES = {"hook": scene_hook, "product": scene_product, "cta": scene_cta}


# ---------------------------------------------------------------------------
# 씬 준비
# ---------------------------------------------------------------------------
def prepare_cuts(item, products, all_products, opts, accent, state):
    cuts = []

    hook = build_hook(item, products, total_count=len(all_products))
    icon = item.get("icon") or "🎀"
    photos = []
    for prod, box in zip(products, hook_boxes(len(products), 600, HOOK_GRID_BOTTOM)):
        photo = rc.load_photo(state, prod.get("image"))
        if photo is not None:
            # 후킹 타일은 좁아서 가로 그래픽(카드 안내물)은 맞춤, 상품 사진은 채움
            photos.append(PhotoPrep(photo, box, zmax=1.12,
                                    contain=want_contain(photo, box, wide=1.30, tall=0.58)))
        else:
            photos.append(PhotoPrep(placeholder_tile((960, 860), prod.get("name") or "", icon),
                                    box, zmax=1.08, contain=False))
    cuts.append({"kind": "hook", "hook": hook, "photos": photos, "products": products})

    box = PRODUCT_BOX
    mask = rounded_mask((box[2] - box[0], box[3] - box[1]), RADIUS)
    total = len(products)
    for i, prod in enumerate(products, 1):
        photo = rc.load_photo(state, prod.get("image"))
        if photo is None:
            # 사진이 없으면 안전 폴백: 브랜드 톤 카드 + 상품명(카드 렌더러와 같은 처리)
            fallback = placeholder_tile((box[2] - box[0], box[3] - box[1]),
                                        prod.get("name") or "", icon)
            prep = PhotoPrep(fallback, box, zmax=1.06, contain=False)
        else:
            prep = PhotoPrep(photo, box, contain=want_contain(photo, box))
        cuts.append({"kind": "product", "product": prod, "prep": prep, "mask": mask,
                     "index": i, "total": total})

    cuts.append({"kind": "cta", "keyword": opts.keyword,
                 "watermark": make_watermark(item.get("icon") or "🎀", alpha=0.07)})
    return cuts


def cut_base(cut, accent, cache):
    """컷별 정지 배경(그림자·글로우 포함). 프레임마다 복사해서 쓴다."""
    key = cut["kind"]
    if key not in cache:
        if key == "cta":
            # 글로우를 살짝 옮긴 배경 두 장을 크로스페이드해 '숨쉬는' 느낌을 준다
            cache["cta"] = make_bg(accent, glow=(0.46, 0.26), strength=0.15, radius=880)
            cache["cta2"] = make_bg(accent, glow=(0.56, 0.33), strength=0.21, radius=1000)
            return cache["cta"]
        base = make_bg(accent, glow=(0.92, -0.04), strength=0.18, radius=1150)
        if key == "product":
            base = bake_shadow(base, PRODUCT_BOX)
        cache[key] = base
    return cache[key]


# ---------------------------------------------------------------------------
# 프레임 → MP4
# ---------------------------------------------------------------------------
def plan_cut_seconds(cuts, per_cut=None):
    """컷별 화면 표시 시간(초)을 정한다.

    2026-12-12 확정: 한 화면은 **최소 2.2초** 머문다(사용자 피드백 "화면 전환 너무 빨라").
    기본 편성은 표지 2.2초 · 본문 2.5초 · CTA 2.5초(4컷 12.2초 · 5컷 12.2초).
    컷이 많아 총길이가 MAX_TARGET_SEC을 넘으면 본문 컷을 0.1초씩 줄여 맞추되
    MIN_CUT_SEC(2.2초) 아래로는 내리지 않는다.
    --per-cut 을 주면 그 길이를 모든 컷에 똑같이 쓰되, MIN_CUT_SEC 미만은 거부한다.
    """
    if per_cut is not None:
        if per_cut < MIN_CUT_SEC - 1e-9:
            raise SystemExit("[x] --per-cut %.2f초 — 한 화면은 최소 %.1f초 이상이어야 합니다"
                             % (per_cut, MIN_CUT_SEC))
        return [round(per_cut, 2)] * len(cuts)

    nbody = sum(1 for c in cuts if c["kind"] == "product")
    body = BODY_SEC
    while HOOK_SEC + body * nbody + CTA_SEC > MAX_TARGET_SEC + 1e-9 and body > MIN_CUT_SEC:
        body = round(max(MIN_CUT_SEC, body - 0.1), 2)

    durations = []
    for cut in cuts:
        if cut["kind"] == "hook":
            durations.append(HOOK_SEC)
        elif cut["kind"] == "cta":
            durations.append(CTA_SEC)
        else:
            durations.append(body)

    # 아주 짧은 편(단일 아이템·1컷 등)은 7초 이상이 되도록 조금씩 늘린다
    while sum(durations) < MIN_DURATION - 1e-9:
        durations = [round(d + 0.1, 2) for d in durations]
    if sum(durations) > MAX_DURATION + 1e-9:
        raise SystemExit("[x] 총 길이 %.2f초 — %g~%g초여야 합니다(--cuts/--per-cut 조정)"
                         % (sum(durations), MIN_DURATION, MAX_DURATION))
    return durations


def render_frames(cuts, durations, opts, accent, frames_dir: pathlib.Path):
    """컷별 길이(durations)대로 프레임을 그린다 — 표지·본문·CTA의 길이가 다를 수 있다."""
    frames_dir.mkdir(parents=True, exist_ok=True)
    cut_frames = [max(1, int(round(d * FPS))) for d in durations]
    starts = [0]
    for n in cut_frames[:-1]:
        starts.append(starts[-1] + n)
    total_frames = sum(cut_frames)
    total_dur = total_frames / FPS
    base_cache = {}
    white = Image.new("RGB", (W, H), WHITE)

    for f in range(total_frames):
        ci = max(0, bisect.bisect_right(starts, f) - 1)
        u = clamp((f - starts[ci]) / cut_frames[ci])
        cut = cuts[ci]
        img = cut_base(cut, accent, base_cache).copy()
        if cut["kind"] == "cta":
            img = Image.blend(img, base_cache["cta2"], smooth(u))

        img = SCENES[cut["kind"]](img, cut, u, opts, accent)

        d = ImageDraw.Draw(img, "RGBA")
        draw_progress(d, (f + 1) / total_frames, accent)

        # 컷 전환: 2프레임 화이트 플래시(하드컷이 튀지 않게)
        local = f - starts[ci]
        if ci > 0 and local in (0, 1):
            img = Image.blend(img, white, 0.45 if local == 0 else 0.16)

        img.save(frames_dir / ("%05d.jpg" % (f + 1)), "JPEG", quality=95,
                 subsampling=2, optimize=False)
    return total_frames, total_dur


def audio_filter(dur: float, bgm_volume: float, has_bgm: bool):
    if has_bgm:
        return ("volume=%.3f,afade=t=in:st=0:d=0.35,"
                "afade=t=out:st=%.3f:d=0.7" % (bgm_volume, max(0.0, dur - 0.8)))
    # 무음 방지: 거의 들리지 않는 핑크노이즈 앰비언트(약 -56dBFS) + 페이드
    return ("lowpass=f=1100,volume=1.0,"
            "afade=t=in:st=0:d=0.6,afade=t=out:st=%.3f:d=0.6" % max(0.0, dur - 0.7))


def encode(frames_dir: pathlib.Path, out_path: pathlib.Path, dur: float, opts):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-loglevel", "error",
           "-framerate", str(FPS), "-i", str(frames_dir / "%05d.jpg")]
    if opts.bgm:
        cmd += ["-stream_loop", "-1", "-i", str(opts.bgm)]
        afilter = audio_filter(dur, opts.bgm_volume, True)
    else:
        cmd += ["-f", "lavfi", "-i",
                "anoisesrc=color=pink:amplitude=%.5f:sample_rate=44100:duration=%.3f"
                % (opts.ambient, dur)]
        afilter = audio_filter(dur, opts.bgm_volume, False)

    cmd += [
        "-map", "0:v:0", "-map", "1:a:0",
        "-t", "%.3f" % dur,
        # JPEG(풀레인지) → 표준 TV 레인지 yuv420p (인스타는 yuvj420p 를 싫어한다)
        "-vf", "scale=in_range=full:out_range=tv:flags=lanczos,format=yuv420p",
        "-c:v", "libx264", "-preset", "medium", "-crf", str(opts.crf),
        "-pix_fmt", "yuv420p", "-color_range", "tv",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-r", str(FPS), "-g", str(FPS * 2),
        "-af", afilter,
        "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-ac", "2",
        "-movflags", "+faststart", "-shortest",
        str(out_path),
    ]
    subprocess.run(cmd, check=True)
    return out_path


# ---------------------------------------------------------------------------
# 검증
# ---------------------------------------------------------------------------
def probe(path: pathlib.Path):
    res = subprocess.run(["ffprobe", "-v", "error", "-print_format", "json",
                          "-show_format", "-show_streams", str(path)],
                         check=True, capture_output=True, text=True)
    return json.loads(res.stdout)


def still(path: pathlib.Path, t: float, out: pathlib.Path):
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "%.3f" % t, "-i", str(path),
                    "-frames:v", "1", "-q:v", "2", str(out)], check=True)
    return out


def verify_video(path: pathlib.Path, check_dir: pathlib.Path | None = None):
    """규격·스트림·모션을 실제 파일에서 검사한다(보고서에 그대로 쓰는 수치)."""
    path = pathlib.Path(path)
    report = {"file": str(path), "ok": True, "problems": []}
    if not path.exists():
        return {"file": str(path), "ok": False, "problems": ["파일 없음"]}

    info = probe(path)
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
        bad("오디오 스트림 없음(음소거 릴스로 걸러질 수 있음)")
    elif audio.get("codec_name") != "aac":
        bad("오디오 코덱 %s (기대 aac)" % audio.get("codec_name"))
    if not (MIN_DURATION <= dur <= MAX_DURATION):
        bad("길이 %.2f초 (기대 %g~%g초)" % (dur, MIN_DURATION, MAX_DURATION))

    if check_dir is None:
        check_dir = path.parent / (path.stem + "-check")
    check_dir.mkdir(parents=True, exist_ok=True)
    marks = [0.5, max(1.6, dur * 0.45), dur - 0.35]
    stills = [str(still(path, min(t, max(0.0, dur - 0.05)),
                        check_dir / ("frame-%d-%.1fs.jpg" % (i, t))))
              for i, t in enumerate(marks, 1)]
    report["stills"] = stills

    # 모션 검사: 같은 컷 안(0.4초 차)에서도 프레임이 달라야 '정지 화면'이 아니다.
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="hk-reel-check-"))
    a = still(path, min(0.4, dur / 4), tmp / "a.jpg")
    b = still(path, min(0.8, dur / 2), tmp / "b.jpg")
    with Image.open(a) as ia, Image.open(b) as ib:
        diff = ImageStat.Stat(ImageChops.difference(ia.convert("L"), ib.convert("L"))).mean[0]
    report["motion_diff_0.4s"] = round(diff, 2)
    if diff < 1.5:
        bad("0.4초 간격 프레임 차이 %.2f — 사실상 정지 화면" % diff)
    shutil.rmtree(tmp, ignore_errors=True)
    report["check_dir"] = str(check_dir)
    return report


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------
def main(argv=None):
    parser = argparse.ArgumentParser(description="헬로키티 릴스(1080×1920 MP4) 렌더러")
    parser.add_argument("--id", help="data.json 아이템 id")
    parser.add_argument("--latest", action="store_true", help="가장 최근 date 아이템")
    parser.add_argument("--item-json", help="data.json 대신 읽을 JSON(insta-pack 등)")
    parser.add_argument("--item-id", help="--item-json 안에서 고를 편 id")
    parser.add_argument("--date", help="출력 폴더 날짜 (기본: 오늘)")
    parser.add_argument("--out", default=str(HERE / "assets" / "reels"), help="기준 폴더")
    parser.add_argument("--handle", default=DEFAULT_HANDLE)
    parser.add_argument("--brand", default=DEFAULT_BRAND)
    parser.add_argument("--hub", default=DEFAULT_HUB)
    parser.add_argument("--keyword", help="CTA 댓글 키워드 강제 지정")
    parser.add_argument("--accent", default=DEFAULT_ACCENT)
    parser.add_argument("--cuts", type=int, default=4, help="대표 상품 컷 수(3~4 권장)")
    parser.add_argument("--per-cut", type=float, help="컷 길이(초, 기본 1.5 — 총 길이가 7초 미만이면 자동으로 늘린다)")
    parser.add_argument("--bgm", help="BGM 오디오 파일 경로")
    parser.add_argument("--bgm-volume", type=float, default=0.5)
    parser.add_argument("--ambient", type=float, default=0.0040)
    parser.add_argument("--crf", type=int, default=20)
    parser.add_argument("--frames", help="프레임 임시 폴더")
    parser.add_argument("--keep-frames", action="store_true")
    parser.add_argument("--no-check", action="store_true")
    parser.add_argument("--verify", help="렌더 없이 완성된 MP4 검사")
    parser.add_argument("--json", action="store_true")
    opts = parser.parse_args(argv)

    if opts.verify:
        report = verify_video(pathlib.Path(opts.verify))
        if opts.json:
            print(json.dumps(report, ensure_ascii=False))
        else:
            size = report.get("size") or ["?", "?"]
            print("파일:", report["file"])
            print("규격: %sx%s · %s · %s · %s · %.2fs · %.1fMB" % (
                size[0], size[1], report.get("vcodec"), report.get("pix_fmt"),
                report.get("acodec"), report.get("duration") or 0,
                (report.get("bytes") or 0) / 1024 / 1024))
            print("모션(0.4s 차이):", report.get("motion_diff_0.4s"))
            for s in report.get("stills") or []:
                print("스틸:", s)
            print("검증:", "통과" if report["ok"] else "실패 — " + "; ".join(report["problems"]))
        return 0 if report["ok"] else 1

    opts.date = opts.date or datetime.now(TZ).date().isoformat()
    opts.hub = opts.hub or os.environ.get("GITHUB_PAGES_BASE_URL", DEFAULT_HUB)
    opts.hub_label = re.sub(r"^https?://", "", opts.hub).rstrip("/")
    if opts.bgm and not pathlib.Path(opts.bgm).exists():
        raise SystemExit("[x] BGM 파일 없음: %s" % opts.bgm)

    item = load_item(opts)
    all_products = pack_products(item)
    products = all_products[:max(1, opts.cuts)]
    opts.keyword = reel_keyword(item, opts.keyword)
    # 고지 문구의 ISO 날짜는 릴스 문구에 맞게 12.12 형태로 줄인다
    opts.note = re.sub(r"\d{4}-(\d{2})-(\d{2})", lambda m: "%d.%d" % (int(m.group(1)), int(m.group(2))),
                       item.get("sale_note") or "")
    opts.date_label = item.get("date_label") or ""
    accent = rc.hex_rgb(opts.accent)

    cuts = prepare_cuts(item, products, all_products, opts, accent, {"images": {}})
    # 컷별 표시 시간 — 표지 2.2 · 본문 2.5 · CTA 2.5초(한 화면 최소 2.2초)
    durations = plan_cut_seconds(cuts, opts.per_cut)
    opts.per_cut = durations
    total_dur = sum(durations)
    if not (MIN_DURATION <= total_dur <= MAX_DURATION):
        raise SystemExit("[x] 총 길이 %.2f초 — %g~%g초여야 합니다(--cuts/--per-cut 조정)"
                         % (total_dur, MIN_DURATION, MAX_DURATION))

    out_root = pathlib.Path(opts.out)
    out_dir = out_root if out_root.name == opts.date else out_root / opts.date
    out_path = out_dir / ("%s.mp4" % (item.get("id") or "reel"))

    frames_dir = pathlib.Path(opts.frames) if opts.frames else pathlib.Path(
        tempfile.mkdtemp(prefix="hk-reel-frames-"))
    frames_dir.mkdir(parents=True, exist_ok=True)

    total_frames, total_dur = render_frames(cuts, durations, opts, accent, frames_dir)
    encode(frames_dir, out_path, total_dur, opts)
    if not opts.keep_frames and not opts.frames:
        shutil.rmtree(frames_dir, ignore_errors=True)

    timeline, t0 = [], 0.0
    for cut, sec in zip(cuts, durations):
        timeline.append({"kind": cut["kind"], "start": round(t0, 2), "seconds": round(sec, 2)})
        t0 += sec
    report = {"item": item.get("id"), "title": item.get("title"), "file": str(out_path),
              "duration": round(total_dur, 3), "frames": total_frames, "fps": FPS,
              "size": [W, H], "cuts": len(cuts), "cut_seconds": [round(d, 2) for d in durations],
              "cut_seconds_min": min(durations), "timeline": timeline,
              "keyword": opts.keyword, "hook": build_hook(item, products, len(all_products)),
              "products": [p.get("name") for p in products],
              "bgm": str(opts.bgm) if opts.bgm else None,
              "audio": "bgm" if opts.bgm else "ambient(무음 방지, 약 -48dBFS)", "ok": True}
    if not opts.no_check:
        check = verify_video(out_path)
        report["verify"] = check
        report["ok"] = check["ok"]
    (out_dir / ("%s.json" % (item.get("id") or "reel"))).write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    if opts.json:
        print(json.dumps(report, ensure_ascii=False))
    else:
        print("=" * 74)
        print("릴스 렌더 · %s · %s" % (item.get("id"), item.get("title")))
        print("=" * 74)
        print("후킹:", report["hook"]["main"], "/", report["hook"]["sub"])
        print("컷:", " + ".join(c["kind"] for c in cuts),
              "→ %d컷 · %.1f초 (컷당 %s초)" % (len(cuts), total_dur,
                                                   "/".join("%.1f" % s for s in durations)))
        print("키워드:", opts.keyword)
        print("오디오:", "BGM 믹싱 (%s)" % opts.bgm if opts.bgm else "무음 방지 앰비언트 AAC (약 -48dBFS)")
        print("출력:", out_path)
        if "verify" in report:
            v = report["verify"]
            print("검증:", "통과" if v["ok"] else "실패 — " + "; ".join(v["problems"]))
            print("  %sx%s · %s/%s · %s · %s · %.2fs · %.1fMB" % (
                v["size"][0], v["size"][1], v["vcodec"], v["pix_fmt"], v["acodec"],
                v["fps"], v["duration"], v["bytes"] / 1024 / 1024))
            print("  프레임 모션 차이:", v["motion_diff_0.4s"])
            for s in v["stills"]:
                print("  스틸:", s)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
