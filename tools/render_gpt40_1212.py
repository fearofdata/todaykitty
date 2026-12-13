#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12/12 밈 편 — 'GPT가 그려준 내 40년 뒤 모습' 헬로키티 버전 카드뉴스(7장).

- 팩 id: pack-1212-gpt-40years-kitty
- 원본 컷 3장: 인스타그램 @prom.pudding (사용자 첨부 2026-12-12)
- 나머지 장은 assets/items/ 의 산리오 공식 굿즈 실물 사진으로 채운다.
- 디자인은 tools/render_story_1212.py 의 밀크 화이트 테마·A안 리본 로고·푸터 규격을 그대로 쓴다.

실행
    python3 tools/render_gpt40_1212.py
"""

from __future__ import annotations

import json
import pathlib
import sys
from datetime import datetime

from PIL import Image, ImageDraw

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import render_cards as rc  # noqa: E402
import render_story_1212 as story  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parents[1]
OUT_BASE = HERE / "assets" / "cards"
DATE = story.DATE
PAL = story.PAL
ACCENT = story.ACCENT
LAYOUTS = story.LAYOUTS

CREDIT = "출처 · @prom.pudding"
GOODS = "제품 이미지 · 판매처"


def lay_meme_hero(img, draw, s):
    """밈 원본 한 장을 카드 세로폭에 맞춰 크게 앉힌다 — 원본에 찍힌 문구를 자르지 않는다."""
    y, _ = story.headline(draw, s["title"], 194, 66, 2, 44)
    top = int(max(y + 22, 348))
    bullets = [b for b in (s.get("bullets") or []) if b]
    bottom = 930 if bullets else 1076
    photo = rc.load_photo(story.STATE, s.get("photo"))
    ratio = (photo.width / photo.height) if photo else 0.8
    h = bottom - top
    w = min(rc.W - rc.PAD * 2, int(h * ratio))
    x1 = (rc.W - w) // 2
    box = (x1, top, x1 + w, bottom)
    story.photo_panel(img, draw, s.get("photo"), box, radius=28, inset=14, fill=(255, 246, 249, 255),
                      fit="contain")
    draw = ImageDraw.Draw(img, "RGBA")
    story.credit_tag(draw, s.get("credit") or "", box)
    name = s.get("name") or ""
    ny = 954 if bullets else 1096
    if name:
        n_lines, n_size = rc.fit_text(draw, name, rc.W - rc.PAD * 2, 1, 42, 28, 900)
        draw.text((rc.PAD, ny), n_lines[0], font=rc.get_fonts().get(n_size, 900), fill=PAL["ink"], anchor="la",
                  stroke_width=rc.Fonts.stroke_for(n_size, 900), stroke_fill=PAL["ink"])
        ny += int(n_size * 1.3)
    note = s.get("note") or ""
    if note:
        note_lines, note_size = rc.fit_text(draw, note, rc.W - rc.PAD * 2, 2, 26, 20, 500)
        rc.draw_lines(draw, note_lines, rc.PAD, ny + 6, note_size * 1.36, PAL["sub"], note_size, 500, "left")
        ny += int(note_size * 1.36) + 12
    if bullets:
        story.bullet_list(draw, bullets, ny + 10, 1180, size=27, gap_min=14)


LAYOUTS["meme_hero"] = lay_meme_hero


def lay_cover_hug(img, draw, s):
    """표지 — 원본 비율 그대로 세로로 크게 앉혀 풀착장이 다 보이게 한다."""
    story.badge(draw, s.get("tag"))
    y, _ = story.headline(draw, s["title"], 196, 84, 2, 54)
    y = story.subline(draw, s.get("subtitle"), y + 16, 30)
    top = int(max(y + 24, 470))
    bottom = 1128
    photo = rc.load_photo(story.STATE, s.get("photo"))
    ratio = (photo.width / photo.height) if photo else 0.8
    w = int((bottom - top) * ratio)
    x1 = (rc.W - w) // 2
    box = (x1, top, x1 + w, bottom)
    story.photo_panel(img, draw, s.get("photo"), box, radius=28, inset=14, fill=(255, 246, 249, 255),
                      fit="contain")
    draw = ImageDraw.Draw(img, "RGBA")
    story.credit_tag(draw, s.get("credit") or "", box)
    left = s.get("bottom_left") or ""
    right = s.get("bottom_right") or ""
    if left:
        size = 44 if len(left) <= 16 else 36
        draw.text((rc.PAD, 1172), left, font=rc.get_fonts().get(size, 900), fill=ACCENT, anchor="la",
                  stroke_width=rc.Fonts.stroke_for(size, 900), stroke_fill=ACCENT)
    if right:
        txt = rc.ellipsize(draw, right, 520, 22, 600)
        draw.text((rc.W - rc.PAD, 1188), txt, font=rc.get_fonts().get(22, 600), fill=PAL["muted"], anchor="ra")


LAYOUTS["cover_hug"] = lay_cover_hug


def piece_gpt40():
    return {
        "id": "pack-1212-gpt-40years-kitty",
        "title": "40년 뒤에도 키티 덕후",
        "category": "밈·화제",
        "source_footer": "출처 · 인스타그램 @prom.pudding · 판매처 제품 이미지 / 2026.12.12 확인",
        "slides": [
            # 1 -----------------------------------------------------------------
            {"layout": "cover_hug", "tag": "밈·화제",
             "title": "나이만 먹고\n취향은 그대로",
             "subtitle": "GPT가 그려준 내 40년 뒤 모습 · 키티 편",
             "photo": "assets/items/prom-pudding-gpt40-walk.jpg",
             "bottom_left": CREDIT,
             "bottom_right": "인스타 밈 3컷 · 2026.12 확인"},
            # 2 -----------------------------------------------------------------
            {"layout": "meme_hero", "title": "겨울 스타벅스에 줄 선 할미",
             "photo": "assets/items/prom-pudding-gpt40-starbucks.jpg",
             "credit": CREDIT,
             "name": "사진 한 장 올리면 나오는 40년 뒤",
             "note": "겨울 한정 컵에 키티 키링까지, 눈 오는 날 오픈런"},
            # 3 -----------------------------------------------------------------
            {"layout": "meme_hero", "title": "결국 미주 30년 못 턴 할미",
             "photo": "assets/items/prom-pudding-gpt40-stock.jpg",
             "credit": CREDIT,
             "name": "아직 손해 안 봤다, 뺄 때까지만 모른다",
             "note": "테슬라·엔비디아·팔란티어 빨간 숫자, 키티 헤어밴드는 끝까지"},
            # 4 -----------------------------------------------------------------
            {"layout": "memes", "title": "겨울 컵부터 키링까지",
             "photos": [
                 {"path": "assets/items/sb-reusable-cup-1st-2nd-asiae.jpg"},
                 {"path": "assets/items/sb-dante-tumbler.jpg"},
                 {"path": "assets/items/cshop-keyring-waterball-kitty.jpg"},
             ],
             "credit": GOODS,
             "photo_h": 300,
             "photo_note": "실제로 파는 산리오 공식 굿즈 · 스타벅스 협업 컵 포함",
             "bullets": [
                 "겨울 한정 리유저블컵, 뚜껑이 그린·핑크 두 가지",
                 "크리스마스 하우스 그림이 들어간 스테인리스 텀블러",
                 "가방에 다는 키티 워터볼 키링",
             ]},
            # 5 -----------------------------------------------------------------
            {"layout": "memes", "title": "집에서도 취향은 그대로",
             "photos": [
                 {"path": "assets/items/cshop-slipper-pwx-jenny-kitty.jpg"},
                 {"path": "assets/items/cshop-cushion-face-red-classic.jpg"},
             ],
             "credit": GOODS,
             "photo_h": 430,
             "photo_note": "사진은 산리오 공식 굿즈 실물",
             "bullets": [
                 "PWX 키티 슬리퍼 12,000원 · 무료배송",
                 "키티 얼굴쿠션 레드클래식 25,000원",
                 "둘 다 네이버 크리에이터샵에서 판매 중",
             ]},
            # 6 -----------------------------------------------------------------
            {"layout": "meme_hero", "title": "집에서 쓰는 빨대 텀블러",
             "photo": "assets/items/cp-kitty-straw-tumbler-500.jpg",
             "credit": "제품 이미지 · 판매처",
             "name": "산리오 빨대 보온보냉 텀블러 500ml",
             "bullets": [
                 "16,750원 · 12월 12일 쿠팡 기준",
                 "뚜껑 닫아 들고 다니는 500ml 빨대형",
                 "사진 속 색은 화이트 본체에 핑크 뚜껑",
             ]},
            # 7 -----------------------------------------------------------------
            {"layout": "closing_photos", "title": "40년 뒤에도\n키티는 못 참지",
             "photos": [
                 {"path": "assets/items/cshop-tumbler-steel-350-kitty.jpg"},
                 {"path": "assets/items/cshop-mug-ceramic-kitty.jpg"},
             ],
             "credit": GOODS,
             "photo_h": 300,
             "photo_note": "사진은 산리오 공식 굿즈 실물",
             "quote": "키티는 나이를 안 먹는데, 우리만 먹는다.",
             "closing": {"title": "40년 뒤에도\n키티는 못 참지",
                         "page_lines": ["밈·화제 아카이브", "실물 굿즈는 산리오 공식", "연말 키티 큐레이션"],
                         "cta": "댓글에 [키티] 남기면 링크 DM"}},
        ],
        "caption": """40년 뒤 내 모습, 키티 덕후 버전 3컷 — 저장해두세요

