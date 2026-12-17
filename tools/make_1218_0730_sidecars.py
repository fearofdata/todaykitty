#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 07:30 회차 — 릴스 사이드카(캡션·meta) 생성.

렌더가 만든 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-18-0730.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-18"

PIECE_ITEMS = {
    "pack-1218-0730-towel": [
        ("cshop-towel-bath-60x120-kitty", "바스타월 60×120cm · 네이버(크리에이터샵)"),
        ("cshop-towel-hand-5p-kitty", "소프트 핸드타올 5P · 네이버(크리에이터샵) · 디자인 선택"),
        ("cshop-towel-bath-summer-days", "서머 데이즈 바스타올 · 네이버(크리에이터샵)"),
    ],
    "pack-1218-0730-kids": [
        ("cshop-umbrella-clear-kids-kitty", "어린이 투명 우산 · 네이버(크리에이터샵)"),
        ("cshop-socks-junior-5set-sanrio", "주니어 양말 5켤레 세트 · 네이버(크리에이터샵) · 디자인 선택"),
        ("cshop-lunchbox-kitty", "헬로키티 도시락통 360ml · 네이버(크리에이터샵)"),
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
    "pack-1218-0730-towel": {
        "verified_facts": [
            "세 상품 모두 2026-12-17 크리에이터샵(오늘의키티) 확인분의 네이버 쇼핑커넥트 제휴 직링크·실물 사진을 그대로 사용(2026-12-18 링크 HTTP 200 확인)",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 바스타월 60x120cm — 크리에이터샵 네이버 제휴 링크",
            "산리오 소프트 핸드타올 5P (헬로키티) — 크리에이터샵 네이버 제휴 링크 · 5종 캐릭터 중 디자인 선택 상품",
            "헬로키티 서머 데이즈 바스타올 — 크리에이터샵 네이버 제휴 링크 · 여름 키티 일러스트의 대형 바스타올",
        ],
        "source": "크리에이터샵(오늘의키티) 공개 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-18 07:30 확인",
        "revision_note": "2026-12-18 07:30 회차 신규 제작. 같은 날 이전 회차(키티헤어·키티충전·키티키보드·키티데스크·키티이불·키티방석·키티리스·키티파티)와 최근 키워드(놀이·여행·키링·홈카페·파우치·뷰티·지갑·피규어·필로우·다꾸·문구·콜라보·식기·폰꾸·방한·욕실·수납·다이어리·텀블러·인형)와 겹치지 않는 '타월·수건' 축.",
    },
    "pack-1218-0730-kids": {
        "verified_facts": [
            "세 상품 모두 2026-12-17 크리에이터샵(오늘의키티) 확인분의 네이버 쇼핑커넥트 제휴 직링크·실물 사진을 그대로 사용(2026-12-18 링크 HTTP 200 확인)",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 어린이 투명 우산 — 크리에이터샵 네이버 제휴 링크",
            "산리오 주니어 양말 5켤레 세트 (200~230mm) — 크리에이터샵 네이버 제휴 링크 · 캐릭터 선택 상품",
            "헬로키티 도시락통 360ml — 크리에이터샵 네이버 제휴 링크 · 1단 · 전자레인지 사용 가능 · 리뷰 36건 평점 4.94 (12.17 확인)",
        ],
        "source": "크리에이터샵(오늘의키티) 공개 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-18 07:30 확인",
        "revision_note": "2026-12-18 07:30 회차 신규 제작. 최근 회차에서 다룬 아동·문구·식기 상품과 겹치지 않는 '어린이·키즈' 축.",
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
