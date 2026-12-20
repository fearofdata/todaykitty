#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-20 22:00 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-20-2200.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-20"

PIECE_ITEMS = {
    "pack-1220-2200-carry": [
        ("cshop-wallet-roomtour-kitty-magsafe", "산리오 룸투어 키티 카드지갑 · 네이버(크리에이터샵)"),
        ("cshop-pouch-window-square-kitty", "헬로키티 윈도우 사각 파우치 · 네이버(크리에이터샵)"),
        ("cshop-keyring-baggu-charm-mini-pouch", "BAGGU 바쿠 헬로키티 참 키링 미니 파우치 · 네이버(크리에이터샵)"),
    ],
    "pack-1220-2200-salim": [
        ("ohou-kitty-pedal-bin", "헬로키티 페달 휴지통 · 오늘의집"),
        ("cp-kitty-travel-cup", "헬로키티 여행용 양치컵 · 쿠팡"),
        ("cshop-pouch-foam-handle-kitty", "헬로키티 폼 핸들 파우치 · 네이버(크리에이터샵)"),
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
    "pack-1220-2200-carry": {
        "design_theme": "soft_ivory",
        "design_theme_label": "⑧ 소프트 아이보리 에디트 (soft_ivory)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "산리오 룸투어 키티 카드지갑 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 맥세이프로 폰 뒤에 붙이는 핑크 키티 카드지갑 · 12/17 회차 이후 재사용",
            "헬로키티 윈도우 사각 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 복슬복슬한 화이트 키티 얼굴 사각 파우치 · 12/15 회차 이후 재사용",
            "BAGGU 바쿠 헬로키티 참 키링 미니 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 가방·키링에 다는 키티 얼굴 미니 파우치 · 12/17 회차 이후 재사용",
            "사진 3장 모두 헬로키티 캐릭터 중심(쿠로미·마이멜로디 등 다른 산리오 캐릭터 없음)",
        ],
        "source": "크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-20 22:00 확인",
        "revision_note": "2026-12-20 22:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑧ 소프트 아이보리 에디트). '키티소지품' 새 축 — 가방 안을 키티로 맞추는 겨울 소지품 3종(룸투어 카드지갑·윈도우 사각 파우치·BAGGU 참 키링 미니 파우치). 12/20 19:30(키티신년·키티집콕)·13:00(키티레드·키티브런치)·07:30·04:00·01:00 및 12/18~12/19 키워드·구성과 겹치지 않는다.",
        "production_note": "소프트 아이보리 에디트(⑧) — 연한 아이보리/블러쉬 단색(#FDF7F8) 바탕 · 버건디/차콜 타이포 · 직각 사진 컷(표지 952×1030, 상품 952×1124) · 얇은 아이보리 라인. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' + 댓글 [키티소지품] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1220-2200-salim": {
        "design_theme": "catalog_index",
        "design_theme_label": "⑨ 카탈로그 인덱스 (catalog_index)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 페달 휴지통 — 오늘의집 제휴 직링크 · 발로 밟아 여는 레드 키티 페달 휴지통 · 12/16 회차 이후 재사용",
            "헬로키티 여행용 양치컵 — 쿠팡파트너스 제휴 링크 · 핑크 키티 머리와 리본이 달린 휴대용 양치컵 · 12/17 회차 이후 재사용",
            "헬로키티 폼 핸들 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 폭신한 폼 핸들이 달린 대용량 키티 파우치 · 12/17 회차 이후 재사용",
            "사진 3장 모두 헬로키티 캐릭터 중심(쿠로미·마이멜로디 등 다른 산리오 캐릭터 없음)",
        ],
        "source": "오늘의집·쿠팡·크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-20 22:00 확인",
        "revision_note": "2026-12-20 22:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑨ 카탈로그 인덱스). '키티살림' 새 축 — 욕실과 세면대를 키티로 맞추는 겨울 살림 3종(페달 휴지통·여행용 양치컵·폼 핸들 파우치). 12/20 19:30(키티신년·키티집콕)·13:00(키티레드·키티브런치)·07:30·04:00·01:00 및 12/18~12/19 키워드·구성과 겹치지 않는다.",
        "production_note": "카탈로그 인덱스(⑨) — 화이트 바탕 + 상단 스펙 인덱스 라인(ITEM / STORE / KEYWORD) · 큰 제품 컷(표지 952×1030, 상품 952×1124) · 하단 요약(제목·설명) · '저장용 목차' 인덱스 마무리와 댓글 [키티살림] → DM 링크 유도. 5컷(표지 + 상품 3 + 저장용 목차). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
