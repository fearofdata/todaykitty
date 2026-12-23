#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-23 크리에이터샵 신규 반영 — §44(2026-12-23, Muse) 153~164번 12종.

공개 크리에이터샵 목록 API(https://gw-brandconnect.naver.com/creator-shop/query/creator-shops/1027120044737248/products,
인증 없이 조회, cursor 9페이지 162개)에서 153~164번의 shopProductSeq·channelProductNo·productName·productUrl·
판매가/정가/할인율/배송비·imageUrl 을 그대로 가져와 기존 cshop-* 스키마로 추가한다.
(판매처 실시간 크롤링 없음 — 공개 목록 API 스냅숏 값만 사용)

중복 점검:
- channelProductNo·productUrl·data.json 원문 검색, 기존 로컬 이미지 429장 dhash 지각 해시 대조, 상품명 토큰
  겹침, 육안 비교.
- 12종 모두 기존 data.json·이미지와 중복 없음(최소 dhash 거리 9.4% — 164번 vs seven-diary, 상이).
- 154번 Christmas 플란넬 담요는 기존 cshop-blanket-flannel-nap-kitty(MTK402 일반 디자인)와 다른 크리스마스 한정 디자인,
  162번 대왕 키캡 키링 26구는 기존 2구 키캡 키링(cshop-keyring-keycap-3d-clicker)과 다른 상품,
  163번 미니 씰 스티커는 기존 다꾸 스티커와 다른 원형 씰 스티커로 각각 별개 상품 확인 → 반영.
- 156번 퀼팅 체크 화장품 파우치는 기존 대용량 화장품 파우치(레드키티·블랙 등)와 디자인·소재가 달라 별개 확인.

이미지는 pstatic 원본을 assets/items/<id>.jpg 로 저장해 둔 뒤 실행한다.

    python3 tools/apply_1223_cshop_items.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
SRC = ROOT / "tools" / "_collect_1223_cshop.json"

CSHOP_URL = "https://cshop.naver.com/todaykitty"
DATE = "2026-12-23"
LABEL = "상시 판매 · 12.23 확인"
IMG_VER = "2026122301"
WHEN = "2026-12-23 10:20"

STOCK_GUIDE = {
    "app": "네이버 크리에이터샵",
    "steps": [
        "오늘의키티 크리에이터샵에서 상품 카드를 눌러 판매처로 이동",
        "이동한 판매처에서 옵션·배송비·재고를 확인",
        "가격은 판매처 사정에 따라 달라질 수 있어 결제 직전 금액을 확인",
    ],
    "tip": "크리에이터샵을 거쳐 구매하면 같은 상품도 오늘의키티에 수수료가 적립됩니다. 가격은 원래 판매처와 같습니다.",
}

