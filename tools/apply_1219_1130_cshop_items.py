#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-19 11:30 회차 — 크리에이터샵 104~115번 신규 12종 반영 + 삭제 상품 1종 정리.

무엇을 하나 (공개 크리에이터샵 목록 API 직접 조회 — 인증 불필요)
- 공개 샵 https://cshop.naver.com/todaykitty/products 113개를 끝까지 읽어 data.json 과 대조.
  · shopProductSeq 1~115 중 빠진 번호: 64, 67
  · shopProductId 로 번호 관계 확인(현재 목록에서 seq 와 shopProductId 는 단조 증가, 역전 0건):
      - 64 = 1027380874236512 = cshop-9090-kitty-can-badge (9090 HELLO KITTY 콜라보 캔뱃지, 53,290원)
        → 샵에서 삭제됨. data.json 에 남아 있어 제거한다.
      - 67 = 1027380874236515 = cshop-9090-gal-kitty-keychain (73,610원 갈 키티 키링)
        → 2026-12-16 중복 정리로 이미 data.json 에서 제거됨. 추가 조치 없음.
  · 65(토트백)·66(갈 키티 키링 75,290원)은 그대로 판매 중 → 유지.
- 신규 12종(104~115)을 data.json 맨 앞에 추가한다. 이미지는 shopping-phinf 원본을
  assets/items/<id>.jpg 로 저장해 두었다(2026-12-19 11:34 내려받음, 12개 모두 200).
- data.json updated 는 2026-12-19 유지.

    python3 tools/apply_1219_1130_cshop_items.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
SRC = ROOT / "tools" / "_collect_1219_cshop.json"

CSHOP_URL = "https://cshop.naver.com/todaykitty"
DATE = "2026-12-19"
LABEL = "상시 판매 · 12.19 확인"
IMG_VER = "2026121912"

STOCK_GUIDE = {
    "app": "네이버 크리에이터샵",
    "steps": [
        "오늘의키티 크리에이터샵에서 상품 카드를 눌러 판매처로 이동",
        "이동한 판매처에서 옵션·배송비·재고를 확인",
        "가격은 판매처 사정에 따라 달라질 수 있어 결제 직전 금액을 확인",
    ],
    "tip": "크리에이터샵을 거쳐 구매하면 같은 상품도 오늘의키티에 수수료가 적립됩니다. 가격은 원래 판매처와 같습니다.",
}

# 2026-12-19 11:12~11:19 뮤즈가 새로 담은 104~115번
PRESENT = {
    115: dict(
        id="cshop-pouch-bokjori-mini-red",
        title="헬로키티 복조리 복주머니 미니파우치 3종세트",
        tags=["복주머니", "미니파우치", "스트링파우치"],
        icon="🎁",
        note="복조리 패턴 스트링 미니파우치 3종세트 (레드)",
    ),
    114: dict(
        id="cshop-figure-rainbowcandy-blindbox",
        title="탑토이 헬로키티 레인보우캔디 블라인드 랜덤박스",
        tags=["피규어", "블라인드박스", "랜덤박스", "탑토이"],
        icon="🎲",
        note="탑토이 산리오 헬로키티 레인보우캔디 시리즈 블라인드 랜덤박스 1개",
    ),
    113: dict(
        id="cshop-pouch-silver-ribbon-quilting",
        title="헬로키티 실버 리본 퀼팅 파우치",
        tags=["파우치", "퀼팅", "화장품파우치"],
        icon="👝",
        note="실버 리본 포인트의 퀼팅 화장품·여행용 파우치",
    ),
    112: dict(
        id="cshop-pouch-face-patch-kitty",
        title="헬로키티 얼굴패치 파우치",
        tags=["파우치", "화장품파우치", "보조가방"],
        icon="👝",
        note="키티 얼굴 패치가 달린 데일리 화장품·보조 파우치",
    ),
    111: dict(
        id="cshop-2027-calendar-desk-kitty",
        title="헬로키티 2027년 탁상 달력",
        tags=["달력", "탁상달력", "2027"],
        icon="📅",
        note="2027년 1~12월 스프링 탁상 달력",
    ),
    110: dict(
        id="cshop-sticker-binder-candy-bongbong",
        title="헬로키티 캔디 봉봉 스티커 바인더",
        tags=["스티커", "바인더", "다꾸"],
        icon="📒",
        note="캔디·봉봉 스티커를 모아 꾸미는 스티커 바인더",
    ),
    109: dict(
        id="cshop-keyring-keycap-3d-clicker",
        title="산리오 헬로키티 피규어 키캡 키링 3D 클리커 2구",
        tags=["키캡", "키링", "키보드", "피규어"],
        icon="⌨️",
        note="누르면 딸깍 소리가 나는 3D 클리커 피규어 키캡 키링 2구",
    ),
    108: dict(
        id="cshop-keyring-doll-pinktone-sanrio",
        title="산리오 키링 인형 (핑크톤)",
        tags=["키링", "인형키링", "백꾸"],
        icon="🧸",
        note="한교동·시나모롤·포차코·마이멜로디·쿠로미·폼폼푸린·키티 핑크톤 인형 키링",
    ),
    107: dict(
        id="cshop-tumbler-straw-700-kitty",
        title="헬로키티 빨대 텀블러 700ml",
        tags=["텀블러", "빨대", "700ml", "대용량"],
        icon="🥤",
        note="컵브러시·DIY 스티커가 함께 오는 700ml 빨대형 보온 텀블러",
    ),
    106: dict(
        id="cshop-tumbler-space-capsule-sanrio",
        title="산리오 우주캡슐 보온보냉 텀블러 7종",
        tags=["텀블러", "보온보냉", "산리오"],
        icon="🚀",
        note="쿠로미·헬로키티 등 7종 우주캡슐 보온보냉 텀블러",
    ),
    105: dict(
        id="cshop-socks-fake-sanrio",
        title="삭피엔스 산리오 페이크삭스 양말 기획전",
        tags=["양말", "페이크삭스", "덧신"],
        icon="🧦",
        note="시나모롤·쿠로미·마이멜로디·헬로키티 발목 페이크삭스 기획전",
    ),
    104: dict(
        id="cshop-socks-winter-fullbody-sanrio",
        title="산리오 전신 겨울 수면양말",
        tags=["양말", "수면양말", "겨울"],
        icon="🧦",
        note="전신 캐릭터 프린트 겨울 수면양말",
    ),
}

