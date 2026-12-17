#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 13:00 회차 — 크리에이터샵 신규 20종 중 10종 data.json 반영.

무엇을 하나 (2026-12-17 13:05~13:10 cshop.naver.com/todaykitty 직접 열람)
- 크리에이터샵 상품 101개(직전 회차 81개 → 20개 신규)를 읽어 data.json 과 대조.
  · 기존 79종 가격·배송비 변동 0건 → 확인일만 12.17 그대로 둔다.
  · 신규 20종 중 기존 상품과 실질 중복인 10종(양말 기획전 2종·머그컵 일부·텀블러 1종·
    파우치 3종·스티커 1종·키링 1종)은 제외하고, 검색 수요가 있는 단독 상품 10종만 넣는다.
- 이미지는 shopping-phinf 원본을 assets/items/<id>.jpg 로 저장했다.

    python3 tools/apply_1217_13_items.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
SRC = ROOT.parent / "work" / "cshop_1300_new.json"

CSHOP_URL = "https://cshop.naver.com/todaykitty"
DATE = "2026-12-17"
IMG_VER = "2026121713"

STOCK_GUIDE = {
    "app": "네이버 크리에이터샵",
    "steps": [
        "오늘의키티 크리에이터샵에서 상품 카드를 눌러 판매처로 이동",
        "이동한 판매처에서 옵션·배송비·재고를 확인",
        "가격은 판매처 사정에 따라 달라질 수 있어 결제 직전 금액을 확인",
    ],
    "tip": "크리에이터샵을 거쳐 구매하면 같은 상품도 오늘의키티에 수수료가 적립됩니다. 가격은 원래 판매처와 같습니다.",
}

# seq -> 표현 값(제목·아이콘·태그·한 줄 설명)
PRESENT = {
    103: dict(
        id="cshop-mug-melamine-nordic-270",
        title="헬로키티 북유럽 멜라민 머그컵 270ml",
        tags=["멜라민머그컵", "머그컵", "270ml"],
        icon="☕",
        note="가볍고 깨질 걱정이 적은 멜라민 소재 270ml 머그컵",
    ),
    102: dict(
        id="cshop-mug-face-240-red",
        title="헬로키티 얼굴머그컵 240ml (레드)",
        tags=["머그컵", "얼굴머그컵", "240ml"],
        icon="☕",
        note="키티 얼굴이 그대로 들어간 레드 원색 240ml 머그컵",
    ),
    101: dict(
        id="cshop-case-airpods-kitty-keyring",
        title="키티 에어팟 케이스 (프로3·전기종 키링 세트)",
        tags=["에어팟케이스", "키링", "폰꾸"],
        icon="🎧",
        note="에어팟 프로3까지 맞는 키티 케이스에 키링이 함께 오는 구성",
    ),
    99: dict(
        id="cshop-stationery-letter-set-kitty",
        title="산리오 헬로키티 편지지 세트 G",
        tags=["편지지", "문구", "답례품"],
        icon="✉️",
        note="손편지·카드로 쓰기 좋은 편지지 세트",
    ),
    95: dict(
        id="cshop-money-pouch-face-kitty",
        title="헬로키티 얼굴 동전지갑 (지퍼 미니 파우치)",
        tags=["동전지갑", "미니파우치", "지갑"],
        icon="👛",
        note="동전·이어폰·상비약을 담는 얼굴 모양 지퍼 지갑",
    ),
    96: dict(
        id="cshop-wallet-card-glitter-pvc",
        title="산리오 글리터 PVC 클리어 카드지갑",
        tags=["카드지갑", "클리어", "글리터"],
        icon="🪪",
        note="반짝이는 글리터 PVC 소재 클리어 카드지갑",
    ),
    92: dict(
        id="cshop-keyring-baggu-charm-mini-pouch",
        title="BAGGU 바쿠 헬로키티 참 키링 미니 파우치",
        tags=["BAGGU", "키링", "미니파우치"],
        icon="🎒",
        note="바쿠 콜라보 참 키링으로 달 수 있는 미니 파우치",
    ),
    90: dict(
        id="cshop-tumbler-one-touch-360",
        title="헬로키티 원터치 텀블러 360ml",
        tags=["텀블러", "360ml", "보온보냉"],
        icon="🥤",
        note="한 손으로 여는 원터치 360ml 스텐 텀블러",
    ),
    89: dict(
        id="cshop-keyring-doll-houndstooth",
        title="키티 인형 키링 (하운드투스 패턴)",
        tags=["인형키링", "백꾸", "키홀더"],
        icon="🧸",
        note="하운드투스·타탄 체크 패턴을 고를 수 있는 인형 키링",
    ),
    86: dict(
        id="cshop-sticker-deco-riseall",
        title="라이즈올5 헬로키티 데코 스티커",
        tags=["스티커", "다꾸", "데코"],
        icon="✨",
        note="다이어리·폰·키캡에 붙이는 데코 스티커",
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
    specs = [
        ["가격", f"{won(disc)}" + (f" (정가 {won(sale)}, {rate}% 할인)" if rate else "")],
        ["배송비", "무료배송" if not fee else won(fee)],
        ["판매처", "네이버 크리에이터샵 (오늘의키티)"],
        ["상품명(원문)", src["productName"]],
        ["비고", "네이버 쇼핑커넥트 제휴 링크로 연결"],
    ]
    return {
        "id": p["id"],
        "date": DATE,
        "date_label": "상시 판매 · 12.17 확인",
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
        "sale_note": "2026-12-17 13:00 크리에이터샵 신규 등록 · 쇼핑 커넥트 제휴 링크",
        "channel_type": "online",
        "dday": {"type": "always"},
        "price_table": [
            {"name": src["productName"], "released": "12.17 등록", "price": won(disc), "channel": "크리에이터샵"}
        ],
        "channels": [{"label": "네이버 크리에이터샵 (오늘의키티)", "url": CSHOP_URL}],
        "stock_guide": STOCK_GUIDE,
        "specs": specs,
        "content_type": "sale",
        "note": (
            f"2026-12-17 13:00 네이버 크리에이터샵(오늘의키티) 공개 페이지에서 확인한 가격·이미지입니다. "
            f"{p['note']}. 배송비·재고·할인은 판매처 사정에 따라 달라질 수 있습니다."
        ),
    }


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    src = {x["shopProductSeq"]: x for x in json.loads(SRC.read_text(encoding="utf-8"))}
    items = d["items"]
    ids = {i["id"] for i in items}
    links = {i.get("affiliate_links", {}).get("naver") for i in items if i.get("affiliate_links")}
    added = []
    for seq, p in PRESENT.items():
        s = src[seq]
        if p["id"] in ids:
            print("skip(이미 있음):", p["id"])
            continue
        if s["productUrl"] in links:
            print("skip(같은 제휴 링크):", p["id"])
            continue
        items.append(build_item(s, p))
        added.append(p["id"])
    d["updated"] = "2026-12-17"
    DATA.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("added", len(added), "· total", len(items))
    for a in added:
        print("  +", a)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