# 12종 정의 (seq → id/제목/태그/아이콘/설명)
PRESENT = {
    164: dict(
        id="cshop-sticker-kittyholic-deco",
        title="산리오 캐릭터즈 다꾸 스티커 (헬로키티·일본직수입)",
        tags=["스티커", "다꾸", "산리오", "일본직수입"],
        icon="🌸",
        note="산리오 캐릭터즈 다이어리 꾸미기 스티커 — 헬로키티를 비롯한 캐릭터 일러스트와 프레임이 들어간 일본직수입 다꾸 스티커",
    ),
    163: dict(
        id="cshop-sticker-seal-mini-kitty",
        title="헬로키티 미니 원형 씰 스티커 (다이어리·폰 다꾸)",
        tags=["스티커", "씰", "다꾸", "문구"],
        icon="✨",
        note="작은 원형 씰 모양 헬로키티 미니 스티커 — 다이어리·폰 꾸미기용 (도트·리본 등 소형 씰)",
    ),
    162: dict(
        id="cshop-keyring-keycap-26-clicker-sanrio",
        title="산리오 대왕 키캡 키링 26구 (클리커·헬로키티·쿠로미·시나모롤·마이멜로디)",
        tags=["키링", "키캡", "키보드", "산리오"],
        icon="⌨️",
        note="26구 키캡이 들어간 산리오캐릭터즈 대왕 키보드 키캡 키링 (클리커) — 헬로키티·쿠로미·시나모롤·마이멜로디",
    ),
    161: dict(
        id="cshop-keyring-doll-mermaid-sanrio",
        title="산리오 인어공주 인형 키링 10cm (헬로키티·시나모롤·마이멜로디·쿠로미·포차코·폼폼푸린)",
        tags=["키링", "인형키링", "인어공주", "산리오"],
        icon="🧜",
        note="인어공주 의상의 산리오캐릭터즈 인형 키링 10cm — 헬로키티·시나모롤·마이멜로디·쿠로미·포차코·폼폼푸린 6종",
    ),
    160: dict(
        id="cshop-shower-filter-vitamin-kitty",
        title="바른생활수 산리오 비타민 샤워필터 헬로키티 (1+1)",
        tags=["샤워필터", "생활용품", "바른생활수", "헬로키티"],
        icon="🚿",
        note="바른생활수 산리오캐릭터즈 비타민 샤워필터 (헬로키티) — 염소·녹물 제거, 1+1 기획",
    ),
    159: dict(
        id="cshop-tissue-pinkribbon-double-kitty",
        title="헬로키티 4겹 양면더블데코 핑크리본 화장지",
        tags=["화장지", "생활용품", "핑크리본"],
        icon="🧻",
        note="핑크 리본 헬로키티 디자인의 4겹 양면 더블데코 화장지",
    ),
    158: dict(
        id="cshop-tee-spao-longsleeve-kitty",
        title="스파오 헬로키티 코튼스판 라운드넥 긴팔티 (SPLAG49U09)",
        tags=["티셔츠", "스파오", "SPAO", "긴팔"],
        icon="👕",
        note="스파오(SPAO) 헬로키티 코튼스판 라운드넥 긴팔티 — 화이트, 품번 SPLAG49U09",
    ),
    157: dict(
        id="cshop-tee-uniqlo-kitty-navy",
        title="유니클로 산리오 헬로키티 반팔 티셔츠 (네이비·26SS)",
        tags=["티셔츠", "유니클로", "반팔", "패션"],
        icon="👕",
        note="유니클로 산리오 헬로키티 캐릭터 반팔 티셔츠 (네이비, 26SS, 면 100%) — 기존 유니클로 UT 리본 컬렉션과는 다른 상품",
    ),
    156: dict(
        id="cshop-pouch-quilt-check-kitty",
        title="헬로키티 퀼팅 체크 화장품 파우치 (대용량·핑크)",
        tags=["파우치", "화장품파우치", "퀼팅", "체크"],
        icon="👝",
        note="핑크 체크 퀼팅 소재의 헬로키티 대용량 화장품·여행 파우치 — 헬로키티 패치와 손잡이 포함",
    ),
    155: dict(
        id="cshop-pouch-tanning-drawstring-sanrio",
        title="산리오 하와이안 태닝 조리개 미니 파우치 (헬로키티·쿠로미·마이멜로디·포차코·폼폼푸린)",
        tags=["파우치", "태닝", "조리개", "산리오"],
        icon="👛",
        note="산리오 하와이안 태닝 시리즈의 조리개 미니 파우치 — 헬로키티·쿠로미·마이멜로디·포차코·폼폼푸린 5종",
    ),
    154: dict(
        id="cshop-blanket-christmas-flannel-sanrio",
        title="산리오 크리스마스 플란넬 낮잠 담요 150×110cm (헬로키티·쿠로미 등)",
        tags=["담요", "크리스마스", "플란넬", "산리오"],
        icon="🎄",
        note="크리스마스 일러스트의 산리오 캐릭터 플란넬 무릎·낮잠 담요 150×110cm — 크리스마스 한정 디자인 (기존 MTK402 일반 담요와 별개)",
    ),
    153: dict(
        id="cshop-storage-bingsu-hollybox",
        title="산리오 빙수 모양 수납함 (HOLLYBOX 크리스마스 한정·헬로키티·시나모롤)",
        tags=["수납함", "크리스마스", "HOLLYBOX", "산리오"],
        icon="🍧",
        note="빙수 그릇에 캐릭터가 올라간 산리오캐릭터즈 크리스마스 한정 HOLLYBOX 수납함 — 헬로키티·시나모롤",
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
        "sale_note": f"{WHEN} 크리에이터샵 신규 등록 · 쇼핑 커넥트 제휴 링크",
        "channel_type": "online",
        "dday": {"type": "always"},
        "price_table": [
            {"name": src["productName"], "released": "12.23 반영", "price": won(disc), "channel": "크리에이터샵"}
        ],
        "channels": [{"label": "네이버 크리에이터샵 (오늘의키티)", "url": CSHOP_URL}],
        "stock_guide": STOCK_GUIDE,
        "specs": specs,
        "content_type": "sale",
        "note": (
            f"2026-12-23 10:20 네이버 크리에이터샵(오늘의키티) 공개 목록에서 확인한 가격·이미지입니다. "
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
