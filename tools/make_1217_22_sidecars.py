#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 22:00 회차 — 릴스 사이드카(캡션·meta) 생성.

렌더가 만든 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-17-22.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-17"

PIECE_ITEMS = {
    "pack-1217-22-stationery": [
        ("cshop-stationery-letter-set-kitty", "2,780원 · 배송비 3,000원"),
        ("cshop-clip-book-kitty", "6,800원 (정가 7,900원, 13% 할인) · 배송비 3,000원"),
        ("cshop-stationery-set-2-kitty", "39,800원 · 무료배송"),
        ("cshop-stationery-supply-set-kitty", "51,900원 · 무료배송"),
    ],
    "pack-1217-22-collab": [
        ("cshop-keyring-baggu-charm-mini-pouch", "39,500원 · 배송비 3,000원"),
        ("cshop-pouch-baggu-lunchbag-kitty", "53,200원 · 배송비 3,000원"),
        ("cshop-9090gal-kitty-keychain", "75,290원 · 무료배송"),
        ("cshop-9090-kitty-tote-bag", "79,630원 · 무료배송 (같은 날 19:30 85,330원 → 22:00 79,630원)"),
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
    "pack-1217-22-stationery": {
        "verified_facts": [
            "2026-12-17 22:10 크리에이터샵(오늘의키티) 상품 목록 101종에서 직접 확인",
            "산리오 헬로키티 편지지 세트 G: 2,780원, 배송비 3,000원",
            "헬로키티 클립 북클립: 7,900원 → 6,800원(13% 할인), 배송비 3,000원",
            "헬로키티 문구세트 2종: 39,800원, 무료배송",
            "헬로 키티 문구 학용품 선물 세트: 51,900원, 무료배송 (12.17 22:00 사이트 신규 등록)",
            "4종 모두 제휴 직링크 보유(네이버 쇼핑커넥트 4)",
        ],
        "source": "크리에이터샵(오늘의키티) 상품 목록 직접 열람 · 2026-12-17 22:00 확인",
        "revision_note": "2026-12-17 22:00 회차 신규 제작. 같은 날 01:00 놀이·여행, 04:00 키링·홈카페, 07:30 파우치·뷰티, 13:00 지갑·피규어, 19:30 필로우·다꾸와 겹치지 않는 '문구·학용품 선물' 축. 12/16 2027 다이어리 편(다이어리·거울빗)과도 상품이 다르다.",
    },
    "pack-1217-22-collab": {
        "verified_facts": [
            "2026-12-17 22:10 크리에이터샵(오늘의키티) 상품 목록 101종에서 직접 확인",
            "BAGGU 바쿠 헬로키티 참 키링 미니 파우치: 39,500원, 배송비 3,000원",
            "BAGGU 바쿠 런치백: 53,200원, 배송비 3,000원",
            "9090girl×HELLO KITTY Gal Kitty 키링: 75,290원, 무료배송",
            "9090 헬로키티 토트 백: 85,330원(19:30) → 79,630원(22:00), 무료배송",
            "4종 모두 제휴 직링크 보유(네이버 쇼핑커넥트 4)",
        ],
        "source": "크리에이터샵(오늘의키티) 상품 목록 직접 열람 · 2026-12-17 22:00 확인",
        "revision_note": "2026-12-17 22:00 회차 신규 제작. 브랜드 콜라보 축으로 묶었고, 9090 토트 백 가격 인하(19:30 85,330원 → 22:00 79,630원)가 이번 회차 새 정보. 12/17 01:00 여행 편(레디백·캔버스 토트백)과는 상품이 다르다.",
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
