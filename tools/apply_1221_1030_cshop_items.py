#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-21 회차 — 크리에이터샵 129~140번 신규 12종 중 중복 1종을 제외한 11종 반영.

- 공개 크리에이터샵 목록 API(인증 없이 조회)로 138개 전 목록을 읽어 data.json 과 대조.
  · shopProductSeq 1~140 중 누락 번호: 64, 67 (이미 정상 삭제 처리된 번호, 별도 조치 없음)
  · 신규 129~140번 중 132번(헬로키티 텀블러 보온컵 대용량 빨대형…)은
    기존 cshop-tumbler-straw-700-kitty(107번, 31,000원)와 상품 사진이 동일(워터마크만 다름)
    → 같은 헬로키티 빨대형 텀블러가 이미 등록되어 있어 중복으로 제외.
  · 나머지 11종을 data.json 맨 앞에 추가한다(오름차순 insert(0) → 맨 앞이 140번).
- 이미지는 shopping-phinf 원본을 assets/items/<id>.jpg 로 저장해 둔 뒤 실행한다.

    python3 tools/apply_1221_1030_cshop_items.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
SRC = ROOT / "tools" / "_collect_1221_cshop.json"

CSHOP_URL = "https://cshop.naver.com/todaykitty"
DATE = "2026-12-21"
LABEL = "상시 판매 · 12.21 확인"
IMG_VER = "2026122110"
WHEN = "2026-12-21 10:30"

STOCK_GUIDE = {
    "app": "네이버 크리에이터샵",
    "steps": [
        "오늘의키티 크리에이터샵에서 상품 카드를 눌러 판매처로 이동",
        "이동한 판매처에서 옵션·배송비·재고를 확인",
        "가격은 판매처 사정에 따라 달라질 수 있어 결제 직전 금액을 확인",
    ],
    "tip": "크리에이터샵을 거쳐 구매하면 같은 상품도 오늘의키티에 수수료가 적립됩니다. 가격은 원래 판매처와 같습니다.",
}

# §38 (2026-12-21, Muse)에 등록된 129~140번. 132번은 중복으로 제외한다.
EXCLUDED = {132}

PRESENT = {
    140: dict(
        id="cshop-keyring-hollybox-sanrio",
        title="산리오 HOLLYBOX 크리스마스 키링 상자 (헬로키티·쿠로미)",
        tags=["키링", "크리스마스", "선물박스", "HOLLYBOX"],
        icon="🎁",
        note="산리오 캐릭터즈 3종 크리스마스 키링 선물박스(HOLLY BOX)",
    ),
    139: dict(
        id="cshop-xmas-tree-kitty-doll",
        title="크리스마스 트리 헬로키티 인테리어 장식 인형",
        tags=["크리스마스", "트리", "인형", "인테리어"],
        icon="🎄",
        note="성탄절 트리 모양 헬로키티 장식 인형 (거실·책상 연말 인테리어 소품)",
    ),
    138: dict(
        id="cshop-pouch-cosmetic-large-sanrio",
        title="산리오 대용량 화장품 파우치 (헬로키티·쿠로미)",
        tags=["파우치", "화장품파우치", "대용량", "여행"],
        icon="👝",
        note="헬로키티·쿠로미 패턴의 대용량 화장품·세면도구 파우치 (여행·외출용)",
    ),
    137: dict(
        id="cshop-pouch-triangle-kitty",
        title="헬로키티 삼각 파우치 (포켓·카드·동전 수납)",
        tags=["파우치", "삼각파우치", "미니파우치", "카드수납"],
        icon="👛",
        note="헬로키티 얼굴이 그려진 삼각 파우치 (카드·동전·포켓 수납용)",
    ),
    136: dict(
        id="cshop-2027-calendar-wall-kitty",
        title="산리오 헬로키티 2027년 벽걸이 달력",
        tags=["달력", "벽걸이달력", "2027", "산리오"],
        icon="📅",
        note="2027년 헬로키티 핑크 벽걸이 달력",
    ),
    135: dict(
        id="cshop-stamp-perpetual-kitty",
        title="헬로키티 꼬망 만년 스탬프",
        tags=["스탬프", "만년스탬프", "도장", "다이어리"],
        icon="🔖",
        note="헬로키티 꼬망 만년 스탬프 (학원·선생님 칭찬 도장, 다이어리 꾸미기용)",
    ),
    134: dict(
        id="cshop-keyring-doll-9cm-sanrio",
        title="산리오 키링 인형 9cm (고양이)",
        tags=["키링", "인형키링", "열쇠고리", "9cm"],
        icon="🧸",
        note="한교동·시나모롤·포차코·폼폼푸린·쿠로미·마이멜로디·헬로키티 9cm 키링 인형",
    ),
    133: dict(
        id="cshop-keyring-gold-heart-doll-sanrio",
        title="산리오 골드 인형 키링 (골드 하트 키홀더)",
        tags=["키링", "인형키링", "골드", "백꾸"],
        icon="🔑",
        note="금색 하트 참이 달린 산리오 인형 키링 (키티·쿠로미·시나모롤·마이멜로디·포차코)",
    ),
    131: dict(
        id="cshop-blanket-flannel-nap-kitty",
        title="헬로키티 플란넬 낮잠 담요 150×110cm (MTK402)",
        tags=["담요", "플란넬", "무릎담요", "블랭킷"],
        icon="🧣",
        note="플란넬 소재 150×110cm 낮잠·무릎 담요 (MTK402) — 사무실·소파·캠핑용 숄 블랭킷",
    ),
    130: dict(
        id="cshop-socks-cotton-midtube-kitty",
        title="헬로키티 코튼 미드 튜브 양말",
        tags=["양말", "미드삭스", "코튼", "여성양말"],
        icon="🧦",
        note="헬로키티 코튼 미드 튜브 양말 (여성용)",
    ),
    129: dict(
        id="cshop-cap-baseball-kitty",
        title="헬로키티 여성 야구모자 (넓은챙 캐주얼 캡)",
        tags=["야구모자", "볼캡", "넓은챙", "모자"],
        icon="🧢",
        note="화이트 크라운·레드 챙의 헬로키티 자수 여성 야구모자",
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
            {"name": src["productName"], "released": "12.21 등록", "price": won(disc), "channel": "크리에이터샵"}
        ],
        "channels": [{"label": "네이버 크리에이터샵 (오늘의키티)", "url": CSHOP_URL}],
        "stock_guide": STOCK_GUIDE,
        "specs": specs,
        "content_type": "sale",
        "note": (
            f"2026-12-21 10:30 네이버 크리에이터샵(오늘의키티) 공개 목록에서 확인한 가격·이미지입니다. "
            f"{p['note']}. 배송비·재고·할인은 판매처 사정에 따라 달라질 수 있습니다."
        ),
    }


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    raw = json.loads(SRC.read_text(encoding="utf-8"))
    src = {x["seq"]: x for x in raw["new"] if x["seq"] not in EXCLUDED}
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
            print("skip(같은 제휴 링크):", p["id"])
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
