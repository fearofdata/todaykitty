#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-22 크리에이터샵 신규 반영 — §41(2026-12-22, Muse) 141~152번 12종 중 11종.

공개 크리에이터샵 목록 API(https://gw-brandconnect.naver.com/creator-shop/query/creator-shops/1027120044737248/products,
인증 없이 조회, cursor 7페이지 150개)에서 141~152번의 shopProductSeq·channelProductNo·productName·productUrl·
판매가/정가/할인율/배송비·imageUrl 을 그대로 가져와 기존 cshop-* 스키마로 추가한다.
(판매처 실시간 크롤링 없음 — 공개 목록 API 스냅숏 값만 사용)

중복 점검:
- channelProductNo·productUrl·data.json 원문 검색, 기존 로컬 이미지 409장 dhash 지각 해시 대조, 상품명 토큰
  겹침, 육안 비교.
- 143번(양말 헬로 키티 코튼 귀여운 여성 미드 튜브 ... 11,300원, channelProductNo 12585511448)은
  기존 130번 cshop-socks-cotton-midtube-kitty(2026-12-21 반영, channelProductNo 12562539440)와
  이미지 dhash 거리 0.0%(사실상 동일 사진)로 같은 상품이 더 낮은 가격에 다시 등록된 중복 건 → 132번 선례대로 제외.
- 150번 달력은 기존 136(핑크 다이컷)·127(체크)과 다른 스누피·산리오 스프링 탁상달력, 146번 텀블러는 기존
  107(스노우맨 빨대텀블러)과 다른 핑크 리본 세라믹 코팅 700ml, 145번 양치컵 세트는 기존 cp-kitty-travel-cup
  (접이식 여행컵)과 다른 칫솔·치약 케이스 세트로 각각 별개 상품 확인 → 반영.

이미지는 pstatic 원본을 assets/items/<id>.jpg 로 저장해 둔 뒤 실행한다.

    python3 tools/apply_1222_cshop_items.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
SRC = ROOT / "tools" / "_collect_1222_cshop.json"

CSHOP_URL = "https://cshop.naver.com/todaykitty"
DATE = "2026-12-22"
LABEL = "상시 판매 · 12.22 확인"
IMG_VER = "2026122201"
WHEN = "2026-12-22 10:20"

STOCK_GUIDE = {
    "app": "네이버 크리에이터샵",
    "steps": [
        "오늘의키티 크리에이터샵에서 상품 카드를 눌러 판매처로 이동",
        "이동한 판매처에서 옵션·배송비·재고를 확인",
        "가격은 판매처 사정에 따라 달라질 수 있어 결제 직전 금액을 확인",
    ],
    "tip": "크리에이터샵을 거쳐 구매하면 같은 상품도 오늘의키티에 수수료가 적립됩니다. 가격은 원래 판매처와 같습니다.",
}

