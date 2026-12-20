#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-21 07:30 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-21-0730.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-21"

PIECE_ITEMS = {
    "pack-1221-0730-diary": [
        ("cshop-2027-diary-kitty", "2027년 키티 다이어리 (먼슬리) · 네이버 쇼핑커넥트(크리에이터샵)"),
        ("cshop-2027-calendar-desk-kitty", "헬로키티 2027년 탁상 달력 · 네이버 쇼핑커넥트(크리에이터샵)"),
        ("seven-diary", "산리오캐릭터즈 헬로키티 다이어리 · 세븐일레븐 판매 · 쿠팡 대체 링크"),
    ],
    "pack-1221-0730-cushion": [
        ("cshop-cushion-face-red-classic", "헬로키티 얼굴쿠션 (레드클래식) · 네이버 쇼핑커넥트(크리에이터샵)"),
        ("cshop-pillow-body-redclassic-kitty", "헬로키티 통통바디필로우 (레드) · 네이버 쇼핑커넥트(크리에이터샵)"),
        ("cp-kitty-mandu-cushion", "키티 만두 쿠션 베개 · 쿠팡파트너스"),
    ],
}

CHANNEL = {
    "coupang": "쿠팡파트너스",
    "ohou": "오늘의집 제휴 직링크",
    "naver": "네이버 쇼핑커넥트(크리에이터샵)",
    "kyobo": "교보문고 제휴 링크",
    "gmarket": "G마켓 제휴 링크",
    "klook": "클룩 제휴 링크",
}

META_EXTRA = {
    "pack-1221-0730-diary": {
        "design_theme": "bold_red_poster",
        "design_theme_label": "⑤ 볼드 레드 포스터 (bold_red_poster)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "2027년 키티 다이어리 (먼슬리) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 빨간 체크 커버에 키티와 친구가 그려진 2027년 먼슬리 다이어리 · 12/19 13:00 회차 이후 재사용",
            "헬로키티 2027년 탁상 달력 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 2027년 1~12월 스프링 탁상 달력 · 12/19 13:00 회차 이후 재사용",
            "산리오캐릭터즈 헬로키티 다이어리 — 쿠팡파트너스 제휴 링크(세븐일레븐 판매) · 빨간 커버에 키티가 책을 읽는 A5 192페이지 만년형 다이어리 · 1차 완판 후 2차 12.23 재입고 예정(세븐일레븐 공식 인스타 12.11 공지) · 12/19 04:00 회차 이후 재사용",
            "사진 3장 모두 헬로키티 캐릭터 중심(쿠로미·마이멜로디 등 다른 산리오 캐릭터 없음 · 다이어리 표지의 작은 갈색 친구는 헬로키티 친구 타이니첨)",
        ],
        "source": "크리에이터샵·쿠팡·세븐일레븐 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-21 07:30 확인",
        "revision_note": "2026-12-21 07:30 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑤ 볼드 레드 포스터). '키티달력' 새 축 — 2027 다이어리·달력 3종(2027년 키티 다이어리 먼슬리·헬로키티 2027년 탁상 달력·산리오캐릭터즈 헬로키티 다이어리). 12/21 04:00 6편·01:00(키티프리미엄·키티실용템)·12/20 22:00(키티소지품·키티살림)·19:30(키티신년·키티집콕)·13:00(키티레드·키티브런치)·07:30·04:00·01:00 및 12/18~12/19 키워드·구성과 겹치지 않는다.",
        "production_note": "볼드 레드 포스터(⑤) — 시그니처 레드(#D90429) 바탕 · 초대형 화이트 타이포 + 화이트 보더 실사(932×968) · 5컷(표지 + 상품 3 + '댓글 남기면 [키티달력]' 클로징). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1221-0730-cushion": {
        "design_theme": "soft_ivory",
        "design_theme_label": "⑧ 소프트 아이보리 에디트 (soft_ivory)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 얼굴쿠션 (레드클래식) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴 모양 그대로 만든 레드클래식 쿠션 · 12/19 04:00 회차 이후 재사용",
            "헬로키티 통통바디필로우 (레드) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 키티 얼굴이 달린 빨간 통통 바디필로우 · 12/20 01:00 회차 이후 재사용",
            "키티 만두 쿠션 베개 — 쿠팡파트너스 제휴 링크 · 만두처럼 도톰한 키티 얼굴 쿠션 베개 · 침대·소파 등쿠션 · 12/19 22:00 회차 이후 재사용",
            "사진 3장 모두 헬로키티 단일 캐릭터 확인(쿠로미·마이멜로디 등 다른 산리오 캐릭터 혼입 없음)",
        ],
        "source": "크리에이터샵·쿠팡 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-21 07:30 확인",
        "revision_note": "2026-12-21 07:30 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑧ 소프트 아이보리 에디트). '키티쿠션' 새 축 — 겨울 방 쿠션 3종(얼굴쿠션 레드클래식·통통바디필로우 레드·만두 쿠션 베개). 12/21 04:00 6편·01:00(키티프리미엄·키티실용템)·12/20 22:00(키티소지품·키티살림)·19:30(키티신년·키티집콕)·13:00(키티레드·키티브런치)·07:30·04:00·01:00 및 12/18~12/19 키워드·구성과 겹치지 않는다.",
        "production_note": "소프트 아이보리 에디트(⑧) — 연한 아이보리/블러쉬(#FDF7F8) 바탕 · 버건디·차콜 타이포 · 직각 사진 컷(표지 952×1030 · 상품 952×1000) · 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 3컷 롤 + 댓글 [키티쿠션] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
}


