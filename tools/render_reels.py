#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
헬로키티 릴스(1080×1920 · 9:16) 렌더러
======================================
`render_cards.py`(1080×1350 카드)와 **같은 팔레트·폰트·문구 규칙**을 쓰면서, 인스타 릴스용
세로 영상 MP4를 서버에서 바로 만든다. 카드뉴스가 '저장·아카이브용'이라면 이쪽은
'비팔로워 유입용'이다 — 탐색 탭·릴스 탭 추천을 타기 위한 주력 포맷(주 4~5회).

2026-12-12 확정 구성
- 1080×1920 · 30fps · H.264(yuv420p) · **7~18초 짧은 루프형**(정지 화면 1장 금지)
- 컷은 **컷당 2.2~2.5초(기본 2.4초)** 하드컷: 후킹 + 대표 상품 3~4컷 + CTA (5컷 12.0초 · 6컷 14.4초)
  (2026-12-12 밤: 1.5초 전환이 너무 빨라 자막을 읽기 어렵다는 피드백으로 컷 길이를 늘렸다)
- 컷마다 캔 번스(느린 줌·팬) + 자막 페이드/라이즈 + 상단 진행 바 → 매 프레임이 실제로 움직인다

2026-12-13 확정 — **3가지 창의적 연출 믹스(1안)** (`--template`)
- `classic` : 기존 연출(느린 줌·팬) · 컷당 2.2~2.5초(기본 2.4초) · 총 7~18초
- `split_compare` : 상하 2~3분할 — 상단 실물 컷 / 하단 가격·옵션 비교 패널 · 컷당 2.2~2.5초(기본 2.4초)
- `dynamic_zoom` : 디테일·중앙 포커스로 부드러운 줌인·패닝(캔 번스 강화) · 컷당 2.2~2.5초(기본 2.4초)
- `fast_tempo` : 0.8~1.2초 빠른 비트 컷(기본 1.0초)으로 10초 이내(총 6.0~10.0초) 템포형
- `--template auto`(기본)는 편 JSON의 `reel_template`(SSOT 팩이 주제별로 1편씩 배정)을 따르고,
  없으면 `classic` 이다. `--template <이름>` 으로 강제 지정할 수 있다.
- **0초 백지 금지(영구 규칙)**: 후킹 컷은 t=0.0s 첫 프레임부터 제목·썸네일이 완전히 그려진 상태다.
  페이드인으로 시작하면 인스타 프로필 그리드 썸네일이 하얀 빈 화면으로 뜬다.
- **커버 이미지 동봉**: 렌더할 때마다 같은 폴더에 `<편 id>-cover.jpg`(0초 프레임, 1080×1920)를 함께 만든다.
  인스타 업로드 화면에서 "커버 지정"으로 바로 올린다.
- 좌측 상단 `@todaykitty.kr` 로고 고정 · **우측 상단은 비움**(외부 워터마크 절대 금지)
- **인스타 3:4 그리드 안전 여백(영구 규칙)**: 그리드는 9:16의 위아래를 잘라 중앙 3:4만 보여 준다.
  첫 컷의 로고·자막·상품 썸네일은 전부 `y = 240 ~ 1680` 안에 둔다(로고는 `LOGO_TOP = 252` 고정).