인스타그램 @prom.pudding이 GPT로 만든 '40년 뒤 내 모습' 키티 덕후 3컷입니다. 겨울 스타벅스 오픈런, 야간 매매, 공원 산책 장면이에요.

1. 겨울 스타벅스에 줄 선 할미
키티 헤어밴드에 키티 키링을 단 가방, 손에는 겨울 한정 컵. 눈 오는 스타벅스 앞에서 "누나 오픈런 올클이다"라고 말하는 컷입니다.

2. 결국 미주 30년 못 턴 할미
모니터 세 대에 테슬라·엔비디아·팔란티어가 빨간 숫자로 떠 있고, 노트에는 "손절? (X) 다음엔 엔비디아..!"가 적혀 있습니다.

3. 실제로 파는 겨울 굿즈
밈에 나온 소품과 같은 결의 산리오 겨울 굿즈입니다. 겨울 한정 리유저블컵(뚜껑 그린·핑크), 크리스마스 하우스 스테인리스 텀블러, 키티 워터볼 키링.
집에서 쓰는 쪽은 PWX 키티 슬리퍼 12,000원(무료배송), 키티 얼굴쿠션 레드클래식 25,000원, 산리오 빨대 보온보냉 텀블러 500ml 16,750원입니다(12월 12일 크리에이터샵·쿠팡 기준).

