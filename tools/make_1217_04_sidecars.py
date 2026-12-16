#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 04:00 회차 — 릴스 사이드카(캡션·meta) 생성.

렌더가 만드는 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-17-04.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-17"

PIECE_ITEMS = {
    "pack-1217-04-keyring": [
        ("cshop-keyring-bee-costume-kitty", "5,900원"),
        ("cshop-keyring-bottle-waterball-kitty", "8,900원 (정가 9,900원, 10% 할인)"),
        ("cshop-keyring-wood-tanning-kitty", "9,900원 (정가 15,900원, 37% 할인)"),
        ("cshop-doll-princess-keyring", "14,900원 (정가 20,000원, 25% 할인)"),
    ],
    "pack-1217-04-homecafe": [
        ("cshop-cup-straw-kitty-250", "6,800원 (정가 8,500원, 20% 할인)"),
        ("cshop-tumbler-steel-350-kitty", "21,600원 (정가 30,000원, 28% 할인)"),
        ("cshop-mug-ceramic-kitty", "25,600원 (정가 28,200원, 9% 할인)"),
        ("cshop-mugbottle-puppyballoon", "29,000원 (정가 35,000원, 17% 할인)"),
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
    "pack-1217-04-keyring": {
        "verified_facts": [
            "2026-12-17 04:15~04:35 크리에이터샵(오늘의키티) 상품 목록·검색에서 직접 확인",
            "헬로키티 키링 벌꿀 코스튬(국내 라이선스 8cm): 5,900원, 배송비 3,000원",
            "산리오 키티 보틀 워터볼 키링: 9,900원 → 8,900원(10% 할인), 배송비 3,500원",
            "우드 태닝키티 인형 키링: 15,900원 → 9,900원(37% 할인), 배송비 3,000원",
            "헬로키티 프린세스 인형 키링: 20,000원 → 14,900원(25% 할인), 배송비 3,000원",
            "크리에이터샵 상품 수 82개 = data.json 크리에이터샵 82종 — 오늘 신규 등록 상품 없음",
            "4종 모두 제휴 직링크 보유(네이버 쇼핑커넥트 4)",
        ],
        "source": "크리에이터샵(오늘의키티) 상품 목록·검색 직접 열람 · 2026-12-17 04시 확인",
        "revision_note": "2026-12-17 04:00 회차 신규 제작. 같은 날 01:00 회차(겨울방학 집콕 놀이·연말 여행/기내)와 12/16 회차(책상 수납·크리스마스 인형·겨울방·2027 다이어리·겨울 방한·욕실·폰꾸·홈파티 식기)와 겹치지 않는 '키링·가방고리' 축으로 편성.",
    },
    "pack-1217-04-homecafe": {
        "verified_facts": [
            "2026-12-17 04:15~04:35 크리에이터샵(오늘의키티) 상품 목록·검색에서 직접 확인",
            "헬로키티 컵앤스트로 250ml(뚜껑·손잡이·빨대): 8,500원 → 6,800원(20% 할인), 배송비 3,000원",
            "헬로키티 이중 스텐 텀블러 350ml: 30,000원 → 21,600원(28% 할인), 무료배송",
            "헬로키티 도자기 머그잔: 28,200원 → 25,600원(9% 할인), 배송비 2,500원",
            "산리오 퍼피벌룬 스텐 머그보틀: 35,000원 → 29,000원(17% 할인), 배송비 3,000원",
            "전자레인지·식기세척기 사용 가능 여부는 상품 페이지에서 확인하도록 캡션에 안내 — 단정하지 않음",
            "4종 모두 제휴 직링크 보유(네이버 쇼핑커넥트 4)",
        ],
        "source": "크리에이터샵(오늘의키티) 상품 목록·검색 직접 열람 · 2026-12-17 04시 확인",
        "revision_note": "2026-12-17 04:00 회차 신규 제작. 'split_compare' 템플릿은 4종에서 가격표 행이 상품명 없이 겹쳐 보여 'dynamic_zoom'으로 바꿔 다시 렌더했다. 12/16 홈파티 식기(접시·커트러리)와 다른 '컵·텀블러' 축.",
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
                     "무음 방지 앰비언트 오디오(평균 -45.2dB) · 커버 %s-cover.jpg" % (pid, pid),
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
