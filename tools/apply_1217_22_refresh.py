#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 22:00 회차 — data.json 갱신.

무엇을 하나 (2026-12-17 22:10~22:20 직접 확인)
1) 크리에이터샵 상품 목록 101종 재확인(22:10).
   - 상품 수 101종 그대로(19:30과 동일) → 신규 등록 0건.
   - 가격 변동 1건: 65번 `9090 헬로키티 토트 백` 85,330원 → 79,630원(무료배송).
   - 19:30 스캔과 101종 1:1 대조, 나머지 100종 가격·배송비 변동 0건.
2) 할인율 표기 5건 정정 — 크리에이터샵 상품 카드에 적힌 %와 자체 계산값이 어긋난 것.
   - 산리오 캐릭터 양말 기획전 49% → 48%
   - 산리오 주니어 양말 5켤레 세트 55% → 54%
   - 헬로키티 클립 북클립 14% → 13%
   - 헬로키티 화장품 파우치 S·M 3% → 2%
   - 아이폰16 프로 케이스 18% → 17%
3) 신규 상품 1건 등록: `헬로 키티 문구 학용품 선물 세트`(51,900원·무료배송, 100번).

    python3 tools/apply_1217_22_refresh.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
IMG_SRC = ROOT.parent / "work" / "img2200" / "stationery.jpg"
IMG_DST = ROOT / "assets" / "items" / "cshop-stationery-supply-set-kitty.jpg"

NEW = {
    "id": "cshop-stationery-supply-set-kitty",
    "date": "2026-12-17",
    "date_label": "상시 판매 · 12.17 22:00 확인",
    "badge": "신상",
    "category": "크리에이터샵",
    "title": "헬로 키티 문구 학용품 선물 세트 (필통·볼펜·칫솔)",
    "subtitle": "51,900원 · 무료배송 · 졸업·입학 선물 세트",
    "image": "./assets/items/cshop-stationery-supply-set-kitty.jpg?v=2026121722",
    "imageCredit": "네이버 크리에이터샵",
    "store": "크리에이터샵",
    "price": "51,900원",
    "icon": "🎒",
    "link": "https://cshop.naver.com/todaykitty",
    "link_label": "크리에이터샵에서 보기",
    "affiliate_links": {
        "naver": "https://brandconnect.naver.com/affiliates/1028783900395841?channelProductNo=12987495352&ac=crtshp&cid=1027120044737248&t=AWsj3iQAA6YpBWiC4AAAAAMGHXO4CCjpWJceLGQ"
    },
    "search_keyword": "헬로 키티 문구 학용품 선물 세트",
    "coupang_keyword": "산리오 헬로키티 문구세트 학용품 선물세트",
    "tags": ["문구", "학용품", "선물세트", "졸업", "입학", "새학기"],
    "sale_method": "온라인 판매",
    "sale_note": "2026-12-17 22:00 크리에이터샵 신규 등록 · 쇼핑 커넥트 제휴 링크",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [
        {
            "name": "헬로 키티 문구 학용품 선물 세트",
            "released": "12.17 22:00 확인",
            "price": "51,900원",
            "channel": "크리에이터샵",
        }
    ],
    "channels": [
        {"label": "네이버 크리에이터샵 (오늘의키티)", "url": "https://cshop.naver.com/todaykitty"}
    ],
    "stock_guide": {
        "app": "네이버 크리에이터샵",
        "steps": [
            "오늘의키티 크리에이터샵에서 상품 카드를 눌러 판매처로 이동",
            "이동한 판매처에서 옵션·배송비·재고를 확인",
            "가격은 판매처 사정에 따라 달라질 수 있어 결제 직전 금액을 확인",
        ],
        "tip": "크리에이터샵을 거쳐 구매하면 같은 상품도 오늘의키티에 수수료가 적립됩니다. 가격은 원래 판매처와 같습니다.",
    },
    "specs": [
        ["가격", "51,900원"],
        ["배송비", "무료배송"],
        ["판매처", "네이버 크리에이터샵 (오늘의키티)"],
        ["상품명(원문)", "헬로 키티 문구 학용품 선물 세트 산리오 굿즈 졸업 입학 신학기 새학기 필통 볼펜 칫솔"],
        ["비고", "네이버 쇼핑커넥트 제휴 링크로 연결"],
    ],
    "content_type": "sale",
    "note": "2026-12-17 22:00 네이버 크리에이터샵(오늘의키티) 공개 상품 목록에서 확인한 가격·구성입니다. 필통·볼펜·칫솔이 함께 들어간 학용품 선물 세트로, 졸업·입학·새학기 선물로 쓰기 좋습니다. 옵션 구성과 배송비·재고는 판매처 사정에 따라 달라질 수 있습니다.",
}

# 크리에이터샵 카드에 적힌 할인율로 맞춘다 (자체 계산값과 1%p 어긋난 것들)
PCT_FIX = {
    "cshop-socks-fashion-sanrio": ("정가 4,900원에서 49% 할인", "정가 4,900원에서 48% 할인"),
    "cshop-socks-junior-5set-sanrio": ("정가 21,900원에서 55% 할인", "정가 21,900원에서 54% 할인"),
    "cshop-clip-book-kitty": ("정가 7,900원에서 14% 할인", "정가 7,900원에서 13% 할인"),
    "cshop-pouch-cosmetic-kitty": ("정가 14,900원에서 3% 할인", "정가 14,900원에서 2% 할인"),
    "cshop-case-iphone16-pro-kitty": ("정가 23,000원에서 18% 할인", "정가 23,000원에서 17% 할인"),
}


def main() -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    items = data["items"]
    ids = {i["id"] for i in items}
    changed = []

    # 1) 9090 토트 백 가격 갱신
    for it in items:
        if it["id"] != "cshop-9090-kitty-tote-bag":
            continue
        before = it["price"]
        if before == "79,630원":
            raise SystemExit("[!] 이미 79,630원")
        it["price"] = "79,630원"
        it["subtitle"] = "79,630원 · 무료배송 · 9090girl 콜라보"
        it["date_label"] = "상시 판매 · 12.17 22:00 확인"
        it["sale_note"] = "2026-12-17 22:00 크리에이터샵 재확인 · 무료배송 (같은 날 19:30 85,330원 → 79,630원)"
        if it.get("price_table"):
            it["price_table"][0]["price"] = "79,630원"
            it["price_table"][0]["released"] = "12.17 22:00 확인"
        for row in it.get("specs", []):
            if row[0] == "가격":
                row[1] = "79,630원"
        changed.append(("price", it["id"], before, it["price"]))

    # 2) 할인율 표기 정정
    for it in items:
        fix = PCT_FIX.get(it["id"])
        if not fix:
            continue
        old, new = fix
        assert old in it["subtitle"], (it["id"], it["subtitle"])
        it["subtitle"] = it["subtitle"].replace(old, new)
        changed.append(("pct", it["id"], old, new))

    # 3) 신규 상품 등록
    if NEW["id"] in ids:
        raise SystemExit("[x] 이미 있는 id: %s" % NEW["id"])
    IMG_DST.write_bytes(IMG_SRC.read_bytes())
    items.insert(0, NEW)
    changed.append(("add", NEW["id"], "", NEW["title"]))

    data["updated"] = "2026-12-17"
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("items", len(items))
    for c in changed:
        print("  ", c)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
