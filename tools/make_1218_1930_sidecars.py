#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 19:30 회차 — 릴스 사이드카(캡션·meta) 생성.

렌더가 만든 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-18-1930.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-18"

PIECE_ITEMS = {
    "pack-1218-1930-room": [
        ("cp-kitty-moodlight-tv", "TV 오브제 무드등 · 쿠팡"),
        ("cp-kitty-hinoki-diffuser", "히노끼 레더 디퓨저 200ml · 쿠팡"),
        ("cp-rokiki-kitty-rug", "키티 침대 카펫 · 쿠팡"),
        ("gmarket-kitty-clover-cushion-blanket", "네잎클로버 쿠션 담요 · G마켓"),
    ],
    "pack-1218-1930-case": [
        ("cshop-case-iphone16-pro-kitty", "아이폰16 프로 케이스 (헬로키티) · 네이버(크리에이터샵)"),
        ("cp-sanrio-magsafe-case", "맥세이프 마그네틱 케이스 · 쿠팡"),
        ("cp-tyreus-kitty-glass-film", "키티 잠금화면 강화유리 필름 · 쿠팡"),
        ("cshop-case-airpods-kitty-keyring", "에어팟 케이스 + 키링 세트 · 네이버(크리에이터샵)"),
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
    "pack-1218-1930-room": {
        "verified_facts": [
            "네 상품 모두 2026-12-18까지 확보해 둔 제휴 직링크·실물 사진을 그대로 사용(2026-12-18 링크 유효성만 확인)",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "키티 TV 오브제 무드등 — 쿠팡 제휴 링크 · 핑크 · TV 모양 프레임 안에 키티 방이 들어간 오브제 무드등",
            "플르부아 헬로키티 히노끼 레더 디퓨저 200ml — 쿠팡 제휴 링크 · 200ml · 히노끼 레더 향",
            "Rokiki 키티 침대 카펫 — 쿠팡 제휴 링크 · 침대 가장자리 카펫 · 플러시 매트",
            "헬로키티 캐릭터 네잎클로버 쿠션 담요 161564 — G마켓 제휴 링크 · 쿠션 겸 담요 · 배송비 별도",
        ],
        "source": "쿠팡·G마켓 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-18 19:30 확인",
        "revision_note": "2026-12-18 19:30 회차 신규 제작. 같은 날 이전 회차(키티헤어·키티충전·키티키보드·키티데스크·키티이불·키티방석·키티리스·키티파티·키티타월·키티키즈·키티머그·키티부록)와 최근 키워드(놀이·여행·키링·홈카페·파우치·뷰티·지갑·피규어·필로우·다꾸·문구·콜라보·식기·폰꾸·방한·욕실·수납·다이어리·텀블러·인형)와 겹치지 않는 '겨울밤 방꾸' 축. 최근 2주 릴스에 쓰지 않은 상품만 배치.",
    },
    "pack-1218-1930-case": {
        "verified_facts": [
            "네 상품 모두 2026-12-18까지 확보해 둔 제휴 직링크·실물 사진을 그대로 사용(2026-12-18 링크 유효성만 확인)",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "아이폰16 프로 케이스 (헬로키티) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 아이폰16 프로용 · 맥세이프 링 · 투명",
            "산리오 맥세이프 마그네틱 케이스 — 쿠팡 제휴 링크 · 맥세이프 자석 · 대표 사진은 키티 디자인",
            "TYREUS 키티 잠금화면 강화유리 필름 — 쿠팡 제휴 링크 · 아이폰17 프로맥스 호환 · 지문방지 · 잠금화면 키티 얼굴",
            "키티 에어팟 케이스 (프로3·전기종 키링 세트) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 에어팟 프로3까지 · 키링 세트",
        ],
        "source": "크리에이터샵(오늘의키티)·쿠팡 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-18 19:30 확인",
        "revision_note": "2026-12-18 19:30 회차 신규 제작. 최근 회차의 그립톡·카드지갑·보조배터리(폰꾸)와 겹치지 않는 '아이폰 케이스·필름·에어팟 케이스' 축. 최근 2주 릴스에 쓰지 않은 상품만 배치.",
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
