#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 01:00 회차 — 릴스 사이드카(캡션·meta) 생성.

렌더가 만든 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 이번 회차부터 기재하지 않는다(2026-12-18 원칙) — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-18-01.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-18"

PIECE_ITEMS = {
    "pack-1218-01-hair": [
        ("cp-sanrio-hair-brush", "입체 헤어브러쉬 · 쿠팡"),
        ("cp-kitty-ribbon-hairpin", "리본 머리핀 · 쿠팡"),
        ("cshop-comb-folding-mirror-kitty", "접이식 거울빗 · 네이버(크리에이터샵) · 디자인 선택"),
    ],
    "pack-1218-01-charge": [
        ("cp-kitty-watch-dock", "애플워치 충전 거치대 · 쿠팡"),
        ("cp-kitty-watch-strap", "애플워치 키티 스트랩 · 쿠팡"),
        ("cp-sanrio-cable-protector", "케이블 프로텍터 · 쿠팡 · 헬로키티 디자인 선택"),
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
    "pack-1218-01-hair": {
        "verified_facts": [
            "세 상품 모두 2026-12-17까지 확보해 둔 제휴 직링크·실물 사진을 그대로 사용(이번 회차 링크 유효성만 확인)",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "산리오 헬로키티 입체 헤어브러쉬 — 쿠팡 제휴 링크",
            "헬로키티 리본 머리핀 — 쿠팡 제휴 링크",
            "산리오 접이식 거울빗 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 캐릭터 선택 상품",
        ],
        "source": "크리에이터샵(오늘의키티)·쿠팡 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-18 01:00 확인",
        "revision_note": "2026-12-18 01:00 회차 신규 제작. 최근 회차 키워드(놀이·여행·키링·홈카페·파우치·뷰티·지갑·피규어·필로우·다꾸·문구·콜라보·방한·욕실·폰꾸·식기·수납·다이어리·텀블러)와 겹치지 않는 '헤어·리본' 축.",
    },
    "pack-1218-01-charge": {
        "verified_facts": [
            "세 상품 모두 2026-12-17까지 확보해 둔 쿠팡 제휴 직링크·실물 사진을 그대로 사용(이번 회차 링크 유효성만 확인)",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "키티 애플워치 충전 거치대 — 쿠팡 제휴 링크",
            "밴드톡 애플워치 키티 스트랩 세트 — 쿠팡 제휴 링크",
            "산리오 키티 케이블 프로텍터 — 쿠팡 제휴 링크",
            "판매 페이지 사진이 마이멜로디 디자인인 무선충전 패드는 캐릭터 혼동을 막기 위해 제외",
        ],
        "source": "크리에이터샵(오늘의키티)·쿠팡 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-18 01:00 확인",
        "revision_note": "2026-12-18 01:00 회차 신규 제작. 폰꾸(그립톡·카드지갑·보조배터리)와 상품이 겹치지 않는 '충전·케이블' 축.",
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
        meta = {
            "item_id": pid,
            "title": piece["title"],
            "author": "피어갓 · 갓소이",
            "recommended_slot": piece["recommended_slot"],
            "growth_score": piece["growth_score"],
            "growth_reason": piece["growth_reason"],
            "slides": 5 if len(prods) == 3 else 6,
            "video": "%s.mp4 · 1080x1920 · 30fps · %s(2.4초 × %d컷) · H.264 + "
                     "무음 방지 앰비언트 오디오(--ambient 0.05) · 커버 %s-cover.jpg"
                     % (pid, "12.0초" if len(prods) == 3 else "14.4초",
                        (5 if len(prods) == 3 else 6), pid),
            "caption_file": pid + ".caption.txt",
            "dm_keyword": piece["dm_keyword"],
            "theme": piece["category"] + " (" + piece["subtitle"] + ")",
            "template": piece["reel_template"],
            "price_note": "2026-12-18 원칙에 따라 가격 미기재 — 판매처에서 확인",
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
