#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-19 01:00 회차 — 릴스 사이드카(캡션·meta) 생성.

렌더가 만든 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-19-01.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-19"

PIECE_ITEMS = {
    "pack-1219-01-dollkeyring": [
        ("cshop-doll-sound-blush-kitty", "볼빨간 사운드 인형 · 네이버(크리에이터샵)"),
        ("cshop-keyring-doll-houndstooth", "하운드투스 인형 키링 · 패턴 선택 · 네이버(크리에이터샵)"),
        ("cp-lucatan-figure-keyring", "루카탄 피규어 키링 · 쿠팡"),
        ("cp-duroma-keycap-keyring", "더루마 LED 키캡키링 · 쿠팡"),
    ],
    "pack-1219-01-storage": [
        ("cp-kitty-storage-box", "KT 수납정리함 (핑크) · 쿠팡"),
        ("cp-bunnyland-wipes-case", "물티슈 케이스 · 쿠팡"),
        ("cshop-pouch-cosmetic-large-purple", "대용량 화장품파우치 (퍼플) · 네이버(크리에이터샵)"),
        ("cshop-pouch-multi-daithouse-kitty", "다잇하우스 멀티 파우치 (레드·블랙) · 네이버(크리에이터샵)"),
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
    "pack-1219-01-dollkeyring": {
        "verified_facts": [
            "네 상품 모두 2026-12-17까지 확보해 둔 제휴 직링크·실물 사진을 그대로 사용(이번 회차 링크 유효성만 확인)",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "산리오 볼빨간 헬로키티 사운드 인형 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크",
            "키티 인형 키링 (하운드투스 패턴) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 하운드투스·타탄 체크·도트 패턴 선택",
            "루카탄 헬로키티 피규어 키링 — 쿠팡 제휴 링크 · 빨간 리본 키티 피규어 + HELLO KITTY 스트랩",
            "더루마 LED 키캡키링 (키티 2구) — 쿠팡 제휴 링크 · 키캡 모양 몸체 위에 키티 피규어, LED 점등",
        ],
        "source": "크리에이터샵(오늘의키티)·쿠팡 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-19 01:00 확인",
        "revision_note": "2026-12-19 01:00 회차 신규 제작. 최근 2주 릴스에 쓰지 않은 상품만 배치한 '인형·키링' 축. 같은 날 22:00의 카드지갑·미니 파우치 편과 상품이 겹치지 않는다.",
    },
    "pack-1219-01-storage": {
        "verified_facts": [
            "네 상품 모두 2026-12-17까지 확보해 둔 제휴 직링크·실물 사진을 그대로 사용(이번 회차 링크 유효성만 확인)",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 KT 수납정리함 (핑크) — 쿠팡 제휴 링크",
            "바니랜드 헬로키티 물티슈 케이스 — 쿠팡 제휴 링크",
            "헬로키티 대용량 화장품파우치 (퍼플) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크",
            "다잇하우스 헬로키티 멀티 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 레드·블랙",
        ],
        "source": "크리에이터샵(오늘의키티)·쿠팡 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-19 01:00 확인",
        "revision_note": "2026-12-19 01:00 회차 신규 제작. 최근 2주 릴스에 쓰지 않은 상품만 배치한 '수납·정리' 축. 같은 날 22:00의 미니 파우치 편과는 크기·용도가 다른 수납·정리 축이라 상품이 겹치지 않는다.",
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
            "slides": 6 if len(prods) == 4 else 5,
            "video": "%s.mp4 · 1080x1920 · 30fps · %s(2.4초 × %d컷) · H.264 + "
                     "무음 방지 앰비언트 오디오(--ambient 0.05) · 커버 %s-cover.jpg"
                     % (pid, "14.4초" if len(prods) == 4 else "12.0초",
                        (6 if len(prods) == 4 else 5), pid),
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