def main() -> int:
    pack = json.loads(PACK.read_text(encoding="utf-8"))
    items = {i["id"]: i for i in json.loads(DATA.read_text(encoding="utf-8"))["items"]}
    OUT.mkdir(parents=True, exist_ok=True)

    for piece in pack["pieces"]:
        pid = piece["id"]
        (OUT / (pid + ".caption.txt")).write_text(
            piece["caption"] + "\n\n" + piece["caption_hashtags"] + "\n", encoding="utf-8")

        prods = []
        for iid, note in PIECE_ITEMS[pid]:
            rec = items[iid]
            aff = rec.get("affiliate_links") or {}
            channel = next(iter(aff), None)
            if not channel:
                raise SystemExit("[x] 제휴 링크 없는 상품: %s" % iid)
            prods.append({
                "name": rec["title"],
                "note": note,
                "store": rec["store"],
                "link": aff[channel],
                "affiliate": CHANNEL[channel],
            })

        extra = META_EXTRA[pid]
        cuts = 1 + len(prods) + 1
        durations = piece.get("reel_durations") or []
        video_desc = ("%s.mp4 · 1080x1920 · 30fps · 총 %.1f초(%.1f초 × %d컷) · H.264 + 무음 방지 앰비언트 오디오(--ambient 0.05) · 커버 %s-cover.jpg"
                      % (pid, sum(durations) if durations else 0.0,
                         (sum(durations) / len(durations)) if durations else 0.0, len(durations) or cuts, pid))
        meta = {
            "item_id": pid,
            "title": piece["title"],
            "author": "피어갓 · 갓소이",
            "recommended_slot": piece["recommended_slot"],
            "growth_score": piece["growth_score"],
            "growth_reason": piece["growth_reason"],
            "slides": cuts,
            "video": video_desc,
            "caption_file": pid + ".caption.txt",
            "dm_keyword": piece["dm_keyword"],
            "theme": piece["category"] + " (" + piece["subtitle"] + ")",
            "template": piece["reel_theme"],
            "reel_theme": piece["reel_theme"],
            "price_note": "2026-12-18 원칙에 따라 가격 미기재 — 판매처에서 확인",
            "products": prods,
            "verified_facts": extra["verified_facts"],
            "source": extra["source"],
            "revision_note": extra["revision_note"],
            "production_note": extra["production_note"],
            "design_theme": extra["design_theme"],
            "design_theme_label": extra["design_theme_label"],
        }
        (OUT / (pid + ".meta.json")).write_text(
            json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
        print("wrote", pid, "caption", len(piece["caption"]), "chars · products", len(prods))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
