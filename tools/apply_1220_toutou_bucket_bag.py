#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-20 22:30 회차 — TOUTOU 헬로키티 버킷백 세트(체리 레드) 1건 등록.

쿠팡에서 2026-12-20 22:30 KST에 확인한 판매가·배송 안내만 기재한다.
- 상품명: TOUTOU 헬로키티 천생연분 소가죽 버킷백 세트 (체리 레드)
- 가격: 174,600원 (쿠팡 확인 기준)
- 배송: 쿠팡 · 해외직구 무료배송 · 1월 8일 도착 예정 안내
- 제휴 링크: https://link.coupang.com/a/jDBTBMhbI4
  (딥링크 페이지에서 확인한 상품 번호 9772430871 → coupang.com/vp/products/9772430871)
할인율·정가·반품비 등 확인되지 않은 조건은 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"

ITEM = {
    "id": "cp-toutou-kitty-bucket-bag-red",
    "date": "2026-12-20",
    "date_label": "상시 판매 · 12.20 확인",
    "badge": "해외직구 무료배송",
    "category": "패션·언더웨어",
    "title": "TOUTOU 헬로키티 천생연분 소가죽 버킷백 세트 (체리 레드)",
    "subtitle": "174,600원 · 쿠팡 해외직구 무료배송 · 1월 8일 도착 예정 안내",
    "image": "./assets/items/cp-toutou-kitty-bucket-bag-red.jpg?v=2026122001",
    "imageCredit": "쿠팡",
    "store": "쿠팡",
    "price": "174,600원",
    "icon": "👜",
    "link": "https://www.coupang.com/vp/products/9772430871",
    "link_label": "쿠팡 상품 페이지",
    "affiliate_links": {
        "coupang": "https://link.coupang.com/a/jDBTBMhbI4"
    },
    "coupang_keyword": "TOUTOU 헬로키티 천생연분 소가죽 버킷백 세트 체리 레드",
    "tags": ["가방", "버킷백", "소가죽", "세트"],
    "sale_method": "상시 판매",
    "sale_note": "2026-12-20 쿠팡 확인 기준 · 해외직구 무료배송 · 1월 8일 도착 예정 안내",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [
        {
            "name": "TOUTOU 헬로키티 천생연분 소가죽 버킷백 세트 (체리 레드)",
            "released": "12.20 확인",
            "price": "174,600원",
            "channel": "쿠팡",
        }
    ],
    "channels": [
        {"label": "쿠팡 상품 페이지", "url": "https://www.coupang.com/vp/products/9772430871"}
    ],
    "stock_guide": {
        "app": "쿠팡",
        "steps": [
            "쿠팡 앱·웹에서 상품명 검색 또는 오늘의키티 링크로 이동",
            "색상·옵션과 배송 조건을 확인 후 구매",
            "품절이면 재입고 알림을 걸어 두기",
        ],
        "tip": "쿠팡 판매가는 판매자·옵션·쿠폰에 따라 자주 바뀝니다. 결제 직전 금액을 확인하세요.",
    },
    "specs": [
        ["가격", "174,600원 (2026.12.20 쿠팡 확인 기준)"],
        ["판매처", "쿠팡"],
        ["배송", "해외직구 무료배송 · 1월 8일 도착 예정 안내"],
        ["색상", "체리 레드"],
        ["상품명", "TOUTOU 헬로키티 천생연분 소가죽 버킷백 세트 (체리 레드)"],
        ["비고", "쿠팡파트너스 제휴 링크로 연결"],
    ],
    "content_type": "sale",
    "role": "revenue",
    "season_themes": ["연말 선물"],
    "curation_themes": ["패션·소품"],
    "note": "2026-12-20 22:30 쿠팡에서 확인한 판매가입니다. 쿠팡 판매가·재고·배송 조건은 수시로 바뀝니다.",
}


def main() -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    items = data["items"]
    ids = {it["id"] for it in items}
    if ITEM["id"] in ids:
        raise SystemExit("[x] 이미 있는 id: %s" % ITEM["id"])
    img = ROOT / ITEM["image"].split("?")[0].lstrip("./")
    if not img.exists():
        raise SystemExit("[x] 이미지 없음: %s" % img)

    items.insert(0, ITEM)
    data["updated"] = "2026-12-20"
    data["notice"] = "가격·재고·행사 기간은 2026-12-20 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("items", len(items))
    print("  +", ITEM["id"], "|", ITEM["title"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
