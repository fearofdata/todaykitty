#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 19:30 회차 — data.json 갱신.

무엇을 하나 (2026-12-17 19:35~19:50 직접 확인)
1) 크리에이터샵 상품 목록 101종 재확인(19:35).
   - 상품 수 101종 그대로(13:00과 동일) → 신규 등록 0건.
   - 가격 변동 1건: 66번 `9090girl×HELLO KITTY Gal Kitty Keychain` 74,510원 → 75,290원(무료배송).
     나머지 79종 가격·배송비 변동 0건.
2) 그 밖에 12.17 새로 확인된 소식 1건을 팝업 항목으로 등록.
   - TOP TOY 코리아 롯데월드몰 국내 첫 공식 팝업(12.18~2027.1.3, 롯데월드몰 1층 아트리움).
     산리오 헬로키티·디어다니엘 '센추리 웨딩' 시리즈 포함 170여 종. 2026-12-17 11:45 뉴스와이어 보도자료 확인.

    python3 tools/apply_1217_19_refresh.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
IMG_SRC = ROOT.parent / "work" / "img1930" / "toptoy.jpg"
IMG_DST = ROOT / "assets" / "items" / "popup-toptoy-lotteworld.jpg"

NEW = {
    "id": "popup-toptoy-lotteworld",
    "date": "2026-12-18",
    "date_label": "12.18~2027.1.3",
    "badge": "팝업",
    "category": "팝업·전시",
    "title": "TOP TOY 롯데월드몰 팝업 (헬로키티 센추리 웨딩)",
    "subtitle": "롯데월드몰 1층 아트리움 · 12.18 오픈 · 입장 무료",
    "image": "./assets/items/popup-toptoy-lotteworld.jpg?v=2026121719",
    "imageCredit": "TOP TOY 코리아 · 바이포엠스튜디오 (뉴스와이어 보도자료)",
    "store": "롯데월드몰",
    "price": "",
    "icon": "🧸",
    "link": "https://www.newswire.co.kr/newsRead.php?no=1049704",
    "link_label": "보도자료 원문",
    "affiliate_links": {},
    "coupang_keyword": "탑토이 헬로키티 피규어 블라인드박스",
    "tags": ["팝업", "잠실", "롯데월드몰", "아트토이", "피규어", "헬로키티"],
    "sale_method": "현장 방문",
    "sale_note": "현장 대기 등록 후 순차 입장 · 회차별 한정 수량 추첨 판매",
    "channel_type": "offline",
    "dday": {"type": "until", "from": "2026-12-18", "to": "2027-01-03"},
    "content_type": "popup",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["선물·파티", "패션·소품"],
    "dm_keyword": "탑토이팝업",
    "direct_url": "https://todaykitty.kr/#popup-toptoy-lotteworld",
    "price_table": [],
    "channels": [
        {"label": "TOP TOY 코리아 공식", "url": "https://toptoykorea.com"},
        {"label": "응모·이벤트 안내 (공식 인스타그램)", "url": "https://www.instagram.com/toptoy.kr_official"},
        {"label": "보도자료 원문 (뉴스와이어)", "url": "https://www.newswire.co.kr/newsRead.php?no=1049704"},
    ],
    "stock_guide": {
        "app": "현장 방문",
        "steps": [
            "롯데월드몰 1층 아트리움 (잠실역 연결)",
            "방문객이 많은 날은 현장 대기 등록 후 순서대로 입장",
            "일부 상품은 회차별 한정 수량 추첨 판매 — 응모 일정은 TOP TOY 코리아 공식 인스타그램 안내",
            "운영 시간은 롯데월드몰 영업시간(10:30~22:00)과 같음",
        ],
        "tip": "럭키 스크래치는 구매 고객 전원이 선물을 받는 이벤트입니다. 산리오 '센추리 웨딩' 시리즈는 헬로키티·디어다니엘 웨딩 콘셉트입니다.",
    },
    "specs": [
        ["기간", "2026.12.18~2027.1.3 (17일간)"],
        ["장소", "서울 송파구 올림픽로 300 롯데월드몰 1층 아트리움"],
        ["운영 시간", "10:30~22:00 (롯데월드몰 영업시간)"],
        ["입장", "무료 · 인파가 많은 날은 현장 대기 등록"],
        ["구성", "TOP TOY IP 170여 종 — 산리오(헬로키티·디어다니엘 '센추리 웨딩'), 디즈니, 에반게리온 등"],
        ["이벤트", "회차별 한정 수량 추첨 판매 · 럭키 스크래치(꽝 없음)"],
    ],
    "note": "2026-12-17 11:45 뉴스와이어 보도자료(바이포엠스튜디오)에서 확인한 일정·장소·구성입니다. 상품 가격은 보도자료에 없어 표기하지 않았습니다.",
    "search_keyword": "TOP TOY 롯데월드몰 팝업 헬로키티 센추리 웨딩",
}


def main() -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    items = data["items"]
    ids = {i["id"] for i in items}
    changed = []

    # 1) 9090girl 키링 가격 갱신
    for it in items:
        if it["id"] != "cshop-9090gal-kitty-keychain":
            continue
        before = it["price"]
        it["price"] = "75,290원"
        it["subtitle"] = "75,290원 · 무료배송 · 9090girl 콜라보"
        it["date_label"] = "상시 판매 · 12.17 19:30 확인"
        it["sale_note"] = "2026-12-17 19:30 크리에이터샵 재확인 · 무료배송 (같은 날 13:00 74,510원 → 75,290원)"
        if it.get("price_table"):
            it["price_table"][0]["price"] = "75,290원"
            it["price_table"][0]["released"] = "12.17 19:30 확인"
        for row in it.get("specs", []):
            if row[0] == "가격":
                row[1] = "75,290원"
            elif row[0] == "판매가":
                row[1] = "75,290원 (2026.12.17 19:30 확인 · 같은 날 13:00 74,510원)"
        changed.append(("price", it["id"], before, it["price"]))

    # 2) TOP TOY 팝업 신규 등록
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
