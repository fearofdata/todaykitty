#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-15 뮤즈 릴스 '헬로키티 겨울 쿠션방석'(씨플 사무실 방석)을 data.json에 추가한다.

왜 필요한가
- 12/15 뮤즈 릴스 pack-muse-2026-12-15-kitty-cushion 이 이 상품을 소개하는데 data.json에 같은 상품이 없었다
  (12/15 추가분에는 다른 쿠팡 방석 cp-kitty-chair-cushion 21,000원만 있다).

값의 출처 (2026-12-15 07:19 직접 확인)
- 쿠팡 상품 페이지 https://www.coupang.com/vp/products/9699755673
  · 상품명: 씨플 사무실 방석 귀여운 편안한 부드러운 kitty 허리 쿠션 침대 옆 쿠션 게으름뱅이용 방석
  · 판매가 26,900원 · 판매자 스텔로라 유한회사 · 상품평 52개 · 무료배송
- 제휴 링크는 쿠팡파트너스 로그인 상태에서 '간편 링크 만들기'로 새로 발급했다(lptag=AF4426026 확인).
  릴스 meta.json 의 link.coupang.com/a/jt7afUo9Ke 는 lptag=CFM75100743(일반 공유 링크)이라 쓰지 않는다.
- 릴스 meta.json 의 31,800원(정가 37,700원)·판매자 회리슈 유한회사·평점 4.8(후기 48개)는 현재 페이지와 다르다.

    python3 tools/apply_1215_cushion.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"

ITEM = {
    "id": "cp-siple-kitty-seat-cushion",
    "date": "2026-12-15",
    "date_label": "상시 판매 · 12.15 확인",
    "badge": "무료배송",
    "category": "뷰티·리빙",
    "title": "씨플 헬로키티 사무실 방석 (허리 쿠션 일체형)",
    "subtitle": "26,900원 · 무료배송 · 상품평 52개",
    "image": "./assets/items/cp-siple-kitty-seat-cushion.jpg?v=2026121501",
    "imageCredit": "쿠팡",
    "store": "쿠팡",
    "price": "26,900원",
    "icon": "🪑",
    "link": "https://www.coupang.com/vp/products/9699755673",
    "link_label": "쿠팡 상품 페이지",
    "affiliate_links": {"coupang": "https://link.coupang.com/a/juf5c6POsS"},
    "tags": ["방석", "허리쿠션", "사무실", "겨울"],
    "sale_method": "상시 판매",
    "sale_note": "2026-12-15 쿠팡 확인 기준 · 판매자 스텔로라 유한회사 · 가격 변동 잦음",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [
        {"name": "씨플 사무실 방석 키티 허리 쿠션", "released": "12.15 확인", "price": "26,900원", "channel": "쿠팡"}
    ],
    "channels": [
        {"label": "쿠팡 상품 페이지", "url": "https://www.coupang.com/vp/products/9699755673"}
    ],
    "stock_guide": {
        "app": "쿠팡",
        "steps": [
            "쿠팡 앱·웹에서 상품명 검색 또는 오늘의키티 링크로 이동",
            "옵션(색상·구성)과 배송 조건 확인 후 구매",
            "품절이면 재입고 알림을 걸어 두기",
        ],
        "tip": "쿠팡 판매가는 판매자·옵션·쿠폰에 따라 자주 바뀝니다. 결제 직전 금액을 확인하세요.",
    },
    "specs": [
        ["가격", "26,900원"],
        ["판매가", "26,900원 (2026.12.15 확인)"],
        ["판매처", "쿠팡 · 스텔로라 유한회사"],
        ["형태", "등받이+방석 일체형 키티 쿠션"],
        ["배송", "무료배송"],
        ["후기", "상품평 52개"],
        ["비고", "쿠팡파트너스 제휴 링크로 연결"],
    ],
    "content_type": "sale",
    "role": "revenue",
    "note": "2026-12-15 07:19 쿠팡 상품 페이지에서 확인한 판매가입니다.",
    "coupang_keyword": "씨플 사무실 방석 키티 허리 쿠션",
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
