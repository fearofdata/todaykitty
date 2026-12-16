#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 01:00 회차 — 릴스 사이드카(캡션·meta) 생성.

렌더가 만드는 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-17-01.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-17"

PIECE_ITEMS = {
    "pack-1217-01-winterplay": [
        ("cshop-doll-finger-puppet-set", "12,900원 (정가 16,000원, 19% 할인)"),
        ("cp-kitty-glassdeco-winter", "6,370원"),
        ("cp-kitty-squishy", "5,850원 (정가 5,950원)"),
        ("cp-otamatone-kitty", "24,990원 (정가 27,800원, 10% 할인)"),
    ],
    "pack-1217-01-travel": [
        ("cshop-bag-mini-strap-ready", "19,200원 (정가 24,000원, 20% 할인)"),
        ("cshop-bottle-one-touch-480", "13,700원 (정가 19,320원, 29% 할인)"),
        ("cp-kitty-travel-cup", "11,000원"),
        ("cp-kitty-canvas-tote", "12,900원 (정가 50,000원)"),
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
    "pack-1217-01-winterplay": {
        "verified_facts": [
            "2026-12-17 01:00~01:15 크리에이터샵(오늘의키티) 상품 목록에서 직접 확인",
            "산리오 손가락 인형 세트: 16,000원 → 12,900원(19% 할인), 배송비 3,000원, 12월 17일 일괄 배송",
            "쿠팡 글라스데코는 12.15 확인 기준 6,370원(로켓배송 · 유리·거울용 4색 세트)",
            "쿠팡 말랑이 스퀴시는 12.12 확인 기준 5,850원(정가 5,950원 → 1% 할인, 빅사이즈 1개)",
            "쿠팡 오타마톤은 12.15 확인 기준 24,990원(정가 27,800원 → 10% 할인, 헬로키티 1691 옵션)",
            "쿠팡 상품 페이지는 2026-12-17 01시 이 환경에서 403으로 열리지 않아 가격을 다시 확인하지 못했다 — 확인일을 그대로 표기",
            "4종 모두 제휴 직링크 보유(네이버 쇼핑커넥트 1 · 쿠팡파트너스 3)",
        ],
        "source": "크리에이터샵(오늘의키티) 상품 목록 직접 열람 · 쿠팡 제휴 상품(12.12·12.15 확인) · 2026-12-17 01시 확인",
        "revision_note": "2026-12-17 01:00 회차 신규 제작. 12/16 회차(책상 수납·크리스마스 인형·겨울방·2027 다이어리·겨울 방한·욕실·현관 정리·폰꾸·홈파티 식기)와 겹치지 않는 '겨울방학 집콕 놀이' 축으로 편성.",
    },
    "pack-1217-01-travel": {
        "verified_facts": [
            "2026-12-17 01:00~01:15 크리에이터샵(오늘의키티) 상품 목록에서 직접 확인",
            "헬로키티 산리오 미니 스트랩 레디백: 24,000원 → 19,200원(20% 할인), 배송비 3,000원, 기내용 보조가방",
            "산리오 캐릭터즈 원터치 어깨끈물통 480ml: 19,320원 → 13,700원(29% 할인), 배송비 3,000원",
            "쿠팡 여행용 양치컵은 12.12 확인 기준 11,000원(휴대용 1PCS)",
            "쿠팡 캔버스 토트백은 12.12 확인 기준 12,900원(정가 50,000원, 대용량 숄더백)",
            "쿠팡 상품 페이지는 2026-12-17 01시 이 환경에서 403으로 열리지 않아 가격을 다시 확인하지 못했다 — 확인일을 그대로 표기",
            "4종 모두 제휴 직링크 보유(네이버 쇼핑커넥트 2 · 쿠팡파트너스 2)",
        ],
        "source": "크리에이터샵(오늘의키티) 상품 목록 직접 열람 · 쿠팡 제휴 상품(12.12 확인) · 2026-12-17 01시 확인",
        "revision_note": "2026-12-17 01:00 회차 신규 제작. 12/16 회차와 겹치지 않는 '연말 여행·기내' 축으로 편성. 같은 새벽에 산리오 윈터엔젤(일본 12.17 발매)은 국내 제휴 링크가 없어 릴스 대신 저장형 카드뉴스·아카이브로 다뤘다.",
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
                     "무음 방지 앰비언트 오디오(평균 -45.4dB) · 커버 %s-cover.jpg" % (pid, pid),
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
