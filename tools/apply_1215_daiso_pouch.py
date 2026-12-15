#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-15 13:30 회차 수집분 — 다이소 헬로키티 코듀로이 파우치(대형)를 data.json에 추가한다.

값의 출처 (2026-12-15 13:42 직접 확인)
- 다이소몰 상품 페이지 https://www.daisomall.co.kr/pd/pdr/SCR_PDR_0001?pdNo=1088213
  · 상품명: 헬로키티 코듀로이 파우치 대형 브라운 (파우치/지갑)
  · 판매가 3,000원 · 상품 이미지는 다이소몰 CDN 이미지
- 제휴 채널이 없는 판매처라 affiliate_links 는 비운다(품질 게이트의 '판매처·가격·사진'만 충족).

    python3 tools/apply_1215_daiso_pouch.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"

ITEM = {
    "id": "daiso-kitty-corduroy-pouch-large",
    "date": "2026-12-15",
    "date_label": "상시 판매 · 12.15 확인",
    "badge": "3천 원",
    "category": "뷰티·리빙",
    "title": "다이소 헬로키티 코듀로이 파우치 (대형)",
    "subtitle": "3,000원 · 다이소몰 · 매장 재고는 지점별로 다름",
    "image": "./assets/items/daiso-kitty-corduroy-pouch-large.jpg?v=2026121501",
    "imageCredit": "다이소몰",
    "store": "다이소",
    "price": "3,000원",
    "icon": "👜",
    "link": "https://www.daisomall.co.kr/pd/pdr/SCR_PDR_0001?pdNo=1088213",
    "link_label": "다이소몰 상품 페이지",
    "affiliate_links": {},
    "tags": ["파우치", "코듀로이", "다이소", "3천원"],
    "sale_method": "상시 판매",
    "sale_note": "2026-12-15 다이소몰 확인 기준 · 매장 입고는 지점마다 다름",
    "channel_type": "both",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "헬로키티 코듀로이 파우치 대형 (브라운)", "released": "12.15 확인", "price": "3,000원", "channel": "다이소몰"}
    ],
    "channels": [
        {"label": "다이소몰 상품 페이지", "url": "https://www.daisomall.co.kr/pd/pdr/SCR_PDR_0001?pdNo=1088213"}
    ],
    "stock_guide": {
        "app": "다이소몰",
        "steps": [
            "다이소몰 앱·웹에서 상품명 또는 품번 1088213 으로 검색",
            "가까운 매장 재고는 매장 방문 전 전화로 확인",
            "품절이면 재입고 알림을 걸어 두기",
        ],
        "tip": "다이소는 매장별 입고일이 달라 같은 상품도 지점마다 재고가 다릅니다.",
    },
    "specs": [
        ["가격", "3,000원"],
        ["판매가", "3,000원 (2026.12.15 확인)"],
        ["판매처", "다이소 · 다이소몰"],
        ["품번", "1088213"],
        ["색상", "브라운"],
        ["형태", "코듀로이 원단 대형 파우치, 헬로키티 얼굴 자수"],
        ["비고", "공식 상품 페이지로 연결"],
    ],
    "content_type": "sale",
    "role": "bait",
    "note": "2026-12-15 13:42 다이소몰 상품 페이지에서 확인한 판매가입니다.",
    "search_keyword": "다이소 헬로키티 코듀로이 파우치 대형",
}


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    items = d["items"]
    if any(i["id"] == ITEM["id"] for i in items):
        print("already present:", ITEM["id"])
        return 0
    same_link = [i["id"] for i in items if i.get("link") == ITEM["link"]]
    items.append(ITEM)
    DATA.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("added", ITEM["id"], "· total", len(items))
    if same_link:
        print("note: 같은 링크 상품 있음", same_link)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
