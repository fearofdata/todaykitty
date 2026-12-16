#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-16 13:00 회차 — 신규 2건 등록 + 오늘의집 3건 가격·배송 재확인 반영.

무엇을 넣나
1) kr-tmoney-shaker-keyring — 산리오캐릭터즈 쉐이커키링 티머니(헬로키티·한교동 2종).
   1만 6,000원 · 세븐일레븐 앱 단독 사전예약 12/7~12/16 · 12/31부터 예약 매장 수령.
   오늘(12/16)이 예약 마감일이라 D-Day 배지로 세운다.
   출처: 티머니 뉴스룸 보도(2026-12-07)
   https://www.tmoney.co.kr/aeb/cmnctn/news/readNewsView.dev?bdSeqNo=4510
   교차 확인: 뉴시스(2026-12-07) https://www.newsis.com/view/NISX20261207_0003899043
            문화일보(2026-12-07) https://www.munhwa.com/article/11636715
   — 술 '산리오캐릭터즈 쉐이커키링 티머니', 세븐일레븐 단독·한정 수량, 파츠 5개(스케이트보드·
     탄산음료·캐릭터별 아이콘 등), 권장 소비자가 1만 6,000원, 12/31부터 수령, 1인 수량 제한 미공개.
   — 오프라인 단독이라 국내 제휴 직링크가 없다. 온라인 대체 검색(쿠팡 키링형 교통카드)으로만 잇는다.

2) jp-vis-kitty-tweed-face-pouch — VIS × 헬로키티&타이니챔 트위드 페이스 포치 참.
   3,949엔 · 2026-12-24(목) VIS 각 점포·자도르 쥰 온라인 발매.
   출처: 패션프레스(2026-12-16 12:00 갱신) https://www.fashion-press.net/news/154752
   — 같은 콜라보 8종: 봉제인형 참 3,949엔 / 타이니챔 봉제인형 참 3,619엔 / 아소트 에포 참 1,969엔 /
     리본 브로치 트위드 니트 카디건 7,909엔. 일본 현지 판매라 국내 제휴 링크 없음.

무엇을 고치나 (2026-12-16 13:10 직접 확인, 오늘의집 상품 페이지)
- ohou-kitty-bread-plate-mug  https://store.ohou.se/goods/3696671
  정가 39,000 → 24,900원(36%) · 쿠폰가 21,165원 · 리뷰 362(4.9) · 무료배송 · 단품 12/20 순차발송 ·
  12/18(금) 이내 도착 예정 83%
- ohou-kitty-blanket-ribbon  https://store.ohou.se/goods/3262267
  50,000 → 39,800원(20%) · 리뷰 11(5.0) · 무료배송 · 오늘출발(평일 12시 이전) · 12/21(월) 이내 도착 86% ·
  도서산간 배송 불가 · 150×200cm(±3cm) · 솜 600g
- ohou-kitty-keycap-lamp  https://store.ohou.se/goods/4242718
  24,900원 · 리뷰 0(첫 리뷰) · 무료배송 · 오늘출발 · 12/18(금) 이내 도착 예정

    python3 tools/apply_1216_13_items.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"

TMONEY_NEWS = "https://www.tmoney.co.kr/aeb/cmnctn/news/readNewsView.dev?bdSeqNo=4510"
NEWSIS = "https://www.newsis.com/view/NISX20261207_0003899043"
MUNHWA = "https://www.munhwa.com/article/11636715"
FASHION_PRESS = "https://www.fashion-press.net/news/154752"

V = "?v=2026121601"

