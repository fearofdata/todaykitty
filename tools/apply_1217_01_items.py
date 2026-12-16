#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 01:00 회차 — 크리에이터샵 4건 당일(12/17) 재확인 + 산리오 윈터엔젤 8종 신규 등록.

무엇을 하나 (2026-12-17 01:00~01:20 직접 열람)
- cshop-doll-finger-puppet-set  산리오 손가락 인형 세트 · 16,000원 → 12,900원(19% 할인) · 배송비 3,000원
- cshop-bag-mini-strap-ready   헬로키티 미니 스트랩 레디백 · 24,000원 → 19,200원(20% 할인) · 배송비 3,000원
- cshop-bottle-one-touch-480   산리오 캐릭터즈 원터치 어깨끈물통 480ml · 19,320원 → 13,700원(29% 할인) · 배송비 3,000원
- cshop-lunchbox-kitty         산리오 헬로키티 도시락통(헬로키티 페이스 도시락 360ml) · 11,900원
  · 배송비 3,000원(10만 원 이상 무료) · 16:00까지 결제 시 오늘 발송 · 12.18(금) 도착 확률 90%
  · 리뷰 36건 · 평점 4.94
- 신규 jp-sanrio-winter-angel  산리오 윈터엔젤 디자인 시리즈 8종 — 2026.12.17(목) 일본 발매
  (산리오 공식 발표 2026.12.09·12.16 갱신 확인). 국내 판매처 없음 → 쿠팡 동종 상품 검색으로 대체 연결.

쿠팡 상품(cp-kitty-glassdeco-winter·cp-kitty-squishy·cp-otamatone-kitty·cp-kitty-travel-cup·
cp-kitty-canvas-tote)은 오늘 상품 페이지 접근이 403으로 막혀 가격을 다시 확인하지 못했다 —
기존 확인일(12.12·12.15)을 그대로 두고 손대지 않는다.

    python3 tools/apply_1217_01_items.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"

REFRESH = {
    "cshop-doll-finger-puppet-set": {
        "badge": "19% 할인",
        "subtitle": "정가 16,000원 → 12,900원 (19% 할인) · 배송비 3,000원",
        "specs": [
            ["가격", "12,900원 (정가 16,000원, 19% 할인)"],
            ["배송비", "3,000원"],
            ["판매처", "네이버 크리에이터샵 (오늘의키티)"],
            ["상품명(원문)", "산리오 손가락 인형 세트 헬로키티 폼폼푸린 시나모롤 리틀트윈스타 라라 키키 장난감 선물"],
            ["비고", "네이버 쇼핑커넥트 제휴 링크로 연결 (2026.12.17 확인)"],
        ],
        "tags": ["손가락인형", "인형놀이", "겨울방학", "집콕놀이"],
    },
    "cshop-bag-mini-strap-ready": {
        "badge": "20% 할인",
        "subtitle": "정가 24,000원 → 19,200원 (20% 할인) · 기내용 미니 레디백",
        "specs": [
            ["가격", "19,200원 (정가 24,000원, 20% 할인)"],
            ["배송비", "3,000원"],
            ["판매처", "네이버 크리에이터샵 (오늘의키티)"],
            ["상품명(원문)", "헬로키티 산리오 미니 스트랩 레디백 보조 가방 캐릭터 기내용"],
            ["비고", "네이버 쇼핑커넥트 제휴 링크로 연결 (2026.12.17 확인)"],
        ],
        "tags": ["레디백", "기내가방", "여행", "가방"],
    },
    "cshop-bottle-one-touch-480": {
        "badge": "29% 할인",
        "subtitle": "정가 19,320원 → 13,700원 (29% 할인) · 어깨끈 원터치 물통 480ml",
        "specs": [
            ["가격", "13,700원 (정가 19,320원, 29% 할인)"],
            ["배송비", "3,000원"],
            ["판매처", "네이버 크리에이터샵 (오늘의키티)"],
            ["상품명(원문)", "산리오 캐릭터즈 원터치 어깨끈물통 480ml (헬로키티 프렌즈)"],
            ["비고", "네이버 쇼핑커넥트 제휴 링크로 연결 (2026.12.17 확인)"],
        ],
        "tags": ["물통", "어깨끈", "480ml", "여행"],
    },
    "cshop-lunchbox-kitty": {
        "badge": "오늘출발",
        "subtitle": "11,900원 · 360ml 1단 도시락 · 배송비 3,000원 (10만 원 이상 무료)",
        "specs": [
            ["가격", "11,900원"],
            ["배송비", "3,000원 (100,000원 이상 무료배송)"],
            ["배송", "16:00까지 결제 시 오늘 발송 · 12.18(금) 도착 확률 90%"],
            ["리뷰", "36건 · 평점 4.94 (2026.12.17 확인)"],
            ["판매처", "네이버 크리에이터샵 (오늘의키티) · 온케어"],
            ["상품명(원문)", "산리오 헬로키티 도시락 소풍 유치원 도시락통 어린이 유아 (헬로키티 페이스 도시락 360ml)"],
            ["구성", "1단 도시락 · 전자레인지 사용 가능 · 플라스틱"],
            ["비고", "네이버 쇼핑커넥트 제휴 링크로 연결"],
        ],
        "tags": ["도시락통", "유아", "소풍", "360ml"],
    },
}

