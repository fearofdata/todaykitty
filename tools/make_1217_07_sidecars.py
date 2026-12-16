#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 07:30 회차 — 릴스 사이드카(캡션·meta) 생성.

렌더가 만드는 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-17-07.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-17"

PIECE_ITEMS = {
    "pack-1217-07-pouch": [
        ("cshop-pouch-mesh-mini-kitty", "8,900원 (정가 10,000원, 11% 할인)"),
        ("cshop-pouch-pvc-large-kitty", "10,000원 (정가 12,000원, 16% 할인)"),
        ("cshop-pouch-star-pattern-kitty", "15,000원 (정가 17,000원, 11% 할인)"),
        ("cshop-pouch-foam-handle-kitty", "22,500원 (정가 24,500원, 8% 할인)"),
    ],
    "pack-1217-07-beauty": [
        ("cp-atess-hand-cream-3", "9,900원 (정가 12,900원, 23% 할인)"),
        ("cp-atess-sanrio-lipcare", "10,160원 (정가 12,900원, 21% 할인)"),
        ("cp-sanrio-hair-brush", "10,780원"),
        ("cp-kitty-hand-towel-4", "10,900원 (정가 50,000원, 78% 할인)"),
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
    "pack-1217-07-pouch": {
        "verified_facts": [
            "2026-12-17 07:40 크리에이터샵(오늘의키티) 상품 목록에서 직접 확인",
            "헬로키티 메쉬 미니 파우치: 10,000원 → 8,900원(11% 할인), 배송비 3,000원",
            "헬로키티 PVC 대용량 파우치: 12,000원 → 10,000원(16% 할인), 배송비 3,000원",
            "헬로키티 별패턴 파우치: 17,000원 → 15,000원(11% 할인), 배송비 3,000원",
            "헬로키티 폼 핸들 파우치: 24,500원 → 22,500원(8% 할인), 배송비 3,000원",
            "4종 모두 제휴 직링크 보유(네이버 쇼핑커넥트 4)",
        ],
        "source": "크리에이터샵(오늘의키티) 상품 목록 직접 열람 · 2026-12-17 07:40 확인",
        "revision_note": "2026-12-17 07:30 회차 신규 제작. 04:00 키링·홈카페, 01:00 겨울방학 놀이·연말 여행, 12/16 회차와 겹치지 않는 '파우치' 축으로 편성.",
    },
    "pack-1217-07-beauty": {
        "verified_facts": [
            "2026-12-12·12-15 쿠팡 상품 페이지에서 확인한 가격(12.17 재확인 시 쿠팡 상품 페이지 접근 403)",
            "아텍스 헬로키티 핸드크림 3개: 정가 12,900원 → 9,900원(23% 할인), 체리블러쉬향 50ml",
            "아텍스 산리오캐릭터즈 립케어 헬로키티: 정가 12,900원 → 10,160원(21% 할인), 4.5g 2개",
            "산리오 헬로키티 입체 헤어브러쉬: 10,780원, 혼합색상 1개",
            "헬로키티 핸드타월 4장 세트: 정가 50,000원 → 10,900원(78% 할인)",
            "4종 모두 제휴 직링크 보유(쿠팡파트너스 4)",
        ],
        "source": "쿠팡 상품 페이지 · 2026-12-12·12-15 확인",
        "revision_note": "2026-12-17 07:30 회차 신규 제작. 뷰티·손관리 축은 이전 회차에 없던 주제이며, 가격은 쿠팡 상품 페이지 12.12~12.15 확인분이라 캡션에 '12월 12~17일 사이 확인'으로 표기.",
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