# 64번 = 공개 샵에서 삭제된 상품
DELETE_ID = "cshop-9090-kitty-can-badge"
DELETE_SHOP_PRODUCT_ID = "1027380874236512"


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
        "sale_note": "2026-12-19 11:20 크리에이터샵 신규 등록 · 쇼핑 커넥트 제휴 링크",
        "channel_type": "online",
        "dday": {"type": "always"},
        "price_table": [
            {"name": src["productName"], "released": "12.19 등록", "price": won(disc), "channel": "크리에이터샵"}
        ],
        "channels": [{"label": "네이버 크리에이터샵 (오늘의키티)", "url": CSHOP_URL}],
        "stock_guide": STOCK_GUIDE,
        "specs": specs,
        "content_type": "sale",
        "note": (
            f"2026-12-19 11:30 네이버 크리에이터샵(오늘의키티) 공개 페이지에서 확인한 가격·이미지입니다. "
            f"{p['note']}. 배송비·재고·할인은 판매처 사정에 따라 달라질 수 있습니다."
        ),
    }


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    src = {x["seq"]: x for x in json.loads(SRC.read_text(encoding="utf-8"))["new"]}
    items = d["items"]
    total_before = len(items)

    # ---- 삭제: 64번 캔뱃지 ----
    target = [i for i in items if i["id"] == DELETE_ID]
    if len(target) != 1:
        raise SystemExit("[x] 삭제 대상이 정확히 1건이 아닙니다: %d" % len(target))
    t = target[0]
    if DELETE_SHOP_PRODUCT_ID not in json.dumps(t, ensure_ascii=False):
        raise SystemExit("[x] 삭제 대상 상품 번호가 예상과 다릅니다")
    if t.get("price") != "53,290원":
        raise SystemExit("[x] 삭제 대상 가격이 예상과 다릅니다: %s" % t.get("price"))
    items = [i for i in items if i["id"] != DELETE_ID]
    img = ROOT / "assets" / "items" / (DELETE_ID + ".jpg")
    if img.exists():
        img.unlink()
        print("deleted image:", img.relative_to(ROOT))

    # ---- 신규 12종: 104 → 115 순서로 insert(0) → 맨 앞이 115(최신) ----
    ids = {i["id"] for i in items}
    links = {i.get("affiliate_links", {}).get("naver") for i in items if i.get("affiliate_links")}
    added = []
    for seq in sorted(PRESENT):
        p = PRESENT[seq]
        s = src[seq]
        if p["id"] in ids:
            print("skip(이미 있음):", p["id"])
            continue
        if s["productUrl"] in links:
            print("skip(같은 제휴 링크):", p["id"])
            continue
        it = build_item(s, p)
        img = ROOT / it["image"].split("?")[0].lstrip("./")
        if not img.exists():
            raise SystemExit("[x] 이미지 없음: %s" % img)
        items.insert(0, it)
        added.append(p["id"])

    d["items"] = items
    d["updated"] = DATE
    DATA.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("deleted 1 · added %d · total %d → %d" % (len(added), total_before, len(items)))
    for a in added:
        print("  +", a)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
