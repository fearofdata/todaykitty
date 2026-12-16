#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-16 19:30 회차 — 릴스 사이드카(캡션·meta) 생성.

렌더가 만드는 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-16-19.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-16"

PIECE_ITEMS = {
    "pack-1216-19-winterwear": [
        ("cshop-socks-winter-bed-sanrio", "3,000원 (배송비 3,500원)"),
        ("cp-kitty-wool-muffler", "1만 원대 후반 (19,900원)"),
        ("cp-sanrio-fur-slipper", "1만 원대 후반 (19,720원)"),
        ("cp-sanrio-knee-blanket", "1만 원대 (13,010원)"),
    ],
    "pack-1216-19-bathorganizer": [
        ("ohou-kitty-pedal-bin", "15,600원 (쿠폰가 14,664원)"),
        ("ohou-kitty-tissue-cover-red", "19,000원 · 무료배송"),
        ("cp-acm-kitty-rug", "1만 원대 (13,300원)"),
        ("cp-cpple-bath-slipper", "1만 원대 후반 (18,880원)"),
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

        meta = {
            "item_id": pid,
            "title": piece["title"],
            "author": "피어갓 · 갓소이",
            "recommended_slot": piece["recommended_slot"],
            "growth_score": piece["growth_score"],
            "growth_reason": piece["growth_reason"],
            "slides": 6,
            "video": "%s.mp4 · 1080x1920 · 30fps · 14.4초(2.4초 × 6컷) · H.264 + "
                     "무음 방지 앰비언트 오디오(평균 -45dB) · 커버 %s-cover.jpg" % (pid, pid),
            "caption_file": pid + ".caption.txt",
            "dm_keyword": piece["dm_keyword"],
            "theme": piece["category"] + " (" + piece["subtitle"] + ")",
            "template": piece["reel_template"],
            "products": prods,
            "verified_facts": [],
            "source": "오늘의집 상품 페이지(store.ohou.se/goods/4290699·4325227) · "
                      "쿠팡 상품 페이지 · 2026-12-16 19시 확인",
            "revision_note": "2026-12-16 19:30 회차 신규 제작. 같은 날 07:30(책상 수납·크리스마스 인형)·"
                             "13:00(겨울방 3종·2027 다이어리)과 소재가 겹치지 않는 '겨울 방한'·'욕실·현관 정리' 축으로 편성. "
                             "쿠팡 상품 페이지가 '사용권한 제한'으로 열리지 않아 쿠팡 상품은 범위 표기만 사용.",
        }
        if pid == "pack-1216-19-bathorganizer":
            meta["verified_facts"] = [
                "2026-12-16 19:40~19:45 오늘의집 상품 페이지 2건 직접 확인(가격·쿠폰가·배송비·도착 예정일·리뷰 수)",
                "페달 휴지통: 정가 22,000 → 15,600원(29%), 쿠폰가 14,664원, 배송비 3,000원 선결제, 오늘출발, 12/18 도착 예정, 리뷰 0, 스크랩 19",
                "티슈커버: 19,000원, 무료배송(제주 3,300원·도서산간 불가), 오늘출발, 12/18 도착 예정, 리뷰 0, 스크랩 86",
                "4종 모두 제휴 직링크 보유(오늘의집 2 · 쿠팡파트너스 2)",
            ]
        else:
            meta["verified_facts"] = [
                "수면양말은 크리에이터샵 등록가 3,000원·배송비 3,500원(12.12 등록)",
                "목도리·털 슬리퍼·무릎담요는 쿠팡 판매가가 수시로 바뀌어 영상·캡션 모두 범위 표기(12.12~15 확인)",
                "4종 모두 제휴 직링크 보유(쿠팡파트너스 3 · 네이버 쇼핑커넥트 1)",
            ]
        (OUT / (pid + ".meta.json")).write_text(
            json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
        print("wrote", pid, "caption", len(piece["caption"]), "chars · products", len(prods))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