TMONEY = {
    "id": "kr-tmoney-shaker-keyring",
    "date": "2026-12-16",
    "date_label": "12.16 예약 마감 · 12.31부터 수령",
    "badge": "오늘 예약 마감",
    "category": "편의점·마트",
    "title": "산리오캐릭터즈 쉐이커키링 티머니 (헬로키티·한교동 2종)",
    "subtitle": "16,000원 · 세븐일레븐 앱 단독 사전예약 12.7~12.16",
    "image": "./assets/items/kr-tmoney-shaker-keyring.jpg" + V,
    "imageCredit": "티머니 / 뉴시스",
    "store": "세븐일레븐 (앱 단독 · 한정 수량)",
    "price": "16,000원",
    "icon": "💳",
    "link": TMONEY_NEWS,
    "link_label": "출시 보도 (티머니 뉴스룸 · 12.7)",
    "affiliate_links": {},
    "search_keyword": "헬로키티 쉐이커키링 티머니 교통카드 키링",
    "coupang_keyword": "헬로키티 키링 교통카드 산리오 아크릴 키홀더",
    "tags": ["교통카드", "키링", "산리오", "편의점", "한정"],
    "sale_method": "사전 예약",
    "sale_note": "2026-12-16 확인 · 세븐일레븐 앱 사전예약 12/7~12/16, 예약 상품은 12/31부터 예약 매장에서 수령",
    "channel_type": "offline",
    "dday": {"type": "until", "from": "2026-12-07", "to": "2026-12-16"},
    "price_table": [
        {"name": "산리오캐릭터즈 쉐이커키링 티머니 (헬로키티)", "released": "12.7~12.16 예약",
         "price": "16,000원", "channel": "세븐일레븐 앱"},
        {"name": "산리오캐릭터즈 쉐이커키링 티머니 (한교동)", "released": "12.7~12.16 예약",
         "price": "16,000원", "channel": "세븐일레븐 앱"},
    ],
    "channels": [
        {"label": "출시 보도 (티머니 뉴스룸)", "url": TMONEY_NEWS},
        {"label": "보도 (뉴시스 12.7)", "url": NEWSIS},
        {"label": "보도 (문화일보 12.7)", "url": MUNHWA},
    ],
    "stock_guide": {
        "app": "세븐일레븐 앱",
        "steps": [
            "세븐일레븐 앱에서 '쉐이커키링' 또는 '산리오' 검색",
            "헬로키티·한교동 2종 중 원하는 캐릭터 선택",
            "수령할 매장과 날짜를 고르고 결제 (12/16까지)",
            "12/31부터 예약한 매장에서 수령",
        ],
        "tip": "한정 수량이라 조기 마감될 수 있습니다. 수령 매장을 잘못 고르면 변경이 어려울 수 있어 결제 전에 확인하세요.",
    },
    "specs": [
        ["가격", "16,000원 (권장 소비자가)"],
        ["예약", "2026.12.7~12.16 · 세븐일레븐 앱 단독"],
        ["수령", "2026.12.31부터 예약 매장"],
        ["구성", "헬로키티·한교동 각 1종"],
        ["형태", "투명 아크릴 쉐이커키링 안에 파츠 5개가 들어간 액세서리형 티머니 카드"],
        ["한정", "한정 수량 · 1인 구매 수량 제한은 공식 안내에 없음"],
        ["구분", "오프라인 단독 판매 · 국내 제휴 직링크 없음 (검색용 대체 상품 안내)"],
    ],
    "content_type": "sale",
    "note": "티머니 뉴스룸 보도(2026.12.7)와 뉴시스·문화일보 보도에서 확인한 내용입니다. 예약은 세븐일레븐 앱에서만 받습니다.",
}

VIS = {
    "id": "jp-vis-kitty-tweed-face-pouch",
    "date": "2026-12-16",
    "date_label": "12.24 발매 · VIS 매장·쥰 온라인",
    "badge": "일본 현지",
    "category": "글로벌",
    "title": "VIS × 헬로키티 트위드 페이스 포치 참",
    "subtitle": "3,949엔 · 트위드 리본·체인 스트랩, 12.24 발매",
    "image": "./assets/items/jp-vis-kitty-tweed-face-pouch.jpg" + V,
    "imageCredit": "VIS / 패션프레스",
    "store": "VIS (각 점포 · 자도르 쥰 온라인)",
    "price": "3,949엔",
    "icon": "👛",
    "link": FASHION_PRESS,
    "link_label": "발매 보도 (패션프레스 · 12.16)",
    "affiliate_links": {},
    "search_keyword": "VIS 헬로키티 타이니챔 트위드 페이스 포치 참",
    "coupang_keyword": "헬로키티 얼굴형 파우치 키링 트위드 리본",
    "tags": ["일본", "VIS", "타이니챔", "파우치", "키링"],
    "sale_method": "온·오프라인",
    "sale_note": "2026-12-16 확인 · 12/24(목) VIS 각 점포와 자도르 쥰 온라인 발매",
    "channel_type": "both",
    "dday": {"type": "upcoming", "from": "2026-12-24", "label": "발매"},
    "price_table": [
        {"name": "헬로키티 페이스 포치 참", "released": "12.24", "price": "3,949엔", "channel": "VIS"},
        {"name": "헬로키티 봉제인형 참", "released": "12.24", "price": "3,949엔", "channel": "VIS"},
        {"name": "타이니챔 봉제인형 참", "released": "12.24", "price": "3,619엔", "channel": "VIS"},
        {"name": "아소트 에포 참", "released": "12.24", "price": "1,969엔", "channel": "VIS"},
    ],
    "channels": [
        {"label": "발매 보도 (패션프레스)", "url": FASHION_PRESS},
    ],
    "stock_guide": {
        "app": "VIS",
        "steps": [
            "12/24(목)부터 VIS 각 점포에서 판매",
            "같은 날 자도르 쥰 온라인에서도 판매",
            "트위드 리본과 체인 스트랩이 달린 얼굴형 포치 참",
        ],
        "tip": "지퍼를 열면 작은 소품을 넣을 수 있고, 체인으로 가방에 달 수 있습니다.",
    },
    "specs": [
        ["가격", "3,949엔 (세금 포함)"],
        ["발매", "2026.12.24(목)"],
        ["구성", "얼굴형 포치 참 · 트위드 리본 + 체인 스트랩 · 지퍼 수납"],
        ["판매처", "VIS 각 점포, 자도르 쥰 온라인"],
        ["같은 라인", "봉제인형 참 3,949엔 · 타이니챔 봉제인형 참 3,619엔 · 아소트 에포 참 1,969엔 · 트위드 니트 카디건 7,909엔"],
        ["구분", "일본 현지 판매 정보 · 국내 제휴 링크 없음"],
    ],
    "content_type": "global",
    "note": "패션프레스 발매 보도(2026.12.16 갱신)에서 확인한 내용입니다. 가격은 세금 포함 엔화입니다.",
}