밈의 핵심은 키티는 나이를 안 먹는데 사람만 먹는다는 것.
컷 원본은 인스타그램 @prom.pudding, 굿즈 사진은 판매처 상품 이미지입니다. 가격과 판매처는 프로필 링크에서 확인하실 수 있어요.

댓글에 [키티] 남겨주시면 링크를 DM으로 보내드려요.
프로필 링크: todaykitty.kr

#헬로키티 #산리오 #키티덕후 #GPT밈 #40년뒤모습
(정보 안내: 본 게시물은 제휴 링크를 포함할 수 있습니다)""",
    }


def render_piece(piece) -> dict:
    out_dir = OUT_BASE / DATE / piece["id"]
    out_dir.mkdir(parents=True, exist_ok=True)
    slides = piece["slides"]
    total = len(slides)
    files = []
    for i, slide in enumerate(slides):
        cover = slide["layout"] in ("cover", "cover_hug")
        with rc.safe_margin(cover):
            if cover:
                # 안전 여백(135~945)에 딱 붙지 않게 22px 여유를 더 둔다 — 그리드에서 잘려 보이지 않도록.
                rc.PAD = rc.SAFE_X + 22
            img = rc.paint_base("milk", ACCENT)
            draw = ImageDraw.Draw(img, "RGBA")
            draw = story.brand(draw, img)
            LAYOUTS[slide["layout"]](img, draw, slide)
            story.footer(img, draw, i + 1, total, piece["source_footer"])
        path = out_dir / ("%d.jpg" % (i + 1))
        img.convert("RGB").save(path, "JPEG", quality=92, optimize=True, subsampling=1, dpi=(72, 72))
        files.append(path)
    meta = {
        "item_id": piece["id"],
        "title": piece["title"],
        "date": DATE,
        "generated_at": datetime.now(story.TZ).strftime("%Y-%m-%d %H:%M:%S"),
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


def main() -> int:
    piece = piece_gpt40()
    res = render_piece(piece)
    print("%-32s %2d장  %s" % (res["id"], res["slides"], res["dir"]))
    ok, report = rc.verify_dir(pathlib.Path(res["dir"]), res["slides"])
    print("  검증:", "통과" if ok else "실패", [(pathlib.Path(x["file"]).name, x.get("size")) for x in report])
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