- 밀크 화이트(#FFFFFF/#FFF7FA) + 로즈(#E6004C) 브랜드 톤
- **첫 컷(0~2초) 실용 결론 강조(2026-12-13 확정)**: 제목 아래에 **가격·품번(상품번호)·핵심 혜택(1+1·증정·단독·
  예약 없이)·장소·날짜**를 뽑아 로즈 밴드에 크게 박는다. 저장·공유를 부르는 건 '무엇인지'보다
  '얼마인지·어디서 사는지·품번이 뭔지'이기 때문이다. 값은 데이터에 확인된 것만 쓴다(추측 금지).
  밴드는 `t=0.0s` 첫 프레임부터 완전히 그려진다(0초 백지 금지 규칙과 같은 이유).
- 첫 컷(2.4초) 후킹 자막은 아이템 데이터(제목·개수·가격대·판매처·완판/2차 사실)에서만 만든다
- 마지막 컷 CTA: `팔로우 + 댓글 [{키워드}] → 구매처 링크 DM` (기본 `키티`, `dm_keyword` 반영)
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
    --template NAME    연출 템플릿 auto|split_compare|dynamic_zoom|fast_tempo|classic (기본 auto)
    --per-cut SEC      컷 길이 (템플릿 기본값: classic·split_compare·dynamic_zoom 2.4초 / fast_tempo 1.0초.
                       템플릿별 허용 범위를 벗어나면 거부 — fast_tempo 0.8~1.2초·총 6~10초, 나머지 2.2~2.5초·총 7~18초)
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

HERE = pathlib.Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import render_cards as rc  # noqa: E402  (같은 팔레트·폰트·텍스트 유틸을 그대로 쓴다)

# ---------------------------------------------------------------------------
# 호환 shim (2026-12-15 13:30 회차)
# 이 저장소의 render_cards.py 가 아직 최신 헬퍼(collect_news_module·dev_problems_for·
# load_ssot_piece)를 갖고 있지 않을 때를 위한 최소 대체 구현입니다. 렌더 동작은 그대로 두고,
# 없는 헬퍼만 채웁니다(기각 로그·SSOT 편 로딩은 쓰지 않고, 금지 용어 검사는 같은 규칙으로 수행).
# ---------------------------------------------------------------------------
if not hasattr(rc, "collect_news_module"):
    rc.collect_news_module = lambda: None
if not hasattr(rc, "load_ssot_piece"):
    def _no_ssot_piece(opts):
        raise SystemExit("[x] SSOT 편 로딩은 이 저장소의 render_cards.py 에서 지원하지 않습니다")
    rc.load_ssot_piece = _no_ssot_piece
if not hasattr(rc, "dev_problems_for"):
    _DEV_PATTERNS = [
        (r"[\w-]+\.json\b", "내부 json 파일명"), (r"\bJSON\b", "JSON"), (r"\bAPI\b", "API"),
        (r"\bDB\b", "DB"), (r"\bendpoint\b", "endpoint"), (r"\bSSOT\b", "SSOT"),
        (r"스크립트", "스크립트"), (r"\bscript\b", "script"),
    ]

    def _dev_problems_for(payload, where=""):
        found = []

        def walk(node, path):
            if isinstance(node, str):
                for pattern, label in _DEV_PATTERNS:
                    for match in re.finditer(pattern, node):
                        found.append("%s %s: %s(%s)" % (where, path, match.group(0), label))
            elif isinstance(node, dict):
                for key, value in node.items():
                    walk(value, "%s[%s]" % (path, key))
            elif isinstance(node, (list, tuple)):
                for index, value in enumerate(node):
                    walk(value, "%s[%d]" % (path, index))

        walk(payload, "")
        return found

    rc.dev_problems_for = _dev_problems_for

TZ = ZoneInfo("Asia/Seoul")

W, H = 1080, 1920          # 9:16
FPS = 30
PER_CUT = 2.4              # 컷 길이(초) — 2026-12-12 밤 확정: 2.2~2.5초(기본 2.4). 5컷 12.0초 · 6컷 14.4초
PAD = 64
RADIUS = 28

# 인스타 3:4 프로필 그리드 안전 여백 (2026-12-12 확정 · 영구 규칙)
# 9:16(1080×1920) 릴스는 프로필 그리드에서 위아래가 잘려 중앙 1080×1440(3:4)만 보인다.
# → 첫 컷(표지)의 로고·후킹 자막·상품 썸네일은 전부 y = 240 ~ 1680 안에 둔다.
# 그래서 모든 컷의 로고를 SAFE_TOP+12 에 고정한다(컷 전환 때 로고가 튀지도 않는다).
SAFE_TOP, SAFE_BOTTOM = 240, 1680
SAFE_Y_MIN, SAFE_Y_MAX = SAFE_TOP, SAFE_BOTTOM   # 240 ~ 1680
LOGO_TOP = SAFE_TOP + 12                          # 252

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

# 컷이 2.4초로 길어져 6컷이 14.4초, 7컷이 16.8초가 된다 → 상한을 18초로 둔다(6컷·7컷 모두 통과).
MIN_DURATION, MAX_DURATION = 7.0, 18.0

# ---------------------------------------------------------------------------
# 연출 템플릿 (2026-12-13 확정 · 3가지 창의적 연출 믹스)
# ---------------------------------------------------------------------------
# per_cut      : 기본 컷 길이(초)
# per_cut_range: 허용 컷 길이 범위 — 이 밖이면 렌더 거부
# duration     : 허용 총 길이 범위(초)
# push         : 첫 컷 전체 화면 푸시인 배율(정지 화면 방지)
# product_zoom : (시작 줌, 추가 줌) — 상품 컷 캔 번스
TEMPLATES = {
    "classic": {
        "label": "기본 연출",
        "per_cut": 2.4, "per_cut_range": (2.2, 2.5), "duration": (7.0, 18.0),
        "push": 0.05, "product_zoom": (1.02, 0.10),
        "desc": "느린 줌·팬 + 여유 템포(2.2~2.5초)",
    },
    "split_compare": {
        "label": "분할 비교형",
        "per_cut": 2.4, "per_cut_range": (2.2, 2.5), "duration": (7.0, 18.0),
        "push": 0.05, "product_zoom": (1.03, 0.07),
        "desc": "상하 2~3분할 — 상단 실물 컷 / 하단 가격·옵션 비교 패널",
    },
    "dynamic_zoom": {
        "label": "다이내믹 줌인 쇼케이스",
        "per_cut": 2.4, "per_cut_range": (2.2, 2.5), "duration": (7.0, 18.0),
        "push": 0.07, "product_zoom": (1.06, 0.20),
        "desc": "디테일·중앙 포커스로 부드러운 줌인·패닝(캔 번스 강화)",
    },
    "fast_tempo": {
        "label": "빠른 템포 숏폼",
        "per_cut": 1.0, "per_cut_range": (0.8, 1.2), "duration": (6.0, 10.0),
        "push": 0.09, "product_zoom": (1.04, 0.16),
        "desc": "0.8~1.2초 빠른 비트 컷으로 10초 이내 핵심 품목 훑기",
    },
}
TEMPLATE_ORDER = ("split_compare", "dynamic_zoom", "fast_tempo")
TEMPLATE_CHOICES = ("auto", "classic") + TEMPLATE_ORDER
# 후킹 칩으로 쓸 만한 '지금 봐야 하는 이유' — 우선순위 순서대로 본다
URGENT_STRONG = ("완판", "2차", "재입고", "재출시")
URGENT_WEAK = ("한정", "단독", "선착순")

# 첫 컷(0~2초) '실용 결론' 밴드 (2026-12-13 확정 · 영구 규칙)
#  가격·품번·핵심 혜택·장소·날짜만 데이터에서 뽑는다. 없는 값은 지어내지 않는다.
PRACTICAL_SIZE = 54                      # 밴드 글자 크기(한 줄 기준)
PRACTICAL_SIZE_MIN = 34
PRACTICAL_INNER_PAD = 96                 # 좌측 액센트 바 + 좌우 패딩
PRACTICAL_MAX_PARTS = 3
PRACTICAL_MIN_INK = 0.012                # 0초 프레임 로즈 글자 픽셀 최소 비율(밴드 안)
BENEFIT_TERMS = ("예약 없이", "1+1", "증정", "사은품", "단독", "리필", "무료배송",
                 "1인 1개", "선착순", "쿠폰")
GENERIC_STORES = ("여러 판매처", "여러 곳", "여러곳", "미확인", "-", "")


# ---------------------------------------------------------------------------
# 작은 유틸
# ---------------------------------------------------------------------------
def clamp(v, lo=0.0, hi=1.0):
    return max(lo, min(hi, v))


def template_key(name) -> str:
    """템플릿 이름 정규화 — 모르는 값은 classic 으로 떨어뜨린다(하위 호환)."""
    name = str(name or "").strip().lower()
    return name if name in TEMPLATES else "classic"


def template_spec(name) -> dict:
    return TEMPLATES[template_key(name)]


def resolve_template(name, item=None) -> str:
    """`--template` 해석 — auto 는 편 JSON의 `reel_template`(SSOT 배정)을 따르고 없으면 classic."""
    name = str(name or "auto").strip().lower()
    if name in ("", "auto"):
        return template_key((item or {}).get("reel_template"))
    return template_key(name)


def per_cut_limits(template) -> tuple:
    return template_spec(template)["per_cut_range"]


def duration_limits(template) -> tuple:
    return template_spec(template)["duration"]


def per_cut_ok(template, per_cut) -> bool:
    lo, hi = per_cut_limits(template)
    try:
        return lo - 1e-6 <= float(per_cut) <= hi + 1e-6
    except (TypeError, ValueError):
        return False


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


def _blob_texts(item, products):
    """실용 정보(품번·혜택·날짜)를 찾을 원문 조각들 — 아이템·상품이 가진 문자열만."""
    texts = []
    for key in ("title", "subtitle", "sale_note", "note", "badge", "store", "date_label",
                "benefit", "sku", "product_code", "venue", "place"):
        value = item.get(key)
        if isinstance(value, str) and value.strip():
            texts.append(value)
    for row in item.get("price_table") or []:
        if isinstance(row, dict):
            texts += [v for v in row.values() if isinstance(v, str) and v.strip()]
    for prod in products or []:
        if not isinstance(prod, dict):
            continue
        for key in ("name", "meta", "price", "store", "benefit", "sku", "product_code"):
            value = prod.get(key)
            if isinstance(value, str) and value.strip():
                texts.append(value)
        texts += [d for d in (prod.get("desc") or []) if isinstance(d, str) and d.strip()]
    return texts


def _min_price_text(prices):
    """상품 가격들 중 가장 싼 값을 '3,000원부터' 형태로 만든다(숫자로 읽히는 값만)."""
    best, best_value = "", None
    for price in prices:
        match = re.search(r"([\d][\d,]*)\s*원", price)
        if not match:
            continue
        try:
            value = int(match.group(1).replace(",", ""))
        except ValueError:
            continue
        if best_value is None or value < best_value:
            best, best_value = price.strip(), value
    if not best:
        return ""
    if "~" in best or "부터" in best or "각" in best:
        return best
    return "%s부터" % best


def practical_facts(item, products):
    """첫 컷에 크게 박을 '실용 결론'을 뽑는다 — 종류별 한 값만, 확인된 값만.

    반환: {"price"|"sku"|"benefit"|"date"|"place": 문구}
    """
    ct = (item.get("content_type") or "sale").strip()
    texts = _blob_texts(item, products)
    facts = {}

    # 1) 품번·상품번호 — 필드가 우선, 없으면 '품번 1035681' 처럼 원문에 적힌 표기만 쓴다
    sku = ""
    for source in [item] + [p for p in (products or []) if isinstance(p, dict)]:
        for key in ("sku", "product_code"):
            value = str(source.get(key) or "").strip()
            if value:
                sku = value
                break
        if sku:
            facts["sku"] = "%s %s" % ("품번", sku) if sku.isdigit() else sku
            break
    if "sku" not in facts:
        for text in texts:
            match = re.search(r"품번\s*([0-9]{4,})", text)
            if match:
                facts["sku"] = "품번 %s" % match.group(1)
                break
            match = re.search(r"상품\s?번호\s*([0-9]{4,})", text)
            if match:
                facts["sku"] = "상품번호 %s" % match.group(1)
                break

    # 2) 가격 — 아이템 가격이 실제 값일 때만. '이번 주말 2곳' 같은 값은 가격이 아니다
    price = (item.get("price") or "").strip()
    price_ok = price and "미확인" not in price and not (ct == "popup" and re.search(r"\d+\s*곳", price))
    if price_ok:
        facts["price"] = price
    else:
        prices = [(p.get("price") or "").strip() for p in (products or []) if isinstance(p, dict)]
        prices = [p for p in prices if p and "미확인" not in p]
        if len(prices) == 1:
            facts["price"] = prices[0]
        elif len(prices) > 1:
            cheapest = _min_price_text(prices)
            if cheapest:
                facts["price"] = cheapest

    # 3) 핵심 혜택 — 선언값 우선, 없으면 원문에 실제로 적힌 혜택 표기만
    benefit = (item.get("benefit") or "").strip()
    if not benefit:
        for prod in products or []:
            benefit = (prod.get("benefit") or "").strip()
            if benefit:
                break
    if not benefit:
        blob = " ".join(texts)
        for term in BENEFIT_TERMS:
            if term in blob:
                benefit = term
                break
    if benefit:
        facts["benefit"] = benefit

    # 4) 날짜 — 2차·재입고 날짜 우선, 없으면 종료일·출시/발매일(팝업·판매·글로벌만)
    blob = " ".join(texts)
    date_text = ""

    def _dot(value: str) -> str:
        """'12월 23'·'12/23' 같은 표기를 '12.23'으로 맞춘다."""
        match = re.match(r"(\d{1,2})\s*[./월]\s*(\d{1,2})", value.strip())
        return "%02d.%02d" % (int(match.group(1)), int(match.group(2))) if match else ""

    match = re.search(r"2차\s*(\d{1,2}\s*[./월]\s*\d{1,2})", blob)
    if match:
        date_text = "2차 %s" % _dot(match.group(1))
    if not date_text:
        match = re.search(r"(\d{1,2}\s*[./월]\s*\d{1,2})일?\s*(?:부터\s*)?(?:재입고|입고|재판매)", blob)
        if match:
            date_text = "%s 재입고" % _dot(match.group(1))
    if not date_text and ct in ("sale", "global"):
        label = (item.get("date_label") or "").strip()
        match = re.search(r"(\d{1,2}\s*[./월]\s*\d{1,2})", label)
        word = ("발매" if "발매" in label else "출시" if "출시" in label else "")
        # 날짜만 덩그러니 남면 의미가 없어서(예: '12.12 확인') 출시·발매일 때만 쓴다
        if match and word:
            date_text = "%s %s" % (_dot(match.group(1)), word)
    if not date_text:
        to = str((item.get("dday") or {}).get("to") or "").strip()
        if re.match(r"\d{4}-\d{2}-\d{2}", to):
            date_text = "%d.%d까지" % (int(to[5:7]), int(to[8:10]))
    if date_text:
        facts["date"] = date_text

    # 5) 장소 — 팝업·전시는 현장명이 결론이다
    place = (item.get("venue") or item.get("place") or "").strip()
    if not place:
        store = (item.get("store") or "").strip()
        if store not in GENERIC_STORES:
            place = re.split(r"\s*[·/]\s*", store)[0].strip()
    if place and place not in GENERIC_STORES:
        facts["place"] = place
    return facts


def build_practical_line(item, products, max_w=None, size=None, skip=()):
    """실용 결론 한 줄 — 첫 컷 밴드에 크게 들어가는 문구.

    팝업은 '장소 → 날짜 → 가격', 그 밖은 '가격 → 품번 → 혜택 → 날짜 → 장소' 순으로
    밴드 폭에 들어가는 만큼만 붙인다(최대 3개). 없으면 빈 문자열.
    skip: 이미 다른 자리(칩 등)에 쓴 사실 종류 — 같은 말을 두 번 쓰지 않는다.
    """
    facts = practical_facts(item, products)
    for kind in skip or ():
        facts.pop(kind, None)
    if not facts:
        return ""
    ct = (item.get("content_type") or "sale").strip()
    order = (("place", "date", "price", "benefit", "sku") if ct == "popup"
             else ("price", "sku", "benefit", "date", "place"))
    max_w = max_w or (W - PAD * 2 - PRACTICAL_INNER_PAD)
    size = size or PRACTICAL_SIZE
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    chosen = []
    for kind in order:
        text = facts.get(kind)
        if not text:
            continue
        trial = " · ".join(chosen + [text])
        if chosen and rc.text_width(probe, trial, size, 900) > max_w:
            continue
        chosen.append(text)
        if len(chosen) >= PRACTICAL_MAX_PARTS:
            break
    return " · ".join(chosen)


def build_hook(item, products, total_count=None):
    """첫 컷 후킹 자막 — 아이템 데이터만으로 조립한다.

    우선순위: 아이템의 `reel_hook`(손으로 다듬은 문구) > 자동 생성.
    자동 생성은 제목·상품 개수·가격대·판매처·완판/2차 사실만 쓴다.
    개수는 '이 편 전체 상품 수'(total_count)를 쓴다 — 컷은 대표 3~4개만 보여 주기 때문.
    제목과 별개로 `practical`(가격·품번·혜택·장소·날짜)을 붙인다 — 0~2초 실용 결론 밴드.
    """
    n = total_count or len(products)
    ct = (item.get("content_type") or "sale").strip()
    # 영역별 명사·단위 — 팩의 count_unit(종/곳)이 있으면 그 단위를 존중한다
    default_unit = "곳" if ct == "popup" else ("건" if ct == "fandom" else "종")
    raw_unit = (item.get("count_unit") or "").strip()
    unit = raw_unit if raw_unit in ("종", "곳", "건") else default_unit
    # 편(SSOT 다각도)이 정한 명사를 우선한다 — 밈·콜라보·새 키티도 '신상'으로 뭉개지 않게.
    noun = (item.get("hook_noun") or "").strip() or (
        "팝업" if unit == "곳" else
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

    # 0~2초 실용 결론 밴드 — 부제·칩보다 먼저 정해서, 같은 값을 두 번 쓰지 않는다
    chips = []
    badge = (item.get("badge") or "").strip()
    if badge:
        chips.append(badge)
    fact = urgency_fact(products)
    if fact:
        chips.append(fact)

    # 편이 고른 '밴드에서 뺄 사실'(예: 구매처 편은 가격 대신 일정·장소) + 칩 중복 제거
    skip = tuple(str(x) for x in (item.get("practical_skip") or []) if str(x).strip())
    benefit = practical_facts(item, products).get("benefit")
    if benefit and any(benefit in chip for chip in chips):
        skip = tuple(set(skip) | {"benefit"})   # 칩이 이미 말한 혜택은 밴드에서 빼서 한 번만 쓴다
    practical = build_practical_line(item, products, skip=skip)

    sub = (item.get("reel_hook_sub") or "").strip()
    if not sub:
        bits = []
        price = (item.get("price") or "").strip()
        # '가격 미확인'·'이번 주말 2곳'처럼 가격이 아닌 값은 부제에서 뺀다
        price_is_real = price and "미확인" not in price and not (ct == "popup" and re.search(r"\d+\s*곳", price))
        # 이미 실용 결론 밴드에 크게 박은 가격은 부제에서 빼서 두 번 쓰지 않는다
        if price_is_real and price not in practical:
            bits.append(price)
        # 판매처가 아니라 X 핸들(@...)로 채워진 편은 판매처 줄에서 제외한다
        stores = [x for x in product_stores(products) if "@" not in x and not x.startswith("X ")]
        if stores:
            if len(stores) <= 3:
                bits.append(" · ".join(stores))
            else:
                bits.append("%s 외 %d곳" % (" · ".join(stores[:3]), len(stores) - 3))
        sub = " · ".join(bits)

    # 부제가 이미 판매처를 나열했다면 밴드에서 장소를 또 쓰지 않는다(같은 말 두 번 금지).
    # 단 팝업은 '어디서 여는가'가 결론이라 장소를 계속 보여 준다.
    store_name = (item.get("store") or "").strip()
    if (practical and ct != "popup" and store_name
            and store_name not in GENERIC_STORES and store_name in (sub or "")):
        alt = build_practical_line(item, products, skip=tuple(set(skip) | {"place"}))
        if alt:
            practical = alt

    return {"main": main, "sub": sub, "chips": chips, "practical": practical}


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


def push_in(img: Image.Image, scale: float) -> Image.Image:
    """완성된 프레임을 중앙 기준으로 살짝 밀어 넣는다(전체 화면 캔 번스).

    자막·로고까지 같이 움직여서, 사진이 하얀 상품컷이어도 첫 컷이 정지 화면으로 보이지 않는다.
    t=0 에서는 scale=1.0 이므로 표지 구도는 그대로다(안전 여백 135/240 안에서만 움직인다).
    """
    if scale <= 1.0005:
        return img
    w, h = img.size
    nw, nh = int(round(w * scale)), int(round(h * scale))
    big = img.resize((nw, nh), Image.LANCZOS)
    left, top = (nw - w) // 2, (nh - h) // 2
    return big.crop((left, top, left + w, top + h))


def draw_logo(d, handle: str, brand: str, accent=INK):
    """좌측 상단 로고. 우측 상단은 일부러 비운다(릴스 UI·아이콘 충돌 방지).

    2026-12-12: 프로필 그리드 3:4 크롭에서 위아래 240px씩 잘리므로 로고도 안전 영역
    (y = 240~1680) 안인 LOGO_TOP(252)에 고정한다. 모든 컷이 같은 좌표를 쓴다.
    """
    d.ellipse([PAD - 2, LOGO_TOP, PAD + 12, LOGO_TOP + 14], fill=accent)
    d.text((PAD + 26, LOGO_TOP + 7), handle, font=rc.get_fonts().get(28, 800), fill=INK, anchor="lm")
    if brand:
        d.text((PAD + 26, LOGO_TOP + 42), brand, font=rc.get_fonts().get(19, 600), fill=MUTED, anchor="lm")


def draw_progress(d, progress: float, accent):
    d.rectangle([0, 0, W, 8], fill=rgba((30, 20, 25), 0.06))
    d.rectangle([0, 0, max(4, int(W * clamp(progress))), 8], fill=accent)


# ---------------------------------------------------------------------------
# 컷 1 — 후킹
# ---------------------------------------------------------------------------
HOOK_GRID_TOP_MIN, HOOK_GRID_BOTTOM = 560, 1500


def split_hook_layout(n: int, top: int, bottom: int, gap: int = 16):
    """분할 비교형 후킹 — 상단 실물 컷 2~3분할 + 하단 가격·옵션 비교 패널.

    반환: (사진 칸 목록, 비교 패널 사각형, 패널 행 수)
    """
    full_w = W - PAD * 2
    rows = max(1, min(n, 3))
    panel_h = 60 + rows * 92                     # 제목 줄 + 상품 행
    area_h = max(240, bottom - top - panel_h - gap)
    cols = 1 if n <= 1 else (2 if n == 2 else 3)
    tile_w = (full_w - gap * (cols - 1)) // cols
    boxes = []
    for i in range(min(max(n, 1), cols)):
        x1 = PAD + i * (tile_w + gap)
        boxes.append((x1, top, x1 + tile_w, top + area_h))
    panel_top = top + area_h + gap
    return boxes, (PAD, panel_top, W - PAD, bottom), rows


def split_rows_for(prod) -> list:
    """분할 비교 패널의 행 — 확인된 값만 (라벨, 값)으로 만든다(추측 금지)."""
    rows = []
    price = (prod.get("price") or "").strip()
    store = (prod.get("store") or "").strip()
    meta = (prod.get("meta") or "").strip()
    if price:
        rows.append(("가격", price))
    if store and "@" not in store and not store.startswith("X "):
        rows.append(("판매처", store))
    if meta:
        rows.append(("옵션·혜택", meta))
    for line in prod.get("desc") or []:
        if isinstance(line, str) and line.strip():
            rows.append(("구성", line.strip()))
            break
    return rows[:4]


def hook_boxes(n: int, top: int, bottom: int, gap: int = 18):
    """후킹 컷 상품 사진 그리드(2×2 기본, 5개 이상이면 3열)."""
    full_w = W - PAD * 2
    height = bottom - top
    if n <= 1:
        return [(PAD, top, W - PAD, bottom)]
    if n == 2:
        col_w = (full_w - gap) // 2
        return [(PAD, top, PAD + col_w, bottom), (PAD + col_w + gap, top, W - PAD, bottom)]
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
    """후킹 자막(제목 + 부제)이 차지하는 높이를 미리 재서 사진 그리드 시작점을 정한다."""
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    lines, size = rc.fit_multiline(probe, hook["main"], max_w, 2, 92, 56, 900)
    h_main = len(lines) * size * 1.16
    h_sub = 0
    if hook["sub"]:
        s_lines, s_size = rc.fit_multiline(probe, hook["sub"], max_w, 2, 32, 23, 500)
        h_sub = 16 + len(s_lines) * s_size * 1.36
    return lines, size, h_main + h_sub


def practical_metrics(hook, max_w=None):
    """실용 결론 밴드의 줄·글자 크기·높이(그리기와 검증이 같은 값을 쓴다)."""
    line = (hook or {}).get("practical") or ""
    if not line:
        return None
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    max_w = (max_w or (W - PAD * 2 - PRACTICAL_INNER_PAD)) - 20
    lines, size = rc.fit_multiline(probe, line, max_w, 2, PRACTICAL_SIZE, PRACTICAL_SIZE_MIN, 900)
    height = 24 + len(lines) * size * 1.18 + 24
    return {"line": line, "lines": lines, "size": size, "height": int(round(height))}


def hook_layout(hook):
    """후킹 컷의 세로 좌표 — 씬 그리기와 사진 준비(prepare_cuts)가 같은 값을 쓴다.

    로고(252) → 칩 → 자막 → **실용 결론 밴드** → 사진 그리드 순으로 내려가고,
    전부 y = 240~1680 안에 둔다.
    """
    chips_h = 56 * min(len(hook["chips"]), 2)
    text_top = LOGO_TOP + 84 + chips_h + 22
    _lines, _size, text_h = hook_text_metrics(hook, W - PAD * 2)
    band = practical_metrics(hook)
    band_gap = 26 if band else 0
    band_h = band["height"] if band else 0
    needed = text_top + text_h + band_gap + band_h + 46
    band_bottom = text_top + text_h + band_gap + band_h
    grid_top = int(min(max(needed, HOOK_GRID_TOP_MIN), HOOK_GRID_BOTTOM - 2 * 230))
    if band:
        # 밴드를 사진이 덮지 않도록 최소 간격을 보장한다(사진 칸이 조금 작아지는 편이 낫다).
        grid_top = max(grid_top, int(band_bottom + 24))
    return text_top, grid_top


def practical_box(hook):
    """실용 결론 밴드의 사각형 — 0초 프레임 검증이 같은 좌표를 쓴다."""
    band = practical_metrics(hook)
    if not band:
        return None, None
    text_top, _grid_top = hook_layout(hook)
    _lines, _size, text_h = hook_text_metrics(hook, W - PAD * 2)
    top = text_top + text_h + 26
    return (PAD, int(top), W - PAD, int(top + band["height"])), band


def draw_split_panel(img, box, title, rows, accent, alpha: float = 1.0):
    """분할 비교형 하단 패널 — 제목 1줄 + (라벨, 값) 행. 알파 1이면 0초 프레임에도 그대로 보인다."""
    if not box or not rows:
        return img
    x1, y1, x2, y2 = [int(v) for v in box]

    def paint(d2):
        d2.rounded_rectangle([x1, y1, x2, y2], radius=24, fill=rgba(accent, 0.06),
                             outline=rgba(accent, 0.26), width=2)
        y = y1 + 16
        if title:
            d2.rounded_rectangle([x1 + 22, y + 8, x1 + 28, y + 40], radius=3, fill=accent)
            d2.text((x1 + 40, y + 4), rc.ellipsize(d2, title, x2 - x1 - 80, 30, 800),
                    font=rc.get_fonts().get(30, 800), fill=INK, anchor="la")
            y += 60
        step = max(60, (y2 - y - 16) // max(1, len(rows)))
        for label, value in rows:
            d2.text((x1 + 26, y), label, font=rc.get_fonts().get(24, 700), fill=MUTED, anchor="la")
            d2.text((x1 + 190, y - 4), rc.ellipsize(d2, value, x2 - x1 - 230, 31, 800),
                    font=rc.get_fonts().get(31, 800), fill=accent, anchor="la")
            y += step

    return with_alpha(img, alpha, paint)


def scene_hook(img, cut, u, opts, accent):
    d = ImageDraw.Draw(img, "RGBA")
    hook = cut["hook"]
    draw_logo(d, opts.handle, opts.brand, accent)

    # 로고 블록(252~294) 아래에서 시작 — y = 240~1680 안전영역 안쪽이다.
    y = LOGO_TOP + 84
    for i, chip in enumerate(hook["chips"][:2]):
        rc.pill(d, chip, PAD, y, size=23, weight=800,
                fill=accent if i == 1 else rgba(accent, 0.09),
                stroke=None if i == 1 else rgba(accent, 0.45),
                color=WHITE if i == 1 else accent, pad_y=11)
        y += 56

    max_w = W - PAD * 2
    text_top, grid_top = hook_layout(hook)

    # 2026-12-12: t=0 첫 프레임이 곱 인스타 프로필 그리드 썸네일이다.
    # 페이드인으로 시작하면 썸네일이 백지가 되므로 후킹 컷은 처음부터 완전히 그린다(알파 1).
    # 움직임은 자막 페이드 대신 상품 사진 캔 번스(느린 줌)로 만든다.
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

    # 2026-12-13: 0~2초 실용 결론 밴드 — 가격·품번·혜택·장소·날짜를 크게 박는다.
    # t=0 첫 프레임부터 알파 1로 그려지므로 프로필 그리드 썸네일에도 그대로 보인다.
    band_box, band = practical_box(hook)
    if band_box:
        x1, y1, x2, y2 = band_box

        def paint_facts(d2):
            d2.rounded_rectangle([x1, y1, x2, y2], radius=24, fill=rgba(accent, 0.10),
                                 outline=rgba(accent, 0.42), width=2)
            d2.rounded_rectangle([x1 + 18, y1 + 20, x1 + 26, y2 - 20], radius=4, fill=accent)
            rc.draw_lines(d2, band["lines"], x1 + 42, y1 + 24, band["size"] * 1.18,
                          accent, band["size"], 900, "left")

        img = with_alpha(img, 1.0, paint_facts)

    # 상품 사진 — 템플릿별 연출
    #  classic     : 타일이 또렷하게 박혀 있고 컷 내내 천천히 당겨지며 아래로 흐른다
    #  split_compare: 상단 실물 컷 2~3분할 + 하단 가격·옵션 비교 패널
    #  dynamic_zoom: 타일마다 줌인/줌아웃을 번갈아 주며 초점을 옮긴다(캔 번스 강화)
    #  fast_tempo  : 짧은 컷 안에서도 이동이 보이게 더 빠르게 당긴다
    tpl = cut.get("template") or "classic"
    if tpl == "split_compare":
        boxes = cut.get("split_boxes") or hook_boxes(len(cut["photos"]), grid_top, HOOK_GRID_BOTTOM)
        for i, (prep, box) in enumerate(zip(cut["photos"], boxes)):
            t = smooth((u - i * 0.05) / 0.60)
            zoom = 1.04 + 0.06 * t
            crop = prep.crop(zoom, 0.5, 0.42 + 0.04 * t)
            img.paste(crop, (int(box[0]), int(box[1])), rounded_mask(crop.size, 22))
            ImageDraw.Draw(img, "RGBA").rounded_rectangle(
                (box[0], box[1], box[2], box[3]), radius=22, outline=rgba(accent, 0.26), width=2)
        img = draw_split_panel(img, cut.get("split_panel"), cut.get("split_title") or "",
                               cut.get("split_rows") or [], accent, 1.0)
    else:
        boxes = hook_boxes(len(cut["photos"]), grid_top, HOOK_GRID_BOTTOM)
        for i, (prep, box, _prod) in enumerate(zip(cut["photos"], boxes, cut["products"])):
            if tpl == "dynamic_zoom":
                t = smooth(u / 0.92)
                zoom = 1.10 + (0.16 * t if i % 2 == 0 else 0.16 * (1 - t))
                crop = prep.crop(zoom, 0.5 + (0.06 if i % 2 else -0.06) * t, 0.40 + 0.10 * (t if i % 2 == 0 else 1 - t))
            elif tpl == "fast_tempo":
                t = smooth(u)
                zoom = 1.05 + 0.13 * t
                crop = prep.crop(zoom, 0.5, 0.34 + 0.22 * t)
            else:
                t = smooth((u - i * 0.04) / 0.62)
                zoom = 1.03 + 0.07 * t
                crop = prep.crop(zoom, 0.5, 0.32 + 0.36 * t)
            slot = (box[0], box[1], box[2], box[3])
            img.paste(crop, (int(box[0]), int(box[1])), rounded_mask(crop.size, 22))
            ImageDraw.Draw(img, "RGBA").rounded_rectangle(slot, radius=22, outline=rgba(accent, 0.26), width=2)

    if getattr(opts, "hub_badge", False):
        # 2026-12-18 04:00 규칙 ④ — 첫 화면에 채널 주소(todaykitty.kr)를 박아 둔다.
        # 자막·로고와 같은 정지 레이어라 확대되지 않는다(0초 프레임부터 알파 1).
        def paint_hub(d2):
            label = "%s · 매일 키티 신상" % opts.hub_label
            f = rc.get_fonts().get(24, 800)
            tw = d2.textlength(label, font=f)
            x2 = W - PAD
            x1 = x2 - tw - 44
            y = 1510
            d2.rounded_rectangle([x1, y, x2, y + 52], radius=26, fill=rgba(accent, 0.10),
                                 outline=rgba(accent, 0.52), width=2)
            d2.text(((x1 + x2) / 2, y + 27), label, font=f, fill=accent, anchor="mm")

        img = with_alpha(img, 1.0, paint_hub)

    if opts.date_label:
        ImageDraw.Draw(img, "RGBA").text(
            (PAD, min(1552, SAFE_Y_MAX - 120)), opts.date_label,
            font=rc.get_fonts().get(21, 500), fill=MUTED, anchor="lm")
    return img


# ---------------------------------------------------------------------------
# 컷 2..N — 대표 상품
# ---------------------------------------------------------------------------
PRODUCT_BOX = (PAD, LOGO_TOP + 108, W - PAD, 1206)
# 분할 비교형 상품 컷: 상단 사진 + 하단 가격·옵션 패널 (2026-12-13)
SPLIT_PRODUCT_BOX = (PAD, LOGO_TOP + 108, W - PAD, 1016)
SPLIT_PANEL_BOX = (PAD, 1036, W - PAD, 1568)


def scene_product(img, cut, u, opts, accent):
    d = ImageDraw.Draw(img, "RGBA")
    prod = cut["product"]
    idx, total = cut["index"], cut["total"]
    tpl = cut.get("template") or "classic"
    draw_logo(d, opts.handle, opts.brand, accent)

    if tpl == "split_compare":
        # 상단 실물 컷 (천천히 당김) — 정지 화면이 아니게 캔 번스는 그대로 둔다
        box = SPLIT_PRODUCT_BOX
        zoom = 1.03 + 0.06 * smooth(u)
        crop = cut["prep"].crop(zoom, 0.5, 0.40 + 0.05 * smooth(u))
        paste_photo(img, crop, box, accent, cut["mask"])
        d = ImageDraw.Draw(img, "RGBA")
        no_txt = "%02d / %02d" % (idx, total)
        f = rc.get_fonts().get(21, 800)
        tw = d.textlength(no_txt, font=f)
        d.rounded_rectangle([box[0] + 22, box[3] - 74, box[0] + 46 + tw, box[3] - 24],
                            radius=25, fill=(255, 255, 255, 232))
        d.text((box[0] + 34, box[3] - 49), no_txt, font=f, fill=INK, anchor="lm")

        # 하단 비교 패널: 상품명 + 가격·판매처·옵션 행 (사진 영역과 겹치지 않는다)
        a = smooth((u - 0.03) / 0.14)
        rise = int((1 - a) * 20)

        def paint_split(d2):
            x1, y1, x2, y2 = SPLIT_PANEL_BOX
            d2.rounded_rectangle([x1, y1 + rise, x2, y2], radius=26, fill=rgba(accent, 0.05),
                                 outline=rgba(accent, 0.22), width=2)
            lines, size = rc.fit_multiline(d2, prod.get("name") or "", x2 - x1 - 56, 2, 46, 32, 900)
            y = rc.draw_lines(d2, lines, x1 + 28, y1 + 20 + rise, size * 1.14, INK, size, 900, "left")
            rows = split_rows_for(prod)[:3]
            y += 12
            for label, value in rows:
                d2.text((x1 + 28, y), label, font=rc.get_fonts().get(24, 700), fill=MUTED, anchor="la")
                big = label == "가격"
                d2.text((x1 + 190, y - (4 if big else 0)),
                        rc.ellipsize(d2, value, x2 - x1 - 230, 34 if big else 30, 900 if big else 700),
                        font=rc.get_fonts().get(34 if big else 30, 900 if big else 700),
                        fill=accent if big else SUB, anchor="la")
                y += 62

        return with_alpha(img, a, paint_split)

    # 사진: 캔 번스(살짝 당겨지며 위로 흐른다) — 매 프레임이 실제로 다르다
    start_zoom, extra = template_spec(tpl)["product_zoom"]
    if tpl == "dynamic_zoom":
        # 디테일·중앙 포커스로 부드럽게 밀고 들어간다(좌상→중앙 패닝)
        t = smooth(u)
        zoom = start_zoom + extra * t
        crop = cut["prep"].crop(zoom, 0.44 + 0.12 * t, 0.34 + 0.16 * t)
    elif tpl == "fast_tempo":
        zoom = start_zoom + extra * smooth(u)
        crop = cut["prep"].crop(zoom, 0.5, 0.36 + 0.14 * smooth(u))
    else:
        zoom = start_zoom + extra * smooth(u * 0.92)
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
    draw_logo(d, opts.handle, opts.brand, accent)

    kw = cut["keyword"]
    a = smooth(u / 0.22)
    rise = int((1 - a) * 34)
    pulse = 1.0 + 0.04 * smooth(min(1.0, u / 0.7))

    def paint(d2):
        y = 556 + rise
        d2.text((W / 2, y), "매장 가기 전에", font=rc.get_fonts().get(30, 700), fill=MUTED, anchor="mm")
        y += 100
        d2.text((W / 2, y), "저장 + 팔로우", font=rc.get_fonts().get(82, 900), fill=INK, anchor="mm",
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
    tpl = template_key(getattr(opts, "template", "classic"))

    hook = build_hook(item, products, total_count=len(all_products))
    icon = item.get("icon") or "🎀"
    _text_top, grid_top = hook_layout(hook)
    split_boxes = split_panel = split_rows = None
    split_title = ""
    if tpl == "split_compare":
        split_boxes, split_panel, _rows = split_hook_layout(len(products), grid_top, HOOK_GRID_BOTTOM)
        split_rows = [row for prod in products[:3] for row in split_rows_for(prod)[:1]]
        split_title = "가격·옵션 한눈에" if any(r[0] == "가격" for r in split_rows) else "상품 정보"
        if not split_rows:
            split_rows = [((p.get("name") or "")[:26], (p.get("store") or "")) for p in products[:3]]
    box_list = split_boxes or hook_boxes(len(products), grid_top, HOOK_GRID_BOTTOM)
    zmax = {"split_compare": 1.12, "dynamic_zoom": 1.32, "fast_tempo": 1.22}.get(tpl, 1.12)
    photos = []
    for prod, box in zip(products, box_list):
        photo = rc.load_photo(state, prod.get("image"))
        if photo is not None:
            # 후킹 타일은 좁아서 가로 그래픽(카드 안내물)은 맞춤, 상품 사진은 채움
            # 편 JSON 이 fit: contain 을 지정한 상품은 후킹 타일에서도 잘라내지 않는다
            # (제품이 잘려 보이면 첫 화면에서 무엇인지 읽히지 않는다 — 2026-12-18 04:00 검수 규칙)
            force_contain = str(prod.get("fit") or "").strip().lower() == "contain"
            photos.append(PhotoPrep(photo, box, zmax=zmax,
                                    contain=want_contain(photo, box, wide=1.30, tall=0.58) or force_contain))
        else:
            photos.append(PhotoPrep(placeholder_tile((960, 860), prod.get("name") or "", icon),
                                    box, zmax=zmax, contain=False))
    cuts.append({"kind": "hook", "hook": hook, "photos": photos, "products": products,
                 "template": tpl, "split_boxes": split_boxes, "split_panel": split_panel,
                 "split_rows": split_rows, "split_title": split_title})

    box = SPLIT_PRODUCT_BOX if tpl == "split_compare" else PRODUCT_BOX
    mask = rounded_mask((box[2] - box[0], box[3] - box[1]), RADIUS)
    pzmax = {"split_compare": 1.12, "dynamic_zoom": 1.30, "fast_tempo": 1.22}.get(tpl, 1.14)
    total = len(products)
    for i, prod in enumerate(products, 1):
        photo = rc.load_photo(state, prod.get("image"))
        if photo is None:
            # 사진이 없으면 안전 폴백: 브랜드 톤 카드 + 상품명(카드 렌더러와 같은 처리)
            fallback = placeholder_tile((box[2] - box[0], box[3] - box[1]),
                                        prod.get("name") or "", icon)
            prep = PhotoPrep(fallback, box, zmax=1.06, contain=False)
        else:
            # 편이 fit: contain 을 지정한 상품(흰 배경 제품컷 등)은 상품 컷에서도 잘라내지 않는다
            force_contain = str(prod.get("fit") or "").strip().lower() == "contain"
            prep = PhotoPrep(photo, box, zmax=pzmax, contain=want_contain(photo, box) or force_contain)
        cuts.append({"kind": "product", "product": prod, "prep": prep, "mask": mask,
                     "index": i, "total": total, "template": tpl})

    cuts.append({"kind": "cta", "keyword": opts.keyword, "template": tpl,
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
        if key == "hook":
            # 첫 컷은 0초 백지 금지 규칙 때문에 자막·사진 페이드를 쓰지 않는다.
            # 대신 배경 글로우가 천천히 흘러 화면이 살아 움직이게 한다(첫 프레임은 그대로 선명).
            cache["hook"] = make_bg(accent, glow=(0.90, -0.02), strength=0.18, radius=1150)
            cache["hook2"] = make_bg(accent, glow=(0.70, 0.14), strength=0.24, radius=1000)
            return cache["hook"]
        base = make_bg(accent, glow=(0.92, -0.04), strength=0.18, radius=1150)
        if key == "product":
            # 분할 비교형은 사진 칸이 위로 줄어든다 → 그림자도 그 칸에 맞춰 굽는다
            box = SPLIT_PRODUCT_BOX if (cut.get("template") == "split_compare") else PRODUCT_BOX
            base = bake_shadow(base, box)
        cache[key] = base
    return cache[key]


# ---------------------------------------------------------------------------
# 프레임 → MP4
# ---------------------------------------------------------------------------
def render_frames(cuts, per_cut, opts, accent, frames_dir: pathlib.Path):
    frames_dir.mkdir(parents=True, exist_ok=True)
    total_dur = len(cuts) * per_cut
    total_frames = int(round(total_dur * FPS))
    base_cache = {}
    white = Image.new("RGB", (W, H), WHITE)

    for f in range(total_frames):
        t = f / FPS
        ci = min(int(t / per_cut), len(cuts) - 1)
        u = clamp((t - ci * per_cut) / per_cut)
        cut = cuts[ci]
        img = cut_base(cut, accent, base_cache).copy()
        if cut["kind"] == "cta":
            img = Image.blend(img, base_cache["cta2"], smooth(u))
        elif cut["kind"] == "hook":
            img = Image.blend(img, base_cache["hook2"], smooth(u))

        img = SCENES[cut["kind"]](img, cut, u, opts, accent)
        if cut["kind"] == "hook" and not getattr(opts, "static_overlays", False):
            # 첫 컷은 페이드를 못 쓰므로 전체 화면을 천천히 밀어 넣어 움직임을 만든다.
            # --static-overlays: 확대는 사진 레이어에만(자막·로고·하단 표시 고정) — 2026-12-18 04:00 규칙 ③
            push = template_spec(cut.get("template"))["push"]
            img = push_in(img, 1.0 + push * smooth(u / 0.85))

        d = ImageDraw.Draw(img, "RGBA")
        draw_progress(d, (f + 1) / total_frames, accent)

        # 컷 전환: 2프레임 화이트 플래시(하드컷이 튀지 않게)
        local = f - int(round(ci * per_cut * FPS))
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


def frame_luma_trace(path: pathlib.Path, box: int = 32) -> list[float]:
    """영상 전체를 32×32 회색으로 디코드해 **프레임별 평균 휘도** 배열을 얻는다(가벼운 1회 디코드).

    box 를 너무 짜게(8×8) 잡으면 흰 배경 장면에서 플래시 차이가 몰혀 버려서 32×32 로 둔다.
    """
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path),
                          "-vf", "scale=%d:%d:flags=area" % (box, box),
                          "-pix_fmt", "gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    n = box * box
    return [sum(raw[i:i + n]) / n for i in range(0, len(raw) - n + 1, n)]


def verify_cut_timing(path: pathlib.Path, cuts: int, per_cut: float, dur: float) -> dict:
    """컷이 정해진 간격(per_cut)마다 실제로 바뀌는지 영상에서 직접 확인한다.

    이 렌더러는 컷이 바뀌는 첫 2프레임에 화이트 플래시(45%→16%)를 넣는다.
    그래서 프레임별 평균 휘도를 뜼어 보면 경계 프레임만 직후 프레임보다 밝게 띄어 있다 → **컷 위치를 프레임 단위로 증명**한다.
    (플래시는 컷의 첫 프레임을 획색으로 밀기 때문에, 같은 컷의 이후 프레임보다 반드시 밝다)
    기대 경계 `i × per_cut` 프레임에서 플래시가 없으면 컷 길이가 밀렸거나 늘어진 것이다.
    """
    out = {"per_cut": round(per_cut, 3), "cuts": cuts, "fps": FPS, "boundaries": [], "ok": True}
    if cuts < 2 or per_cut <= 0:
        return out
    trace = frame_luma_trace(path)
    out["frames"] = len(trace)
    expected_frames = int(round(cuts * per_cut * FPS))
    if abs(len(trace) - expected_frames) > 2:
        out["ok"] = False
        out["problems"] = ["프레임 수 %d (기대 %d)" % (len(trace), expected_frames)]

    def med(vals):
        vals = sorted(vals)
        return vals[len(vals) // 2] if vals else 0.0

    marks = []
    for i in range(1, cuts):
        f = int(round(i * per_cut * FPS))
        if f >= len(trace):
            marks.append({"at": round(i * per_cut, 2), "frame": f, "flash": None})
            continue
        before = med(trace[max(0, f - 12):f])          # 경계 0.4초 전(참고용)
        after = med(trace[f + 4:f + 16])               # 플래시가 빠진 뒤(0.13~0.53초 후)
        flash = trace[f]
        marks.append({"at": round(i * per_cut, 2), "frame": f, "flash": round(flash, 1),
                      "before": round(before, 1), "up": round(flash - before, 1),
                      "down": round(flash - after, 1)})
    out["boundaries"] = marks
    # 판정은 '같은 컷의 이후 프레임보다 플래시가 밝은가'(down)만 본다.
    # 앞 컷의 밝기(up)는 장면에 따라 다르므로 참고값으로만 남긴다.
    bad_marks = [m for m in marks if m.get("flash") is None or m["down"] < 2.5]
    if bad_marks:
        out["ok"] = False
        out["weak"] = bad_marks
    return out


def practical_band_ink(still_path, hook) -> dict:
    """0초 프레임에 실용 결론 밴드가 실제로 그려졌는지 픽셀로 확인한다.

    밴드 안의 강한 로즈(#E6004C) 글자 픽셀 비율을 잰다. 글자가 빠졌거나 배경과 섞이면
    비율이 급격히 떨어지므로, '문구가 있다'가 아니라 '화면에 보인다'를 증거로 남긴다.
    """
    band_box, band = practical_box(hook)
    if not band_box:
        return {"practical": None, "accent_ratio": 0.0, "ok": True}
    x1, y1, x2, y2 = band_box
    with Image.open(still_path) as shot:
        crop = shot.convert("RGB").crop((x1 + 34, y1 + 10, x2 - 10, y2 - 10))
    pixels = list(crop.getdata())
    if not pixels:
        return {"practical": band["line"], "accent_ratio": 0.0, "ok": False,
                "size": band["size"], "box": list(band_box)}
    accent = sum(1 for r, g, b in pixels if r >= 170 and g <= 110 and b <= 150)
    ratio = accent / float(len(pixels))
    return {"practical": band["line"], "size": band["size"], "lines": len(band["lines"]),
            "box": list(band_box), "accent_ratio": round(ratio, 4),
            "ok": ratio >= PRACTICAL_MIN_INK}


def verify_video(path: pathlib.Path, check_dir: pathlib.Path | None = None,
                 cuts: int | None = None, per_cut: float | None = None, hook=None,
                 template=None):
    """규격·스트림·모션을 실제 파일에서 검사한다(보고서에 그대로 쓰는 수치).

    컷 길이·총 길이 기준은 템플릿이 정한다(`TEMPLATES`) — fast_tempo 만 0.8~1.2초·총 6~10초.
    """
    path = pathlib.Path(path)
    report = {"file": str(path), "ok": True, "problems": []}
    if not path.exists():
        return {"file": str(path), "ok": False, "problems": ["파일 없음"]}
    tpl = template_key(template)
    dur_min, dur_max = duration_limits(tpl)
    cut_min, cut_max = per_cut_limits(tpl)
    report["template"] = tpl
    report["template_label"] = template_spec(tpl)["label"]
    report["cut_rule"] = "%g~%g초 · 총 %g~%g초" % (cut_min, cut_max, dur_min, dur_max)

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
    if not (dur_min <= dur <= dur_max):
        bad("길이 %.2f초 (기대 %g~%g초 · %s)" % (dur, dur_min, dur_max, tpl))
    if per_cut is not None and not per_cut_ok(tpl, per_cut):
        bad("컷 길이 %g초가 %s 허용 범위(%g~%g초) 밖" % (
            per_cut, tpl, cut_min, cut_max))

    if check_dir is None:
        check_dir = path.parent / (path.stem + "-check")
    check_dir.mkdir(parents=True, exist_ok=True)
    # 0초 프레임을 반드시 포함한다 — 이 프레임이 곱 인스타 프로필 그리드 썸네일이기 때문이다.
    marks = [0.0, 0.5, max(1.6, dur * 0.45), dur - 0.35]
    stills = [str(still(path, min(t, max(0.0, dur - 0.05)),
                        check_dir / ("frame-%d-%.1fs.jpg" % (i, t))))
              for i, t in enumerate(marks, 1)]
    report["stills"] = stills

    # 0초 백지 금지 검사 — 첫 프레임 평균 휘도와 '잉크'(어두운 화소) 비율.
    # 페이드인으로 시작하면 휘도가 250에 붙고 잉크가 1% 미만으로 떨어진다.
    with Image.open(stills[0]) as first_im:
        gray = first_im.convert("L")
        hist = gray.histogram()
        total = gray.size[0] * gray.size[1]
        mean = ImageStat.Stat(gray).mean[0]
        ink = sum(hist[:200]) / total
    report["first_frame"] = {"file": pathlib.Path(stills[0]).name,
                            "mean": round(mean, 2), "ink_ratio": round(ink, 4)}
    if mean > 248 or ink < 0.02:
        bad("0초 첫 프레임이 백지에 가깝습니다(휘도 %.1f · 잉크 %.2f%%) — 페이드인 제거 필요"
            % (mean, ink * 100))

    # 커버 이미지(인스타 업로드 시 지정용) 존재·품질 검사
    cover = path.parent / (path.stem + "-cover.jpg")
    report["cover"] = str(cover) if cover.exists() else None
    if not cover.exists():
        bad("커버 이미지 없음(%s)" % cover.name)
    else:
        with Image.open(cover) as cover_im:
            report["cover_size"] = list(cover_im.size)
            if tuple(cover_im.size) != (W, H):
                bad("커버 이미지 해상도 %s (기대 %dx%d)" % (cover_im.size, W, H))
            cgray = cover_im.convert("L")
            chist = cgray.histogram()
            ctotal = cgray.size[0] * cgray.size[1]
            cmean = ImageStat.Stat(cgray).mean[0]
            cink = sum(chist[:200]) / ctotal
        report["cover_stats"] = {"mean": round(cmean, 2), "ink_ratio": round(cink, 4)}
        if cmean > 248 or cink < 0.02:
            bad("커버 이미지가 백지에 가깝습니다(휘도 %.1f · 잉크 %.2f%%)" % (cmean, cink * 100))

    # 0~2초 실용 결론 밴드 검증 (2026-12-13 규칙) — 0초 프레임에 가격·품번·혜택이 보여야 한다.
    band_hook = hook
    if band_hook is None:
        side = path.with_suffix(".json")
        if side.exists():
            try:
                band_hook = (json.loads(side.read_text(encoding="utf-8")) or {}).get("hook")
            except Exception:  # noqa: BLE001
                band_hook = None
    band_report = practical_band_ink(stills[0], band_hook or {})
    report["first_frame"]["practical"] = band_report
    if band_report.get("practical") and not band_report["ok"]:
        bad("0초 프레임 실용 결론 밴드가 보이지 않습니다(%s · 글자 %s · 로즈 비율 %.2f%%) — 밴드 배치 실패"
            % (band_report.get("practical"), band_report.get("size"),
               (band_report.get("accent_ratio") or 0) * 100))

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

    # 컷 간격 검증: 컷이 2.2~2.5초 간격으로 실제로 바뀌는지(도중에 밀리지 않는지)
    if cuts and per_cut:
        timing = verify_cut_timing(path, cuts, per_cut, dur)
        report["cut_timing"] = timing
        if not timing["ok"]:
            bad("컷 경계가 %.2f초 간격으로 확인되지 않음(%s)" % (per_cut, timing.get("weak") or timing.get("problems")))
        elif abs(dur - cuts * per_cut) > 0.05:
            bad("총 길이 %.2f초 ≠ %d컷 × %.2f초" % (dur, cuts, per_cut))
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
    parser.add_argument("--template", default="auto", choices=TEMPLATE_CHOICES,
                        help="연출 템플릿 — auto(편 JSON reel_template 따름)|split_compare|dynamic_zoom|fast_tempo|classic")
    parser.add_argument("--per-cut", type=float,
                        help="컷 길이(초). 템플릿 기본값 classic·split_compare·dynamic_zoom 2.4 / fast_tempo 1.0"
                             " — 템플릿 허용 범위를 벗어나면 거부")
    parser.add_argument("--bgm", help="BGM 오디오 파일 경로")
    parser.add_argument("--bgm-volume", type=float, default=0.5)
    parser.add_argument("--ambient", type=float, default=0.0040)
    parser.add_argument("--static-overlays", action="store_true",
                        help="후킹 컷의 화면 전체 밀어넣기를 끄고 사진 레이어에만 확대를 건다(자막·계정 표시 고정)")
    parser.add_argument("--hub-badge", action="store_true",
                        help="후킹 컷 오른쪽 아래에 채널 주소(todaykitty.kr) 고정 배지를 그린다")
    parser.add_argument("--crf", type=int, default=20)
    parser.add_argument("--frames", help="프레임 임시 폴더")
    parser.add_argument("--keep-frames", action="store_true")
    parser.add_argument("--no-check", action="store_true")
    parser.add_argument("--verify", help="렌더 없이 완성된 MP4 검사")
    parser.add_argument("--ssot-topic", help="SSOT 주제(sale/popup/fandom/collab/meme/new)에서 다각도 편을 즉석 생성해 렌더")
    parser.add_argument("--ssot-pack", help="SSOT 다각도 팩 JSON 경로")
    parser.add_argument("--ssot-piece", help="팩 안 편 id")
    parser.add_argument("--ssot-angle", "--angle", "--concept", dest="ssot_angle",
                        help="변주 컨셉 키(visual/price/guide/...)")
    parser.add_argument("--ssot-limit", type=int, help="주제당 소재 수(기본 4)")
    parser.add_argument("--list-angles", action="store_true", help="주제별 다각도 컨셉 목록만 출력")
    parser.add_argument("--json", action="store_true")
    opts = parser.parse_args(argv)

    if opts.verify:
        target = pathlib.Path(opts.verify)
        side_cuts, side_per, side_template = None, None, None
        side = target.with_suffix(".json")
        if side.exists():
            try:
                meta = json.loads(side.read_text(encoding="utf-8"))
                side_cuts, side_per = meta.get("cuts"), meta.get("cut_seconds")
                side_hook = meta.get("hook")
                side_template = meta.get("template")
            except Exception:  # noqa: BLE001
                side_hook = None
        else:
            side_hook = None
        if opts.template != "auto":
            side_template = opts.template
        report = verify_video(target, cuts=side_cuts, per_cut=side_per, hook=side_hook,
                              template=side_template)
        if opts.json:
            print(json.dumps(report, ensure_ascii=False))
        else:
            size = report.get("size") or ["?", "?"]
            print("파일:", report["file"])
            print("템플릿:", "%s(%s) · %s" % (report.get("template"), report.get("template_label"),
                                            report.get("cut_rule")))
            print("규격: %sx%s · %s · %s · %s · %.2fs · %.1fMB" % (
                size[0], size[1], report.get("vcodec"), report.get("pix_fmt"),
                report.get("acodec"), report.get("duration") or 0,
                (report.get("bytes") or 0) / 1024 / 1024))
            print("모션(0.4s 차이):", report.get("motion_diff_0.4s"))
            if report.get("cut_timing"):
                ct = report["cut_timing"]
                print("컷 간격: %.2f초 × %d컷 · 경계 %s" % (
                    ct["per_cut"], ct["cuts"],
                    " · ".join("%.1fs(프레임 %d, 플래시 %+.0f)" % (m["at"], m["frame"], m["down"])
                              if m.get("flash") is not None else "%.1fs(플래시 없음)" % m["at"]
                              for m in ct["boundaries"])))
                print("컷 경계 검증:", "통과" if ct["ok"] else "실패")
            print("0초 프레임:", report.get("first_frame", {}))
            band = (report.get("first_frame") or {}).get("practical") or {}
            if band.get("practical"):
                print("실용 결론 밴드:", "보임" if band.get("ok") else "안 보임",
                      "·", band.get("practical"), "·", str(band.get("size")) + "px",
                      "· 로즈 %.2f%%" % ((band.get("accent_ratio") or 0) * 100))
            print("커버 이미지:", report.get("cover"), report.get("cover_stats") or "")
            for s in report.get("stills") or []:
                print("스틸:", s)
            print("검증:", "통과" if report["ok"] else "실패 — " + "; ".join(report["problems"]))
        return 0 if report["ok"] else 1

    opts.date = opts.date or datetime.now(TZ).date().isoformat()
    opts.hub = opts.hub or os.environ.get("GITHUB_PAGES_BASE_URL", DEFAULT_HUB)
    opts.hub_label = re.sub(r"^https?://", "", opts.hub).rstrip("/")
    if opts.bgm and not pathlib.Path(opts.bgm).exists():
        raise SystemExit("[x] BGM 파일 없음: %s" % opts.bgm)

    cn = rc.collect_news_module()
    log = cn.load_rejected_log() if cn is not None else None
    if cn is not None:
        print(cn.reject_log_banner(log))
    if opts.list_angles:
        if cn is None:
            raise SystemExit("[x] collect_news.py 를 불러오지 못했습니다")
        for angle in cn.ssot_angles(opts.ssot_topic or "sale"):
            print("  %-12s %-5s %s" % (angle["key"], "릴스" if angle["format"] == "reel" else "카드",
                                       angle["label"]))
        return 0
    if opts.ssot_topic or opts.ssot_pack or opts.ssot_piece or opts.ssot_angle:
        item, _pack = rc.load_ssot_piece(opts)
    else:
        item = load_item(opts)
    if cn is not None and log is not None:
        block = cn.rejection_block(item, log, scope="render")
        if block["blocked"]:
            print("[x] 기각된 콘텐츠입니다 — 다시 만들지 않습니다.")
            for reason in block["reasons"]:
                print("   - %s" % reason)
            return 2
    all_products = pack_products(item)
    products = all_products[:max(1, opts.cuts)]
    # 개발·내부 시스템 용어 금지 (2026-12-13 영구 규칙) — 화면 문구에 남아 있으면 렌더를 멈춘다.
    dev_issues = rc.dev_problems_for({"편": item, "상품": all_products}, "릴스")
    if dev_issues:
        print("[x] 개발·내부 용어가 화면에 남아 있습니다 — 렌더를 멈춥니다.")
        for issue in dev_issues:
            print("   - %s" % issue)
        return 2
    opts.keyword = reel_keyword(item, opts.keyword)
    # 연출 템플릿 — auto 는 편 JSON reel_template(SSOT 배정)을 따른다. 나머지 렌더 로직은 템플릿별 분기.
    opts.template = resolve_template(opts.template, item)
    tpl_spec = template_spec(opts.template)
    cut_min, cut_max = per_cut_limits(opts.template)
    dur_min, dur_max = duration_limits(opts.template)
    # 고지 문구의 ISO 날짜는 릴스 문구에 맞게 12.12 형태로 줄인다
    opts.note = re.sub(r"\d{4}-(\d{2})-(\d{2})", lambda m: "%d.%d" % (int(m.group(1)), int(m.group(2))),
                       item.get("sale_note") or "")
    opts.date_label = item.get("date_label") or ""
    accent = rc.hex_rgb(opts.accent)

    cuts = prepare_cuts(item, products, all_products, opts, accent, {"images": {}})
    per_cut = opts.per_cut or tpl_spec["per_cut"]
    if opts.per_cut is not None and not per_cut_ok(opts.template, per_cut):
        raise SystemExit("[x] %s(%s) 컷 길이는 %g~%g초여야 합니다 — --per-cut %.2f 는 거부됩니다"
                         % (opts.template, tpl_spec["label"], cut_min, cut_max, per_cut))
    if opts.per_cut is None and per_cut * len(cuts) < dur_min:
        # 단일 아이템·컷이 적은 편은 템플릿 허용 범위 안에서 컷 길이를 늘려 최소 길이를 맞춘다
        per_cut = min(cut_max, math.ceil(dur_min / len(cuts) * 10) / 10)
    opts.per_cut = per_cut
    total_dur = len(cuts) * per_cut
    if not (dur_min - 1e-6 <= total_dur <= dur_max + 1e-6):
        raise SystemExit("[x] %s(%s) 총 길이 %.2f초 — %g~%g초여야 합니다(--cuts/--per-cut 조정)"
                         % (opts.template, tpl_spec["label"], total_dur, dur_min, dur_max))

    out_root = pathlib.Path(opts.out)
    out_dir = out_root if out_root.name == opts.date else out_root / opts.date
    out_path = out_dir / ("%s.mp4" % (item.get("id") or "reel"))

    frames_dir = pathlib.Path(opts.frames) if opts.frames else pathlib.Path(
        tempfile.mkdtemp(prefix="hk-reel-frames-"))
    frames_dir.mkdir(parents=True, exist_ok=True)

    total_frames, total_dur = render_frames(cuts, opts.per_cut, opts, accent, frames_dir)
    encode(frames_dir, out_path, total_dur, opts)
    if not opts.keep_frames and not opts.frames:
        shutil.rmtree(frames_dir, ignore_errors=True)

    # 0초 프레임을 별도 커버 이미지로 저장한다.
    # 인스타 업로드 화면에서 "커버 지정"으로 바로 올릴 수 있고, 그리드 썸네일도 이 장면이다.
    cover_path = out_dir / ("%s-cover.jpg" % (item.get("id") or "reel"))
    still(out_path, 0.0, cover_path)

    report = {"item": item.get("id"), "title": item.get("title"), "file": str(out_path),
              "cover": str(cover_path),
              "template": opts.template, "template_label": tpl_spec["label"],
              "duration": round(total_dur, 3), "frames": total_frames, "fps": FPS,
              "size": [W, H], "cuts": len(cuts), "cut_seconds": opts.per_cut,
              "keyword": opts.keyword, "hook": build_hook(item, products, len(all_products)),
              "products": [p.get("name") for p in products],
              "recommended_slot": item.get("recommended_slot"),
              "growth_score": item.get("growth_score"),
              "growth_reason": item.get("growth_reason"),
              "growth_parts": item.get("growth_parts"),
              "bgm": str(opts.bgm) if opts.bgm else None,
              "audio": "bgm" if opts.bgm else "ambient(무음 방지, 약 -48dBFS)", "ok": True}
    if not opts.no_check:
        check = verify_video(out_path, cuts=len(cuts), per_cut=opts.per_cut, hook=report["hook"],
                             template=opts.template)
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
        print("템플릿:", "%s(%s) · %s" % (opts.template, tpl_spec["label"], tpl_spec["desc"]))
        print("후킹:", report["hook"]["main"], "/", report["hook"]["sub"])
        if report["hook"].get("practical"):
            print("실용 결론(0~2초):", report["hook"]["practical"])
        print("컷:", " + ".join(c["kind"] for c in cuts), "→ %d컷 · %.2f초" % (len(cuts), total_dur))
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
            if v.get("cut_timing"):
                ct = v["cut_timing"]
                print("  컷 간격: %.2f초 × %d컷 · 경계 %s" % (
                    ct["per_cut"], ct["cuts"],
                    " · ".join("%.1fs(프레임 %d, 플래시 %+.0f)" % (m["at"], m["frame"], m["down"])
                              if m.get("flash") is not None else "%.1fs(플래시 없음)" % m["at"]
                              for m in ct["boundaries"])))
            print("  0초 프레임:", v.get("first_frame"))
            print("  커버 이미지:", report.get("cover"), v.get("cover_stats") or "")
            for s in v["stills"]:
                print("  스틸:", s)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
