#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-16 22:00 회차 — 릴스 사이드카(캡션·meta) 생성.

렌더가 만드는 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-16-22.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-16"

PIECE_ITEMS = {
    "pack-1216-22-phonegear": [
        ("cshop-griptok-magsafe-kitty", "18,400원 (정가 21,400원)"),
        ("cshop-griptok-wink-kitty-magsafe", "19,900원"),
        ("cshop-case-card-magsafe-kitty", "22,000원"),
        ("cp-sanrio-magsafe-powerbank", "3만 원대 (35,250원)"),
    ],
    "pack-1216-22-tableware": [
        ("ohou-kitty-vintage-brunch-set", "24,900원 (쿠폰가 21,165원)"),
        ("ohou-kitty-cutlery-set", "22,900원 (쿠폰가 19,465원)"),
        ("cp-dainiz-cereal-bowl", "8,960원"),
        ("cshop-chopsticks-bamboo-mashugumi-kitty", "6,510원"),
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
    "pack-1216-22-phonegear": {
        "verified_facts": [
            "2026-12-16 22:00~22:10 크리에이터샵 상품 페이지 3건 직접 확인(가격·할인·배송비·리뷰·발송 예정일·기종 옵션)",
            "스토리너스 맥세이프 그립톡: 18,400원(21,400원→14% 할인), 리뷰 115개·평점 4.81, 배송비 3,000원(3만 원 이상 무료), 12.17(목) 발송·12.19(토) 도착 확률 93%",
            "빅쏘갤러리 윙크 키티 그립톡: 19,900원, 리뷰 1개·평점 5.0, 배송비 3,000원(5만 원 이상 무료), 12.17(목) 발송·12.18(금) 도착 확률 90%",
            "빅쏘갤러리 빼꼼 키티 카드지갑 케이스: 22,000원, 아이폰 17·16·15 계열 12개 기종 옵션, 리뷰 0, 12.18(금) 도착 확률 90%",
            "쿠팡 보조배터리는 12.12 확인 기준(35,250원·11% 할인) — 쿠팡 상품 페이지가 사용권한 제한으로 열리지 않아 범위 표기만 사용",
            "4종 모두 제휴 직링크 보유(네이버 쇼핑커넥트 3 · 쿠팡파트너스 1)",
        ],
        "source": "크리에이터샵 상품 페이지 3건 직접 열람 · 쿠팡 상품 페이지(12.12 확인) · 2026-12-16 22시 확인",
        "revision_note": "2026-12-16 22:00 회차 신규 제작. 같은 날 07:30(책상 수납·크리스마스 인형)·13:00(겨울방·2027 다이어리)·19:30(겨울 방한·욕실·현관 정리)·뮤즈 06:42(시마무라·키디랜드), 전날 12/15(파우치·뷰티·텀블러머그·키링)와 겹치지 않는 '폰꾸·맥세이프' 축으로 편성.",
    },
    "pack-1216-22-tableware": {
        "verified_facts": [
            "2026-12-16 22:00~22:15 오늘의집 상품 페이지 2건 직접 확인(가격·쿠폰가·배송비·도착 예정일·리뷰)",
            "보퀴진 빈티지 브런치 1인세트: 24,900원(35,000원→28% 할인), 쿠폰가 21,165원, 무료배송, 12/18(금) 이내 도착 예정, 리뷰 26개·평점 4.7, 머그 1P+플레이트 1P",
            "보퀴진 수저세트+수저받침: 22,900원(30,000원→23% 할인), 쿠폰가 19,465원, 무료배송, 12/17 순차출고·12/22(화) 이내 도착 예정, 리뷰 4개·평점 5.0, 수저+젓가락+받침 3피스",
            "코렐 애플가든 삼절접시는 12.16 오늘의집에서 일시 판매정지 상태라 이번 편성에서 제외",
            "크리에이터샵 마슈구미 대나무젓가락: 6,510원(6,580원→1% 할인), 배송비 3,000원, 리뷰 0",
            "쿠팡 시리얼볼은 12.15 확인 기준(8,960원·36% 할인)",
            "4종 모두 제휴 직링크 보유(오늘의집 2 · 쿠팡파트너스 1 · 네이버 쇼핑커넥트 1)",
        ],
        "source": "오늘의집 상품 페이지 2건 직접 열람(store.ohou.se/goods/3094018·4187616) · 크리에이터샵 · 쿠팡 · 2026-12-16 22시 확인",
        "revision_note": "2026-12-16 22:00 회차 신규 제작. 같은 날 07:30·13:00·19:30과 겹치지 않는 '연말 홈파티 식기' 축으로 편성. 오늘의집 코렐 삼절접시가 일시 판매정지로 확인돼 편성에서 빼고 마슈구미 젓가락을 넣었다.",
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
                     "무음 방지 앰비언트 오디오(평균 -45.3dB) · 커버 %s-cover.jpg" % (pid, pid),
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