NEW = [TMONEY, VIS]

REFRESH = {
    "ohou-kitty-bread-plate-mug": {
        "badge": "36% 할인 (쿠폰가 21,165원)",
        "specs_repl": [
            ["가격", "24,900원 (정가 39,000원)"],
            ["판매가", "24,900원 (2026.12.16 확인)"],
            ["쿠폰가", "21,165원 (쿠폰 적용 시)"],
            ["판매처", "오늘의집 · 보퀴진"],
            ["배송", "무료배송 · 지금 주문 시 12/18 도착 예정 · 단품 12/20 순차발송"],
            ["특징", "접시 160×195×22mm + 머그 270ml"],
            ["특징", "식기세척기·전자레인지·오븐 사용 가능"],
            ["리뷰", "362개 · 평점 4.9"],
            ["비고", "제휴 링크로 연결"],
        ],
    },
    "ohou-kitty-blanket-ribbon": {
        "badge": "20% 할인",
        "specs_repl": [
            ["가격", "39,800원 (정가 50,000원)"],
            ["판매가", "39,800원 (2026.12.16 확인)"],
            ["판매처", "오늘의집 · 나라홈데코"],
            ["배송", "무료배송 · 오늘출발(평일 12시 이전) · 12/21 도착 예정"],
            ["특징", "150×200cm(±3cm) · 솜 중량 600g 차렵이불"],
            ["특징", "도서산간 배송 불가"],
            ["리뷰", "11개 · 평점 5.0"],
            ["비고", "제휴 링크로 연결"],
        ],
    },
    "ohou-kitty-keycap-lamp": {
        "badge": "정가 판매",
        "specs_repl": [
            ["가격", "24,900원"],
            ["판매가", "24,900원 (2026.12.16 확인)"],
            ["판매처", "오늘의집 · 로이체"],
            ["배송", "무료배송 · 오늘출발 · 12/18 도착 예정"],
            ["특징", "키캡 모양 무드등(단품) · 로이체 정품"],
            ["리뷰", "0개 (2026.12.16 확인)"],
            ["비고", "제휴 링크로 연결"],
        ],
    },
}


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    items = d["items"]
    before = len(items)

    have = {i["id"] for i in items}
    added = []
    for it in NEW:
        if it["id"] in have:
            print("already present:", it["id"])
            continue
        items.append(it)
        added.append(it["id"])

    for iid, patch in REFRESH.items():
        hit = [i for i in items if i["id"] == iid]
        if len(hit) != 1:
            raise SystemExit("[x] 갱신 대상이 1건이 아닙니다: %s (%d)" % (iid, len(hit)))
        it = hit[0]
        it["date"] = "2026-12-16"
        it["date_label"] = "상시 판매 · 12.16 확인"
        it["badge"] = patch["badge"]
        it["sale_note"] = "2026-12-16 오늘의집 확인 기준, 옵션·재고·배송 조건은 수시로 바뀜"
        it["specs"] = patch["specs_repl"]

    d["items"] = items
    d["updated"] = "2026-12-16"
    d["notice"] = ("가격·재고·행사 기간은 2026-12-16 확인 기준이며, "
                   "판매처 사정에 따라 달라질 수 있습니다.")
    DATA.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("added %d %s · refreshed %d · total %d → %d"
          % (len(added), added, len(REFRESH), before, len(items)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