NEW_ITEMS = [
    {
        "id": "jp-sanrio-winter-angel",
        "date": "2026-12-17",
        "date_label": "12.17 발매 · 일본",
        "badge": "오늘 발매",
        "category": "글로벌",
        "title": "산리오 윈터엔젤 디자인 시리즈 8종 (마스코트홀더·키홀더·미니미러)",
        "subtitle": "693~3,300엔 · 12월 17일 일본 발매 · 1인 2개까지",
        "image": "./assets/items/jp-sanrio-winter-angel.jpg?v=2026121701",
        "imageCredit": "산리오 공식",
        "store": "산리오 직영점·백화점 산리오 코너 · 산리오 온라인숍 (일본)",
        "price": "693~3,300엔",
        "icon": "👼",
        "link": "https://www.sanrio.co.jp/news/goods/mx-winter-angel-202612/",
        "link_label": "산리오 공식 발표",
        "affiliate_links": {},
        "coupang_keyword": "산리오 윈터엔젤 헬로키티 엔젤 인형 키홀더",
        "search_keyword": "산리오 윈터엔젤 디자인 시리즈",
        "tags": ["일본", "산리오", "윈터엔젤", "엔젤", "키홀더"],
        "sale_method": "오프라인",
        "sale_note": "2026-12-17 확인 · 일본 산리오 직영점·백화점 코너 12/17~20, 온라인숍 12/17~23 판매 · 국내 판매처 없음",
        "channel_type": "offline",
        "dday": {"type": "today", "from": "2026-12-17", "label": "발매"},
        "price_table": [
            {"name": "마스코트홀더 (전 5종)", "released": "12.17", "price": "각 2,497엔", "channel": "산리오"},
            {"name": "키홀더 (전 5종)", "released": "12.17", "price": "각 1,793엔", "channel": "산리오"},
            {"name": "포치", "released": "12.17", "price": "1,980엔", "channel": "산리오"},
            {"name": "숄더백", "released": "12.17", "price": "3,300엔", "channel": "산리오"},
            {"name": "에코백", "released": "12.17", "price": "1,496엔", "channel": "산리오"},
            {"name": "빅타월", "released": "12.17", "price": "3,300엔", "channel": "산리오"},
            {"name": "씰", "released": "12.17", "price": "693엔", "channel": "산리오"},
            {"name": "시크릿 미니미러 (전 8종)", "released": "12.17", "price": "990엔", "channel": "산리오"},
        ],
        "channels": [
            {"label": "산리오 공식 발표", "url": "https://www.sanrio.co.jp/news/goods/mx-winter-angel-202612/"},
            {"label": "산리오 12월 3주차 신상 안내", "url": "https://www.sanrio.co.jp/news/goods/goods-release-202612-week3/"},
        ],
        "stock_guide": {
            "app": "산리오 온라인숍 (일본)",
            "steps": [
                "12월 17일 9:30부터 온라인숍에서 상품 확인 (판매 시작 10:00)",
                "직영점·백화점 코너는 12/17~12/20 1인 각 아이템 각 캐릭터 2개까지",
                "온라인숍은 12/17~12/23 같은 수량 제한",
                "오키나와는 항공편 지연으로 발매 연기, 일부 매장·아울렛·산리오카페는 취급 없음",
            ],
            "tip": "국내 판매처는 없습니다. 국내에서 사려면 쿠팡 등에서 엔젤 디자인의 동종 상품을 찾아야 하고, 일본 직구·대행은 배송비와 관부가세를 따로 확인해야 합니다.",
        },
        "specs": [
            ["발매", "2026.12.17(목) · 산리오 직영점·백화점 산리오 코너, 산리오 온라인숍"],
            ["가격", "693~3,300엔 (마스코트홀더 2,497엔 · 키홀더 1,793엔 · 포치 1,980엔 · 숄더백 3,300엔 · 에코백 1,496엔 · 빅타월 3,300엔 · 씰 693엔 · 시크릿 미니미러 990엔)"],
            ["캐릭터", "헬로키티 · 마이멜로디 · 시나모롤 · 쿠로미 · 마이스위트피아노 (미니미러는 폼폼푸린·포챠코·코기뮨 추가 8종)"],
            ["구매 제한", "1인 각 아이템 각 캐릭터 2개까지 · 시크릿 미니미러는 8개까지"],
            ["기간", "직영점·백화점 12/17~12/20 · 온라인숍 12/17~12/23"],
            ["주의", "오키나와는 항공편 지연으로 연기 · 일부 매장·아울렛·산리오카페 취급 없음"],
            ["구분", "일본 현지 판매 정보 · 국내 제휴 링크 없음 (쿠팡 동종 상품 검색으로 연결)"],
        ],
        "content_type": "global",
        "note": "산리오 공식 발표(2026.12.09 게시, 2026.12.16 갱신)를 2026.12.17 01:00에 직접 확인했습니다. 가격은 세금 포함 엔화입니다.",
    },
]


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    items = d["items"]
    before = len(items)
    ids = {i["id"] for i in items}

    for iid, patch in REFRESH.items():
        hit = [i for i in items if i["id"] == iid]
        if len(hit) != 1:
            raise SystemExit("[x] 갱신 대상이 1건이 아닙니다: %s (%d)" % (iid, len(hit)))
        it = hit[0]
        it["date"] = "2026-12-17"
        it["date_label"] = "상시 판매 · 12.17 확인"
        it["badge"] = patch["badge"]
        it["subtitle"] = patch["subtitle"]
        it["sale_note"] = "2026-12-17 크리에이터샵 확인 기준, 옵션·재고·배송 조건은 수시로 바뀜"
        it["note"] = "2026-12-17 네이버 크리에이터샵(오늘의키티)에서 확인한 가격입니다. 배송비·재고·할인은 판매처 사정에 따라 달라질 수 있습니다."
        it["specs"] = patch["specs"]
        it["tags"] = patch["tags"]
        it["image"] = it["image"].split("?")[0] + "?v=2026121701"
        if it.get("priceChecked") is not None:
            it["priceChecked"] = "2026-12-17"

    for new in NEW_ITEMS:
        if new["id"] in ids:
            raise SystemExit("[x] 이미 있는 id: %s" % new["id"])
        items.append(new)

    d["items"] = items
    d["updated"] = "2026-12-17"
    d["notice"] = ("가격·재고·행사 기간은 2026-12-17 확인 기준이며, "
                   "판매처 사정에 따라 달라질 수 있습니다.")
    DATA.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("refreshed %d + new %d · total %d → %d"
          % (len(REFRESH), len(NEW_ITEMS), before, len(items)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