# 11종 정의 (seq → id/제목/태그/아이콘/설명). 143번은 중복으로 제외.
PRESENT = {
    152: dict(
        id="cshop-umbrella-figure-rotating-hollybox",
        title="산리오 피규어 회전 우산 (HOLLYBOX 크리스마스 한정·헬로키티·쿠로미·시나모롤)",
        tags=["우산", "산리오", "크리스마스", "HOLLYBOX"],
        icon="☂️",
        note="산리오캐릭터즈 크리스마스 한정 HOLLYBOX — 우산 손잡이 위에 캐릭터 피규어가 달려 회전하는 장우산 (헬로키티·쿠로미·시나모롤)",
    ),
    151: dict(
        id="cshop-keyring-gingerbread-hollybox",
        title="산리오 진저브레드 키링 (HOLLYBOX 크리스마스 한정·헬로키티·쿠로미)",
        tags=["키링", "크리스마스", "진저브레드", "HOLLYBOX"],
        icon="🍪",
        note="산리오캐릭터즈 크리스마스 한정 HOLLYBOX — 진저브레드 쿠키 모양 키링 (헬로키티·쿠로미·시나모롤)",
    ),
    150: dict(
        id="cshop-2027-calendar-desk-sanrio",
        title="산리오 2027년 탁상달력 시트 캘린더 (헬로키티·스누피)",
        tags=["달력", "탁상달력", "2027", "산리오"],
        icon="📅",
        note="산리오캐릭터즈 2027년 스프링 탁상달력 — 1월 스노우맨 일러스트 시트 등 캐릭터별 라인 (기존 핑크 다이컷·체크 패턴 달력과는 다른 상품)",
    ),
    149: dict(
        id="cshop-sticker-diary-deco-kitty",
        title="헬로키티 다이어리 꾸미기 스티커 (공식굿즈 학용품)",
        tags=["스티커", "다꾸", "다이어리", "문구"],
        icon="✨",
        note="헬로키티 다이어리 꾸미기용 캐릭터 스티커 (일본 정품 문구·다꾸 스티커, 핑크 체크 시트 2종)",
    ),
    148: dict(
        id="cshop-keyring-doll-sleep-sanrio",
        title="산리오 꿀잠 인형 키링 (한교동·시나모롤·포차코·마이멜로디·쿠로미·폼폼푸린)",
        tags=["키링", "인형키링", "꿀잠", "산리오"],
        icon="😴",
        note="잠자는 모습의 산리오캐릭터즈 꿀잠 인형 키링 (헬로키티·한교동·시나모롤·포차코·마이멜로디·쿠로미·폼폼푸린)",
    ),
    147: dict(
        id="cshop-keyring-doll-check-ribbon-kitty",
        title="헬로키티 체크 리본 곰인형 타이니참 키링",
        tags=["키링", "인형키링", "리본", "타이니참"],
        icon="🎀",
        note="체크무늬 리본을 단 헬로키티·곰인형 타이니참 인형 키링 (가방고리·키체인)",
    ),
    146: dict(
        id="cshop-tumbler-ceramic-700-kitty",
        title="헬로키티 대용량 세라믹 코팅 텀블러 700ml (빨대형·화이트)",
        tags=["텀블러", "세라믹", "700ml", "빨대텀블러"],
        icon="🥤",
        note="세라믹 내부 코팅의 헬로키티 보온보냉 대용량 빨대 텀블러 700ml (화이트, 핑크 리본 손잡이)",
    ),
    145: dict(
        id="cshop-toothbrush-cup-set-kitty",
        title="헬로키티 칫솔·치약 케이스 양치컵 세트 (여행용 휴대용·핑크)",
        tags=["양치컵", "칫솔케이스", "여행용", "위생"],
        icon="🪥",
        note="헬로키티 칫솔·치약 케이스와 양치컵이 함께 들어가는 여행용 휴대 양치 세트 (핑크, Sweet Sweet)",
    ),
    144: dict(
        id="cshop-socks-pochacco-riseall",
        title="라이즈올5 산리오 포차코 여성 양말 (그린)",
        tags=["양말", "포차코", "산리오", "라이즈올"],
        icon="🧦",
        note="라이즈올5 산리오 포차코(푸차코) 프린트 그린 여성 양말 (상품명 원문에 헬로키티양말로 함께 표기)",
    ),
    142: dict(
        id="cshop-pouch-mini-keyring-kitty",
        title="헬로키티 미니 파우치 키링 (가방고리·에어팟·동전지갑)",
        tags=["파우치", "키링", "미니파우치", "가방고리"],
        icon="👛",
        note="손잡이와 하트 키링이 달린 헬로키티 미니 파우치 — 에어팟·동전·소품 수납 (핑크)",
    ),
    141: dict(
        id="cshop-pouch-check-double-kitty",
        title="헬로키티 체크 이중 파우치 (레드)",
        tags=["파우치", "이중파우치", "체크", "레드"],
        icon="👝",
        note="헬로키티 체크 패턴 2단 이중 파우치 (레드, 손목 스트랩)",
    ),
}


