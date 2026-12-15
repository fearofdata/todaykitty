#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-15 네이버 크리에이터샵(오늘의키티)에 새로 등록된 파우치·가방류 10종을 data.json에 추가한다.

왜 필요한가
- 오늘 크리에이터샵 상품이 73개 → 83개로 늘었는데(사용자 확인, 2026-12-15), todaykitty.kr은 12/15 오전
  수집분(73개 중 10종)까지만 반영돼 있었다. 새로 올라온 83~74번 10종이 사이트에 없다.

값의 출처 (2026-12-15 09:50 공개 스토어 https://cshop.naver.com/todaykitty 직접 확인)
- 각 카드의 상품명·정가·할인율·판매가·배송비를 그대로 옮겼다.
- 제휴 링크는 스토어 카드가 제공하는 쇼핑 커넥트(브랜드커넥트) 링크를 그대로 쓴다
  (brandconnect.naver.com/affiliates/…?channelProductNo=…&ac=crtshp&cid=1027120044737248).
- 실물 이미지는 카드 썸네일의 원본(shopping-phinf.pstatic.net)을 내려받아 assets/items/에 저장했다.
- 표본 검증: BAGGU 링크를 브라우저로 열어 smartstore.naver.com/funkeyboy/products/12651422370
  (N펀키보이, 상품명 일치, NaPm=…affiliate 파라미터)로 이동하는 것을 확인했다.

    python3 tools/apply_1215_cshop_pouch.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
COLLECT = ROOT / "tools/_collect_1215_cshop_pouch.json"

CSHOP_URL = "https://cshop.naver.com/todaykitty"

STOCK_GUIDE = {
    "app": "네이버 크리에이터샵",
    "steps": [
        "오늘의키티 크리에이터샵에서 상품 카드를 눌러 판매처로 이동",
        "이동한 판매처에서 옵션·배송비·재고를 확인",
        "가격은 판매처 사정에 따라 달라질 수 있어 결제 직전 금액을 확인",
    ],
    "tip": "크리에이터샵을 거쳐 구매하면 같은 상품도 오늘의키티에 수수료가 적립됩니다. 가격은 원래 판매처와 같습니다.",
}

# id → 화면에 쓸 정보(제목·한 줄 설명·태그·아이콘·판매처 비고)
PRESENT = {
    "cshop-pouch-baggu-lunchbag-kitty": dict(
        title="BAGGU 바쿠 런치백 산리오 헬로키티",
        subtitle="53,200원 · 배송비 3,000원 · 보냉 런치백",
        tags=["BAGGU", "런치백", "보냉백", "가방"],
        icon="🎒",
        seller="스마트스토어 N펀키보이",
    ),
    "cshop-pouch-cosmetic-large-purple": dict(
        title="헬로키티 대용량 화장품파우치 (퍼플)",
        subtitle="17,000원 · 배송비 3,000원 · 대용량 메이크업박스",
        tags=["파우치", "화장품", "대용량", "퍼플"],
        icon="👛",
        seller="",
    ),
    "cshop-pouch-multi-daithouse-kitty": dict(
        title="다잇하우스 헬로키티 멀티 파우치",
        subtitle="18,500원 · 배송비 3,000원 · 여행용 멀티 수납",
        tags=["파우치", "여행", "멀티수납"],
        icon="👝",
        seller="",
    ),
    "cshop-pouch-square-simple-2color": dict(
        title="헬로키티 심플 사각 파우치 2컬러",
        subtitle="정가 17,000원 → 15,000원 (11% 할인) · 배송비 3,000원",
        tags=["파우치", "사각", "2컬러"],
        icon="👝",
        seller="",
    ),
    "cshop-pouch-mesh-mini-kitty": dict(
        title="헬로키티 메쉬 미니 파우치",
        subtitle="정가 10,000원 → 8,900원 (11% 할인) · 배송비 3,000원",
        tags=["파우치", "메쉬", "미니"],
        icon="👛",
        seller="",
    ),
    "cshop-pouch-square-pattern-kitty": dict(
        title="헬로키티 패턴 사각 파우치",
        subtitle="정가 17,000원 → 15,000원 (11% 할인) · 배송비 3,000원",
        tags=["파우치", "사각", "패턴"],
        icon="👝",
        seller="",
    ),
    "cshop-pouch-pvc-large-kitty": dict(
        title="헬로키티 PVC 대용량 파우치",
        subtitle="정가 12,000원 → 10,000원 (16% 할인) · 배송비 3,000원",
        tags=["파우치", "PVC", "대용량"],
        icon="👛",
        seller="",
    ),
    "cshop-pouch-star-pattern-kitty": dict(
        title="헬로키티 별패턴 파우치",
        subtitle="정가 17,000원 → 15,000원 (11% 할인) · 배송비 3,000원",
        tags=["파우치", "별패턴", "여행"],
        icon="👝",
        seller="",
    ),
    "cshop-pouch-foam-handle-kitty": dict(
        title="헬로키티 폼 핸들 파우치",
        subtitle="정가 24,500원 → 22,500원 (8% 할인) · 배송비 3,000원",
        tags=["파우치", "손잡이", "대용량"],
        icon="👜",
        seller="",
    ),
    "cshop-pouch-leopard-pink-jp": dict(
        title="일본식 레오파드핑크 파우치",
        subtitle="정가 16,820원 → 12,610원 (25% 할인) · 무료배송",
        tags=["파우치", "레오파드", "일본"],
        icon="👛",
        seller="",
    ),
}


def build_item(src: dict) -> dict:
    pid = src["id"]
    p = PRESENT[pid]
    has_discount = bool(src["discount"])
    specs = [["가격", src["price"] + (f" (정가 {src['list_price']}, {src['discount']} 할인)" if has_discount else "")]]
    specs.append(["배송비", src["shipping"]])
    seller = "네이버 크리에이터샵 (오늘의키티)"
    seller_row = seller + (f" · {p['seller']}" if p["seller"] else "")
    specs.append(["판매처", seller_row])
    specs.append(["상품명(원문)", src["raw_title"]])
    specs.append(["비고", "네이버 쇼핑커넥트 제휴 링크로 연결"])
    return {
        "id": pid,
        "date": "2026-12-15",
        "date_label": "상시 판매 · 12.15 확인",
        "badge": (f"{src['discount']} 할인" if has_discount else "크리에이터샵"),
        "category": "크리에이터샵",
        "title": p["title"],
        "subtitle": p["subtitle"],
        "image": f"./assets/items/{pid}.jpg?v=2026121502",
        "imageCredit": "네이버 크리에이터샵",
        "store": "크리에이터샵",
        "price": src["price"],
        "icon": p["icon"],
        "link": CSHOP_URL,
        "link_label": "크리에이터샵에서 보기",
        "affiliate_links": {"naver": src["affiliate"]},
        "search_keyword": src["raw_title"],
        "tags": p["tags"],
        "sale_method": "온라인 판매",
        "sale_note": "2026-12-15 크리에이터샵 신규 등록 · 쇼핑 커넥트 제휴 링크",
        "channel_type": "online",
        "dday": {"type": "always"},
        "price_table": [
            {"name": p["title"], "released": "12.15 등록", "price": src["price"], "channel": "크리에이터샵"}
        ],
        "channels": [{"label": "네이버 크리에이터샵 (오늘의키티)", "url": CSHOP_URL}],
        "stock_guide": STOCK_GUIDE,
        "specs": specs,
        "content_type": "sale",
        "note": "2026-12-15 네이버 크리에이터샵(오늘의키티) 공개 페이지에서 확인한 가격·이미지입니다. 배송비·재고·할인은 판매처 사정에 따라 달라질 수 있습니다.",
    }


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    src = json.loads(COLLECT.read_text(encoding="utf-8"))["items"]
    items = d["items"]
    ids = {i["id"] for i in items}
    links = {i.get("affiliate_links", {}).get("naver") for i in items if i.get("affiliate_links")}
    added = []
    for s in src:
        if s["id"] in ids:
            print("skip(이미 있음):", s["id"])
            continue
        if s["affiliate"] in links:
            print("skip(같은 제휴 링크):", s["id"])
            continue
        items.append(build_item(s))
        added.append(s["id"])
    if added:
        d["updated"] = (
            "2026-12-15 가격·재고·행사 기간은 2026-12-15 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다. "
            "이번에 추가한 파우치·가방 10종은 네이버 크리에이터샵 쇼핑커넥트 제휴 링크로 연결됩니다."
        )
        DATA.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("added", len(added), "· total", len(items))
    for a in added:
        print("  +", a)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
