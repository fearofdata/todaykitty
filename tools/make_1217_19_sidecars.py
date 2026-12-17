#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 19:30 회차 — 릴스 사이드카(캡션·meta) 생성.

렌더가 만든 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-17-19.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-17"

PIECE_ITEMS = {
    "pack-1217-19-pillow": [
        ("cshop-pillow-body-redclassic-kitty", "27,800원 (정가 32,000원, 13% 할인) · 무료배송"),
        ("cshop-pillow-square-bubbledream-sanrio", "19,900원 (정가 24,900원, 20% 할인) · 배송비 3,000원"),
        ("cshop-pillow-round-sanrio", "19,800원 (정가 23,000원, 13% 할인) · 배송비 3,000원"),
        ("cshop-cushion-face-red-classic", "19,800원 (정가 25,000원, 20% 할인) · 배송비 3,000원"),
    ],
    "pack-1217-19-deco": [
        ("cshop-sticker-bongbong-drop", "3,900원 (정가 8,900원, 56% 할인) · 배송비 3,000원"),
        ("cshop-sticker-deco-riseall", "3,200원 (정가 4,000원, 20% 할인) · 배송비 3,500원"),
        ("cshop-sticker-deco-set-sanrio", "5,900원 (정가 8,900원, 33% 할인) · 배송비 3,000원"),
        ("cshop-sticker-pop-20p-sanrio", "13,900원 · 무료배송"),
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
    "pack-1217-19-pillow": {
        "verified_facts": [
            "2026-12-17 19:35~19:50 크리에이터샵(오늘의키티) 상품 목록 101종에서 직접 확인",
            "헬로키티 통통바디필로우(레드클래식): 32,000원 → 27,800원(13% 할인), 무료배송",
            "산리오 사각바디필로우(버블드림): 24,900원 → 19,900원(20% 할인), 배송비 3,000원",
            "산리오 원형바디필로우: 23,000원 → 19,800원(13% 할인), 배송비 3,000원",
            "헬로키티 얼굴쿠션(레드클래식): 25,000원 → 19,800원(20% 할인), 배송비 3,000원",
            "4종 모두 제휴 직링크 보유(네이버 쇼핑커넥트 4)",
        ],
        "source": "크리에이터샵(오늘의키티) 상품 목록 직접 열람 · 2026-12-17 19:30 확인",
        "revision_note": "2026-12-17 19:30 회차 신규 제작. 같은 날 01:00 놀이·여행, 04:00 키링·홈카페, 07:30 파우치·뷰티, 13:00 지갑·피규어와 겹치지 않는 '바디필로우·쿠션' 축. 12/16 겨울방(차렵이불)·크리스마스 인형(만두 쿠션)과도 상품이 다르다.",
    },
    "pack-1217-19-deco": {
        "verified_facts": [
            "2026-12-17 19:35~19:50 크리에이터샵(오늘의키티) 상품 목록 101종에서 직접 확인",
            "키티 핑크 봉봉 드롭 스티커 3D: 8,900원 → 3,900원(56% 할인), 배송비 3,000원",
            "라이즈올5 헬로키티 데코 스티커: 4,000원 → 3,200원(20% 할인), 배송비 3,500원",
            "산리오 다꾸 스티커 세트: 8,900원 → 5,900원(33% 할인), 배송비 3,000원",
            "산리오 팝 스티커 20P세트: 13,900원, 무료배송",
            "4종 모두 제휴 직링크 보유(네이버 쇼핑커넥트 4)",
        ],
        "source": "크리에이터샵(오늘의키티) 상품 목록 직접 열람 · 2026-12-17 19:30 확인",
        "revision_note": "2026-12-17 19:30 회차 신규 제작. 12/16 2027 다이어리 편(다이어리·북클립·거울빗)과 달리 스티커 단품 4종으로 구성했다.",
    },
}


def main() -> int:
    pack = json.loads(PACK.read_text(encoding="utf-8"))
    items = {i["id"]: i for i in json.loads(DATA.read_text(encoding="utf-8"))["items"]}
    OUT.mkdir(parents=True, exist_ok=True)

    for piece in pack["pieces"]:
        pid = piece["id"]
        (OUT / (pid + ".caption.txt")).write_text(piece["caption"], encoding="utf-8")

        prods = []
        for iid, price in PIECE_ITEMS[pid]:
            rec = items[iid]
            aff = rec.get("affiliate_links") or {}
            channel = next(iter(aff), None)
            if not channel:
                raise SystemExit("[x] 제휴 링크 없는 상품: %s" % iid)
            prods.append({
                "name": rec["title"],
                "price": price,
                "store": rec["store"],
                "link": aff[channel],
                "affiliate": CHANNEL[channel],
            })

        extra = META_EXTRA[pid]
        meta = {
            "item_id": pid,
            "title": piece["title"],
            "author": "피어갓 · 갓소이",
            "recommended_slot": piece["recommended_slot"],
            "growth_score": piece["growth_score"],
            "growth_reason": piece["growth_reason"],
            "slides": 6,
            "video": "%s.mp4 · 1080x1920 · 30fps · 14.4초(2.4초 × 6컷) · H.264 + "
                     "무음 방지 앰비언트 오디오(--ambient 0.05) · 커버 %s-cover.jpg" % (pid, pid),
            "caption_file": pid + ".caption.txt",
            "dm_keyword": piece["dm_keyword"],
            "theme": piece["category"] + " (" + piece["subtitle"] + ")",
            "template": piece["reel_template"],
            "products": prods,
            "verified_facts": extra["verified_facts"],
            "source": extra["source"],
            "revision_note": extra["revision_note"],
        }
        (OUT / (pid + ".meta.json")).write_text(
            json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
        print("wrote", pid, "caption", len(piece["caption"]), "chars · products", len(prods))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
