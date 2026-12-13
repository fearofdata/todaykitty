#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12/12 비상품 2편의 9:16 릴스(1080x1920, 12.8초, H.264+AAC) 생성기.

카드뉴스와 같은 밀크 화이트/핑크 톤을 세로 화면용으로 다시 그린 프레임 5장을
만들고, 크로스페이드로 이어 12.8초 MP4 한 편으로 묶는다.

컷 길이(2026-12-12 사용자 피드백 "화면 전환 너무 빨라"):
    SEG 3.2초 간격 · FADE 0.8초 → **한 장면이 2.4초씩 화면에 머문다**(5장 · 총 12.8초).
    1.5~1.8초대 편성은 폐지. SEG - FADE 는 2.2초 미만으로 내리지 않는다.

발행 원본은 assets/reels/2026-12-12/<id>.mp4, 대기실 미리보기용 540x960 압축본은
projects/kitty-publish-board/reels/<id>.mp4 로 따로 저장한다.

실행
    python3 tools/make_reels_1212.py
"""

from __future__ import annotations

import pathlib
import subprocess
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import render_cards as rc  # noqa: E402
import render_story_1212 as story  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parents[1]
REEL_DIR = HERE / "assets" / "reels" / story.DATE
BOARD_REEL = pathlib.Path("/workspace/projects/kitty-publish-board/reels")
WRITE_BOARD = False  # 2026-12-13: 발행 대기실은 다른 작업이 수정 중이라 건드리지 않는다
WORK = pathlib.Path("/workspace/tmp_work/reelframes")

RW, RH = 1080, 1920
PAD = 60
ACCENT = rc.hex_rgb("#E6004C")
PAL = rc.PAL["milk"]

# 컷 길이 — 2026-12-12 확정: 한 장면이 2.4초 화면에 머문다(크로스페이드 0.8초 포함 3.2초 간격)
SEG = 3.2      # 장면이 시작되는 간격(초)
FADE = 0.8     # 크로스페이드 길이(초) → 실제 한 장면 표시 = SEG - FADE = 2.4초
MIN_CUT_SEC = 2.2
assert SEG - FADE >= MIN_CUT_SEC - 1e-9, "한 장면 표시 시간이 2.2초 미만"


def gradient():
    img = Image.new("RGB", (RW, RH), (255, 246, 250))
    draw = ImageDraw.Draw(img)
    top = (255, 226, 238)
    bottom = (255, 250, 251)
    for y in range(RH):
        t = y / (RH - 1)
        col = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        draw.line([(0, y), (RW, y)], fill=col)
    draw.rectangle([0, 0, RW, 12], fill=ACCENT)
    return img


def brand(img, draw):
    mark = rc.logo_mark(64)
    x = PAD
    if mark is not None:
        img.paste(mark, (x, 92), mark)
        x += mark.width + 18
    draw.text((x, 112), "오늘의키티", font=rc.get_fonts().get(32, 700), fill=PAL["ink"], anchor="lm",
              stroke_width=rc.Fonts.stroke_for(32, 700), stroke_fill=PAL["ink"])
    draw.text((x, 148), "@todaykitty.kr", font=rc.get_fonts().get(22, 600), fill=PAL["muted"], anchor="lm")


def frame_cover(title, subtitle, photo, tag, bottom=None, fit="cover", note=None):
    img = gradient()
    draw = ImageDraw.Draw(img, "RGBA")
    brand(img, draw)
    if tag:
        rc.pill(draw, tag, RW - PAD, 96, size=26, weight=900, fill=ACCENT, color=(255, 255, 255), align="right")
    # 인스타 프로필 그리드 썸네일은 9:16 프레임의 가운데 4:5(y 285~1635)만 보여 준다.
    # 큰 제목이 잘리지 않도록 0초 표지 제목은 y=300 아래에서 시작한다.
    y = 330
    lines, size = rc.fit_multiline(draw, title, RW - PAD * 2, 2, 104, 64, 900)
    y = rc.draw_lines(draw, lines, PAD, y, size * 1.14, PAL["ink"], size, 900, "left")
    if subtitle:
        s_lines, s_size = rc.fit_text(draw, subtitle, RW - PAD * 2, 2, 34, 24, 500)
        y = rc.draw_lines(draw, s_lines, PAD, y + 22, s_size * 1.4, PAL["sub"], s_size, 500, "left")
    top = int(max(y + 46, 660))
    box = (PAD, top, RW - PAD, 1520)
    story.photo_panel(img, draw, photo, box, radius=30, inset=16, fill=(255, 255, 255, 250), fit=fit)
    draw = ImageDraw.Draw(img, "RGBA")
    if bottom:
        draw.text((PAD, 1568), bottom, font=rc.get_fonts().get(44, 900), fill=ACCENT, anchor="la",
                  stroke_width=rc.Fonts.stroke_for(44, 900), stroke_fill=ACCENT)
    draw.text((RW / 2, 1800), note or "오늘의키티 · todaykitty.kr", font=rc.get_fonts().get(24, 600),
              fill=PAL["muted"], anchor="mm")
    return img


def frame_card_cover(card_path, band, note=None):
    """이미 렌더한 카드 표지(1.jpg)를 9:16 첫 컷으로 앉히고, 위에 실용 결론 로즈 밴드를 올린다.

    카드 1.jpg(1080x1350)를 인스타 4:5 그리드 창(285~1635)에 정확히 놓아
    프로필 썸네일이 카드 표지와 같은 그림이 되게 한다.
    """
    card = Image.open(HERE / card_path).convert("RGB")
    top_col = card.getpixel((8, 8))
    bottom_col = card.getpixel((8, card.height - 8))
    img = Image.new("RGB", (RW, RH), top_col)
    draw = ImageDraw.Draw(img, "RGBA")
    draw.rectangle([0, 1635, RW, RH], fill=bottom_col)
    ch = int(card.height * RW / card.width)
    top = (RH - ch) // 2
    img.paste(card.resize((RW, ch), Image.LANCZOS), (0, top))

    # 실용 결론 밴드: 가격·오픈 시각을 0초에 크게
    if band:
        size = 44
        for cand in (44, 40, 36, 32):
            if rc.text_width(draw, band, cand, 900) <= RW - PAD * 2 - 96:
                size = cand
                break
        bh = int(size * 2.05)
        by = 128
        draw.rounded_rectangle([PAD, by, RW - PAD, by + bh], radius=bh // 2, fill=ACCENT)
        draw.text((RW / 2, by + bh / 2 + 1), band, font=rc.get_fonts().get(size, 900),
                  fill=(255, 255, 255), anchor="mm")
        draw.text((RW / 2, by + bh + 34), "오늘의키티 · todaykitty.kr",
                  font=rc.get_fonts().get(25, 700), fill=PAL["muted"], anchor="mm")
    if note:
        draw.text((RW / 2, 1792), note, font=rc.get_fonts().get(25, 700), fill=PAL["muted"], anchor="mm")
    return img


def frame_memes(title, photos, items, note=None):
    """실제 밈 짤 두 장 + 짧은 목록."""
    img = gradient()
    draw = ImageDraw.Draw(img, "RGBA")
    brand(img, draw)
    lines, size = rc.fit_multiline(draw, title, RW - PAD * 2, 2, 96, 60, 900)
    y = rc.draw_lines(draw, lines, PAD, 262, size * 1.16, PAL["ink"], size, 900, "left")
    top = int(max(y + 56, 520))
    gap = 20
    w = (RW - PAD * 2 - gap) // 2
    ph = min(560, 1220 - top)
    for i, path in enumerate(list(photos)[:2]):
        x1 = PAD + i * (w + gap)
        story.photo_panel(img, draw, path, (x1, top, x1 + w, top + ph), radius=26, inset=14,
                          fill=(255, 255, 255, 250), fit="cover")
        draw = ImageDraw.Draw(img, "RGBA")
    ty = top + ph + 44
    n = max(len(items), 1)
    gap2 = 18
    card_h = max(96, min(210, int((1640 - ty - gap2 * (n - 1)) / n)))
    for i, text in enumerate(items):
        cy = ty + i * (card_h + gap2)
        draw.rounded_rectangle([PAD, cy, RW - PAD, cy + card_h], radius=26, fill=(255, 255, 255, 240),
                               outline=PAL["line"], width=2)
        draw.rounded_rectangle([PAD, cy, PAD + 10, cy + card_h], radius=5, fill=ACCENT if i == 0 else (170, 160, 166))
        t_lines, t_size = rc.fit_multiline(draw, text, RW - PAD * 2 - 90, 2, 44, 30, 700)
        block_h = len(t_lines) * t_size * 1.36
        rc.draw_lines(draw, t_lines, PAD + 46, cy + card_h / 2 - block_h / 2 + t_size * 0.1, t_size * 1.36,
                      PAL["ink"], t_size, 700, "left")
    draw.text((RW / 2, 1800), note or "실제 퍼진 짤 · 모두 AI 이미지", font=rc.get_fonts().get(24, 600),
              fill=PAL["muted"], anchor="mm")
    return img


def frame_item(photo, name, price, line, label=None):
    img = gradient()
    draw = ImageDraw.Draw(img, "RGBA")
    brand(img, draw)
    if label:
        rc.pill(draw, label, RW - PAD, 96, size=24, weight=800,
                fill=(255, 255, 255, 236), stroke=PAL["line"], color=PAL["muted"], align="right", pad_y=10)
    box = (PAD, 260, RW - PAD, 1330)
    story.photo_panel(img, draw, photo, box, radius=30, inset=16, fill=(255, 255, 255, 250), fit="contain")
    draw = ImageDraw.Draw(img, "RGBA")
    y = 1380
    lines, size = rc.fit_multiline(draw, name, RW - PAD * 2, 2, 66, 44, 900)
    y = rc.draw_lines(draw, lines, PAD, y, size * 1.16, PAL["ink"], size, 900, "left")
    if price:
        draw.text((PAD, y + 16), price, font=rc.get_fonts().get(52, 900), fill=ACCENT, anchor="la",
                  stroke_width=rc.Fonts.stroke_for(52, 900), stroke_fill=ACCENT)
        y += 16 + 64
    if line:
        l_lines, l_size = rc.fit_text(draw, line, RW - PAD * 2, 2, 31, 23, 500)
        rc.draw_lines(draw, l_lines, PAD, y + 14, l_size * 1.4, PAL["sub"], l_size, 500, "left")
    draw.text((RW / 2, 1800), "팔로우 + 댓글 [키티] · todaykitty.kr", font=rc.get_fonts().get(25, 700),
              fill=PAL["muted"], anchor="mm")
    return img


def frame_text(title, items, note=None):
    img = gradient()
    draw = ImageDraw.Draw(img, "RGBA")
    brand(img, draw)
    lines, size = rc.fit_multiline(draw, title, RW - PAD * 2, 2, 92, 56, 900)
    rc.draw_lines(draw, lines, PAD, 400, size * 1.16, PAL["ink"], size, 900, "left")
    top, bottom = 660, 1600
    gap = 26
    n = max(len(items), 1)
    card_h = min(300, int((bottom - top - gap * (n - 1)) / n))
    for i, text in enumerate(items):
        y = top + i * (card_h + gap)
        draw.rounded_rectangle([PAD, y, RW - PAD, y + card_h], radius=28, fill=(255, 255, 255, 240),
                               outline=PAL["line"], width=2)
        draw.rounded_rectangle([PAD, y, PAD + 10, y + card_h], radius=5, fill=ACCENT if i == 0 else (170, 160, 166))
        lines, sz = rc.fit_multiline(draw, text, RW - PAD * 2 - 100, 3, 52, 34, 700)
        block_h = len(lines) * sz * 1.42
        rc.draw_lines(draw, lines, PAD + 50, y + card_h / 2 - block_h / 2 + sz * 0.1, sz * 1.42,
                      PAL["ink"], sz, 700, "left")
    if note:
        draw.text((RW / 2, 1800), note, font=rc.get_fonts().get(24, 600), fill=PAL["muted"], anchor="mm")
    return img


def frame_clip(title, photo, source, url, items, note=None):
    """보도 화면 캡처를 브라우저 창에 담고 아래에 짧은 목록을 붙인다."""
    img = gradient()
    draw = ImageDraw.Draw(img, "RGBA")
    brand(img, draw)
    lines, size = rc.fit_multiline(draw, title, RW - PAD * 2, 2, 88, 52, 900)
    y = rc.draw_lines(draw, lines, PAD, 268, size * 1.16, PAL["ink"], size, 900, "left")
    top = int(max(y + 70, 480))
    ch = story.clipping_h(photo, inner_w=RW - PAD * 2 - 32)
    story.clipping(img, draw, photo, (PAD, top, RW - PAD, top + ch), source=source, url=url)
    draw = ImageDraw.Draw(img, "RGBA")
    ty = top + ch + 52
    n = max(len(items), 1)
    bottom = 1580
    gap = 20
    card_h = max(96, min(250, int((bottom - ty - gap * (n - 1)) / n)))
    for i, text in enumerate(items):
        cy = ty + i * (card_h + gap)
        draw.rounded_rectangle([PAD, cy, RW - PAD, cy + card_h], radius=26, fill=(255, 255, 255, 240),
                               outline=PAL["line"], width=2)
        draw.rounded_rectangle([PAD, cy, PAD + 10, cy + card_h], radius=5, fill=ACCENT if i == 0 else (170, 160, 166))
        t_lines, t_size = rc.fit_multiline(draw, text, RW - PAD * 2 - 90, 2, 42, 30, 700)
        block_h = len(t_lines) * t_size * 1.36
        rc.draw_lines(draw, t_lines, PAD + 46, cy + card_h / 2 - block_h / 2 + t_size * 0.1, t_size * 1.36,
                      PAL["ink"], t_size, 700, "left")
    draw.text((RW / 2, 1800), note or "오늘의키티 · todaykitty.kr", font=rc.get_fonts().get(24, 600),
              fill=PAL["muted"], anchor="mm")
    return img


def frame_reaction(title, photos, items, note=None):
    """반응이 나뉘는 장 — 사진 두 장 + 짧은 목록."""
    img = gradient()
    draw = ImageDraw.Draw(img, "RGBA")
    brand(img, draw)
    lines, size = rc.fit_multiline(draw, title, RW - PAD * 2, 2, 92, 56, 900)
    y = rc.draw_lines(draw, lines, PAD, 260, size * 1.16, PAL["ink"], size, 900, "left")
    top = int(max(y + 50, 520))
    gap = 20
    w = (RW - PAD * 2 - gap) // 2
    ph = 620
    for i, item in enumerate((photos or [])[:2]):
        x1 = PAD + i * (w + gap)
        box = (x1, top, x1 + w, top + ph)
        story.photo_panel(img, draw, item.get("path"), box, radius=26, inset=14,
                          fill=(255, 255, 255, 250), fit="contain")
        draw = ImageDraw.Draw(img, "RGBA")
        label = item.get("label") or ""
        if label:
            accent = ACCENT if i == 0 else (120, 110, 118)
            rc.pill(draw, label, x1, top + ph + 16, size=27, weight=900,
                    fill=rc.rgba(accent, 0.10), stroke=rc.rgba(accent, 0.45), color=accent)
    ty = top + ph + 96
    n = max(len(items), 1)
    bottom = 1640
    gap2 = 18
    card_h = max(96, min(210, int((bottom - ty - gap2 * (n - 1)) / n)))
    for i, text in enumerate(items):
        cy = ty + i * (card_h + gap2)
        draw.rounded_rectangle([PAD, cy, RW - PAD, cy + card_h], radius=26, fill=(255, 255, 255, 240),
                               outline=PAL["line"], width=2)
        draw.rounded_rectangle([PAD, cy, PAD + 10, cy + card_h], radius=5, fill=ACCENT if i == 0 else (170, 160, 166))
        t_lines, t_size = rc.fit_multiline(draw, text, RW - PAD * 2 - 90, 2, 44, 30, 700)
        block_h = len(t_lines) * t_size * 1.36
        rc.draw_lines(draw, t_lines, PAD + 46, cy + card_h / 2 - block_h / 2 + t_size * 0.1, t_size * 1.36,
                      PAL["ink"], t_size, 700, "left")
    draw.text((RW / 2, 1800), note or "오늘의키티 · todaykitty.kr", font=rc.get_fonts().get(24, 600),
              fill=PAL["muted"], anchor="mm")
    return img


def frame_cta(line1, lines2, cta="[키티]", photos=None, quote=None):
    img = gradient()
    draw = ImageDraw.Draw(img, "RGBA")
    brand(img, draw)
    y = 545
    if photos:
        gap = 20
        w = (RW - PAD * 2 - gap) // 2
        # 인용문이 붙는 마무리 컷은 사진을 조금 낮춰 인용·제목·버튼이 겹치지 않게 한다.
        top, ph = 286, (372 if quote else 470)
        for i, path in enumerate(list(photos)[:2]):
            box = (PAD + i * (w + gap), top, PAD + i * (w + gap) + w, top + ph)
            story.photo_panel(img, draw, path, box, radius=26, inset=14,
                              fill=(255, 255, 255, 250), fit="contain")
            draw = ImageDraw.Draw(img, "RGBA")
        y = top + ph + (76 if quote else 92)
    if quote:
        q_lines, q_size = rc.fit_multiline(draw, quote, RW - PAD * 2 - 64, 3, 34, 24, 600)
        q_h = len(q_lines) * q_size * 1.46 + 52
        draw.rounded_rectangle([PAD, y, RW - PAD, y + q_h], radius=20,
                               fill=rc.rgba(ACCENT, 0.055), outline=rc.rgba(ACCENT, 0.16), width=2)
        draw.rounded_rectangle([PAD, y, PAD + 8, y + q_h], radius=4, fill=ACCENT)
        rc.draw_lines(draw, q_lines, PAD + 34, y + 26, q_size * 1.46, PAL["ink"], q_size, 600, "left")
        y = int(y + q_h + 44)
    if line1:
        l1, s1 = rc.fit_text(draw, line1, RW - PAD * 2, 2, 40, 28, 600)
        y = rc.draw_lines(draw, l1, RW / 2, y, s1 * 1.4, PAL["muted"], s1, 600, "center")
    big, s2 = rc.fit_text(draw, lines2, RW - PAD * 2, 2, 104, 60, 900)
    y = rc.draw_lines(draw, big, RW / 2, y + 44, s2 * 1.2, PAL["ink"], s2, 900, "center")
    tw = rc.text_width(draw, cta, 74, 900)
    bx = (RW - (tw + 150)) / 2
    by = y + (84 if quote else 96)
    bh = 136 if quote else 150
    draw.rounded_rectangle([bx, by, bx + tw + 150, by + bh], radius=bh / 2,
                           fill=rc.rgba(ACCENT, 0.10), outline=rc.rgba(ACCENT, 0.55), width=3)
    draw.text((RW / 2, by + bh / 2 + 1), cta, font=rc.get_fonts().get(74, 900), fill=ACCENT, anchor="mm",
              stroke_width=rc.Fonts.stroke_for(74, 900), stroke_fill=ACCENT)
    if quote:
        sub = "→ 링크 DM · 팔로우 + 댓글 [키티]"
        sl, ss = rc.fit_text(draw, sub, RW - PAD * 2, 1, 44, 32, 800)
        draw.text((RW / 2, by + bh + 68), sl[0], font=rc.get_fonts().get(ss, 800), fill=PAL["ink"], anchor="mm",
                  stroke_width=rc.Fonts.stroke_for(ss, 800), stroke_fill=PAL["ink"])
        draw.text((RW / 2, by + bh + 158), "@todaykitty.kr · todaykitty.kr",
                  font=rc.get_fonts().get(30, 600), fill=PAL["sub"], anchor="mm")
    else:
        draw.text((RW / 2, by + 236), "→ 링크 DM", font=rc.get_fonts().get(48, 800), fill=PAL["ink"], anchor="mm",
                  stroke_width=rc.Fonts.stroke_for(48, 800), stroke_fill=PAL["ink"])
        draw.text((RW / 2, by + 400), "@todaykitty.kr", font=rc.get_fonts().get(64, 900), fill=PAL["ink"], anchor="mm",
                  stroke_width=rc.Fonts.stroke_for(64, 900), stroke_fill=PAL["ink"])
        draw.rounded_rectangle([RW / 2 - 150, by + 446, RW / 2 + 150, by + 502], radius=28,
                               fill=(255, 255, 255, 190))
        draw.text((RW / 2, by + 474), "todaykitty.kr", font=rc.get_fonts().get(28, 600), fill=PAL["sub"], anchor="mm")
    draw.text((RW / 2, 1800), "DM이 안 보이면 메시지 요청함 확인", font=rc.get_fonts().get(24, 600),
              fill=PAL["muted"], anchor="mm")
    return img


def frames_meme():
    return [
        frame_cover("프사로 돌아온\n반항아 키티", "샤오홍슈 AI 짤, 연말마다 다시 도는 이유",
                    "assets/items/meme-kitty-hammer.jpg", "밈·화제", "2024.12 시작 · 2026.12 확인",
                    note="실제로 퍼진 AI 짤 · 샤오홍슈 발"),
        frame_memes("키티가 하는 일",
                    ["assets/items/meme-kitty-floor-fire.jpg", "assets/items/meme-kitty-bed-fire.jpg"],
                    ["사무실이 타도 바닥에 누워 있다", "침대에 불이 붙어도 표정은 그대로",
                     "장면은 모두 AI 이미지라 끝없이 늘어난다"]),
        frame_reaction("일본의 반응",
                       [{"path": "assets/items/cshop-pillow-round-sanrio.jpg", "label": "공감"},
                        {"path": "assets/items/cshop-doll-sound-blush-kitty.jpg", "label": "반대"}],
                       ["\"친근하다, 힘 났다\"", "\"키티는 그런 짓 안 한다\"", "\"해석이 다르다\"는 반응도"],
                       "사진은 산리오 공식 굿즈 · 출처 · ITmedia · Znews"),
        frame_clip("한국에서는\n'일하기 싫은 키티'", "assets/items/press-hsad-section.jpg", "HSADzine · 2025.01.09",
                   "blog.hsad.co.kr/3576",
                   ["2025년 1월 HSADzine이 소개하며 굳었다", "키티짤은 모두 AI 이미지라고 밝혔다",
                    "연말이면 야근·이직 얘기와 함께 다시 돈다"],
                   "포스트 본문 캡처 · HSADzine"),
        frame_cta("연말 키티 굿즈 · 화제 모음", "야근 잦은 연말,\n프사로 꺼내는 키티",
                  photos=["assets/items/cshop-cushion-face-red-classic.jpg",
                          "assets/items/cshop-tumbler-steel-350-kitty.jpg"],
                  quote="직접 화내긴 어렵고, 키티 프사 하나 걸어두면\n말 안 해도 다 통하니까요."),
    ]


def frames_9090():
    card = "assets/cards/%s/%s/1.jpg" % (story.DATE, "pack-1212-9090girl-tan-kitty")
    return [
        frame_card_cover(card, "2,300~15,900엔 · 12.18 21:00 온라인"),
        frame_item("assets/items/9090girl-hoodies.jpg", "90 로고 후디 4컬러", "14,900엔",
                   "블랙·옐로·민트·핑크 호피, 민트·핑크는 라인스톤", "9090girl"),
        frame_item("assets/items/9090girl-big-ribbon.jpg", "빅 리본 후디", "15,900엔",
                   "앞면에 큰 리본 두 개 · 블랙·핑크", "9090girl"),
        frame_item("assets/items/9090girl-keychain.jpg", "갸루 디자인 키링", "3,500엔",
                   "호피·스타·도트 태닝 키티 인형 3종", "9090girl"),
        frame_cta("12.18 21:00 온라인 · 12.19 매장 18곳", "팔로우 + 댓글"),
    ]


def build(piece_id, frames, seg=SEG, fade=FADE):
    if seg - fade < MIN_CUT_SEC - 1e-9:
        raise SystemExit("[x] 한 장면 표시 %.2f초 — 최소 %.1f초 이상이어야 합니다"
                         % (seg - fade, MIN_CUT_SEC))
    WORK.mkdir(parents=True, exist_ok=True)
    REEL_DIR.mkdir(parents=True, exist_ok=True)
    paths = []
    for i, img in enumerate(frames):
        path = WORK / ("%s-%d.png" % (piece_id, i + 1))
        img.convert("RGB").save(path, "PNG")
        paths.append(path)

    inputs = []
    for p in paths:
        inputs += ["-loop", "1", "-t", "%.2f" % seg, "-i", str(p)]
    chain = []
    for i in range(len(paths)):
        chain.append("[%d:v]scale=%d:%d,setsar=1,fps=30,format=yuv420p[v%d]" % (i, RW, RH, i))
    last = "v0"
    for i in range(1, len(paths)):
        offset = i * (seg - fade)
        out = "x%d" % i
        chain.append("[%s][v%d]xfade=transition=fade:duration=%.2f:offset=%.2f[%s]" % (last, i, fade, offset, out))
        last = out
    filt = ";".join(chain)

    out_mp4 = REEL_DIR / ("%s.mp4" % piece_id)
    total = len(paths) * seg - (len(paths) - 1) * fade
    cmd = ["ffmpeg", "-y", "-v", "error"] + inputs + [
        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
        "-filter_complex", filt,
        "-map", "[%s]" % last, "-map", "%d:a" % len(paths),
        "-t", "%.2f" % total,
        "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(out_mp4)]
    subprocess.run(cmd, check=True)

    if not WRITE_BOARD:
        print("%s\n  원본 %s · %.1f초 (컷당 %.1f초 × %d컷)" % (piece_id, out_mp4, total, seg - fade, len(paths)))
        return out_mp4, None, None

    # 대기실 미리보기용 압축본(540x960)
    small = BOARD_REEL / ("%s.mp4" % piece_id)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(out_mp4), "-vf", "scale=540:960",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "31", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", str(small)], check=True)
    # 포스터(첫 프레임)
    poster = BOARD_REEL / ("%s.jpg" % piece_id)
    frames[0].convert("RGB").save(poster, "JPEG", quality=88)
    print("%s\n  원본 %s · %.1f초 (컷당 %.1f초 × %d컷)" % (piece_id, out_mp4, total, seg - fade, len(paths)))
    return out_mp4, small, poster


def main(argv=None):
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", choices=["meme", "9090girl"], help="한 편만 만든다")
    opts = parser.parse_args(argv)
    jobs = {"meme": ("pack-1212-rebel-kitty-meme", frames_meme),
            "9090girl": ("pack-1212-9090girl-tan-kitty", frames_9090)}
    keys = [opts.only] if opts.only else list(jobs)
    for key in keys:
        pid, build_frames = jobs[key]
        big, small, poster = build(pid, build_frames())
        print(pid, *[p.stat().st_size for p in (big, small, poster) if p])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