def won(n):
    return f"{n:,}원"


def build_item(src, p):
    fee = src["price"]["deliveryFee"]
    ship = "무료배송" if not fee else f"배송비 {won(fee)}"
    rate = src["price"]["discountRate"]
    disc = src["price"]["discountedPrice"]
    sale = src["price"]["salePrice"]
    if rate:
        subtitle = f"정가 {won(sale)} → {won(disc)} ({rate}% 할인) · {ship}"
        badge = f"{rate}% 할인"
    else:
        subtitle = f"{won(disc)} · {ship}"
        badge = "신상"
    no_aff = p.get("no_affiliate", False)
    link_kind = "크리에이터샵 경유 링크" if no_aff else "쇼핑 커넥트 제휴 링크"
    specs = [
        ["가격", f"{won(disc)}" + (f" (정가 {won(sale)}, {rate}% 할인)" if rate else "")],
        ["배송비", "무료배송" if not fee else won(fee)],
        ["판매처", "네이버 크리에이터샵 (오늘의키티)"],
        ["상품명(원문)", src["productName"]],
        ["비고", "네이버 크리에이터샵 경유 링크로 연결 (쇼핑커넥트 제휴 아님)" if no_aff else "네이버 쇼핑커넥트 제휴 링크로 연결"],
    ]
    return {
        "id": p["id"],
        "date": DATE,
        "date_label": LABEL,
        "badge": badge,
        "category": "크리에이터샵",
        "title": p["title"],
        "subtitle": subtitle,
        "image": f"./assets/items/{p['id']}.jpg?v={IMG_VER}",
        "imageCredit": "네이버 크리에이터샵",
        "store": "크리에이터샵",
        "price": won(disc),
        "icon": p["icon"],
        "link": CSHOP_URL,
        "link_label": "크리에이터샵에서 보기",
        "affiliate_links": {"naver": src["productUrl"]},
        "search_keyword": src["productName"],
        "coupang_keyword": src["productName"],
        "tags": p["tags"],
        "sale_method": "온라인 판매",
        "sale_note": f"{WHEN} 크리에이터샵 신규 등록 · {link_kind}",
        "channel_type": "online",
        "dday": {"type": "always"},
        "price_table": [
            {"name": src["productName"], "released": "12.22 반영", "price": won(disc), "channel": "크리에이터샵"}
        ],
        "channels": [{"label": "네이버 크리에이터샵 (오늘의키티)", "url": CSHOP_URL}],
        "stock_guide": STOCK_GUIDE,
        "specs": specs,
        "content_type": "sale",
        "note": (
            f"2026-12-22 10:20 네이버 크리에이터샵(오늘의키티) 공개 목록에서 확인한 가격·이미지입니다. "
            f"{p['note']}. 배송비·재고·할인은 판매처 사정에 따라 달라질 수 있습니다."
        ),
    }


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    raw = json.loads(SRC.read_text(encoding="utf-8"))
    src = {x["seq"]: x for x in raw["new"]}
    items = d["items"]
    total_before = len(items)

    ids = {i["id"] for i in items}
    links = {i.get("affiliate_links", {}).get("naver") for i in items if i.get("affiliate_links")}
    added = []
    for seq in sorted(PRESENT):
        p = PRESENT[seq]
        if p["id"] in ids:
            print("skip(이미 있음):", p["id"])
            continue
        if src[seq]["productUrl"] in links:
            print("skip(같은 링크):", p["id"])
            continue
        it = build_item(src[seq], p)
        img = ROOT / it["image"].split("?")[0].lstrip("./")
        if not img.exists():
            raise SystemExit("[x] 이미지 없음: %s" % img)
        items.insert(0, it)
        added.append(p["id"])

    d["items"] = items
    d["updated"] = DATE
    DATA.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("added %d · total %d → %d" % (len(added), total_before, len(items)))
    for a in added:
        print("  +", a)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
