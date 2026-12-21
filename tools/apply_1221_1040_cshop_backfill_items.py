#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-21 소급 반영 — 크리에이터샵 미반영분 22종.

- 12-20 §35에서 Muse가 등록한 116~128번 13종
- 이전부터 사이트에 빠져 있던 크리에이터샵 9종 (84·85·87·88·91·93·94·97·98번)

공개 크리에이터샵 목록 API(https://gw-brandconnect.naver.com/creator-shop/query/creator-shops/1027120044737248/products,
인증 없이 조회, cursor 7페이지 138개)에서 22종의 shopProductSeq·channelProductNo·productName·productUrl·
상품명·판매가/정가/할인율/배송비·imageUrl 을 그대로 가져와 기존 cshop-* 스키마로 추가한다.
(판매처 실시간 크롤링 없음 — 공개 목록 API 스냅숏 값만 사용)

중복 점검:
- channelProductNo·productUrl·data.json 원문 검색, 기존 로컬 이미지 336장 dhash 지각 해시 대조,
  상품명 토큰 겹침, 육안 비교 결과 22종 모두 기존 항목과 다른 상품으로 확인 → 제외 0종.
- 127번(체크 패턴 2027 벽걸이 달력, 3,000원, channelProductNo 13729282311)은 기존
  136번 cshop-2027-calendar-wall-kitty(핑크 헬로키티 다이컷, 27,400원, channelProductNo 13750376890)와
  이미지·상품 번호가 모두 달라 별개 상품으로 반영.
- 97·98번 양말은 기존 cshop-socks-fashion-sanrio / fake 와 레이아웃만 비슷한 다른 디자인 세트.
- 124번 텀블러는 기존 cshop-tumbler-steel-350-kitty / one-touch-360 과 다른 디자인.
- 116번은 공개 목록에서 shoppingConnectLinked=false 로 쇼핑커넥트 제휴 링크가 아닌
  크리에이터샵 경유(redirect) 링크만 제공되어 비고에 명시.

이미지는 pstatic 원본을 assets/items/<id>.jpg 로 저장해 둔 뒤 실행한다.

    python3 tools/apply_1221_1040_cshop_backfill_items.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
SRC = ROOT / "tools" / "_collect_1221_cshop_backfill.json"

CSHOP_URL = "https://cshop.naver.com/todaykitty"
DATE = "2026-12-21"
LABEL = "상시 판매 · 12.21 확인"
IMG_VER = "2026122111"
WHEN = "2026-12-21 10:40"

STOCK_GUIDE = {
    "app": "네이버 크리에이터샵",
    "steps": [
        "오늘의키티 크리에이터샵에서 상품 카드를 눌러 판매처로 이동",
        "이동한 판매처에서 옵션·배송비·재고를 확인",
        "가격은 판매처 사정에 따라 달라질 수 있어 결제 직전 금액을 확인",
    ],
    "tip": "크리에이터샵을 거쳐 구매하면 같은 상품도 오늘의키티에 수수료가 적립됩니다. 가격은 원래 판매처와 같습니다.",
}

# 22종 정의 (seq → id/제목/태그/아이콘/설명). 116번은 제휴링크 여부가 달라 별도 표기.
PRESENT = {
    # 12-20 §35 등록분 116~128
    128: dict(
        id="cshop-notebook-math-quarter-kitty",
        title="헬로키티 4등분 수학 연습장",
        tags=["연습장", "수학", "노트", "학용품"],
        icon="📓",
        note="헬로키티 4등분 수학 연습장 (스프링 노트)",
    ),
    127: dict(
        id="cshop-2027-calendar-wall-gingham-kitty",
        title="헬로키티 2027년 벽걸이 달력 (체크 패턴)",
        tags=["달력", "벽걸이달력", "2027", "신년"],
        icon="📅",
        note="2027년 헬로키티 체크 패턴 벽걸이 달력 (신년 선물용). 기존 136번 다이컷 벽걸이 달력과는 다른 상품",
    ),
    126: dict(
        id="cshop-keyring-bakery-sanrio",
        title="산리오 베이커리 키링 인형 (빵 열쇠고리)",
        tags=["키링", "인형키링", "베이커리", "성수팝업"],
        icon="🥐",
        note="산리오 베이커리 컨셉 키링 인형 — 빵 모양 열쇠고리 (한교동·시나모롤·포차코·폼폼푸린·마이멜로디·헬로키티)",
    ),
    125: dict(
        id="cshop-keyring-doll-leopard-rihap",
        title="리햅 호피코트 태닝 키티 인형 키링",
        tags=["키링", "인형키링", "호피", "리햅"],
        icon="🐆",
        note="호피 코트를 입고 태닝한 키티 인형 키링 (리햅)",
    ),
    124: dict(
        id="cshop-tumbler-engraved-350-kitty",
        title="헬로키티 각인 텀블러 350ml (원터치 스텐 빨대텀블러 핑크)",
        tags=["텀블러", "원터치", "스텐", "350ml"],
        icon="🥤",
        note="헬로키티 각인 원터치 스텐 보온보냉 텀블러 350ml (핑크, 빨대형)",
    ),
    123: dict(
        id="cshop-mug-square-dot-kitty",
        title="헬로키티 사각 머그잔 (핑크·퍼플 도트)",
        tags=["머그컵", "사각머그", "도트", "커피잔"],
        icon="☕",
        note="핑크 얼굴·퍼플 도트 사각 머그잔 (사무실 커피잔)",
    ),
    122: dict(
        id="cshop-socks-orange-kitty-riseall",
        title="라이즈올5 헬로키티 여성 양말 (오렌지)",
        tags=["양말", "여성양말", "헬로키티", "라이즈올"],
        icon="🧦",
        note="헬로키티 프린트가 들어간 오렌지 컬러 여성 양말 (라이즈올5)",
    ),
    121: dict(
        id="cshop-pajama-long-white-kitty",
        title="화이트 헬로키티 긴팔 잠옷 세트",
        tags=["잠옷", "파자마", "긴팔", "홈웨어"],
        icon="🌙",
        note="화이트 바탕에 헬로키티 패턴이 가득한 긴팔 잠옷 세트",
    ),
    120: dict(
        id="cshop-pouch-ribbon-mini-sanrio",
        title="산리오 리본 미니 파우치 (헬로키티·시나모롤·쿠로미·마이멜로디)",
        tags=["파우치", "리본", "미니파우치", "산리오"],
        icon="👛",
        note="리본 손잡이가 달린 산리오 미니 파우치 4종 (쿠로미·마이멜로디·헬로키티·시나모롤)",
    ),
    119: dict(
        id="cshop-pouch-cosmetic-redkitty-large",
        title="헬로키티 대용량 화장품 파우치 가방 (레드키티·여행용 핸드백)",
        tags=["파우치", "화장품파우치", "대용량", "여행"],
        icon="👝",
        note="헬로키티 패턴 대용량 화장품·세면도구 파우치 가방 (여행·공항용 핸드백, 레드 키티)",
    ),
    118: dict(
        id="cshop-boardgame-tacocat-sanrio",
        title="타코캣 산리오캐릭터즈 보드게임 (헬로키티·포차코·시나모롤·마이멜로디)",
        tags=["보드게임", "타코캣", "산리오", "크리스마스선물"],
        icon="🎲",
        note="고양이 모양 카드로 즐기는 산리오캐릭터즈 보드게임 타코캣 (헬로키티·포차코·시나모롤·마이멜로디 등)",
    ),
    117: dict(
        id="cshop-xmas-tree-starbucks-kitty",
        title="스타벅스 X 헬로키티 크리스마스 미니 트리&오너먼트 세트",
        tags=["스타벅스", "크리스마스", "트리", "오너먼트"],
        icon="🎄",
        note="스타벅스 X 헬로키티 크리스마스 트리&오너먼트 세트",
    ),
    116: dict(
        id="cshop-hair-oil-loreal-kitty",
        title="로레알파리 엑스트라오디네리 오일 누드 100ml (헬로키티 한정기획·돈모 브러시 증정)",
        tags=["로레알", "헤어에센스", "헤어오일", "화이트머스크"],
        icon="🧴",
        note="로레알파리 X 헬로키티 한정기획 — 열보호·퍼퓸 헤어에센스(은은한 화이트머스크향) 100ml 세트, 헬로키티 돈모 브러시 증정. 쇼핑커넥트 제휴가 아닌 네이버 크리에이터샵 경유(redirect) 링크",
        no_affiliate=True,
    ),
    # 이전 미반영 9종
    98: dict(
        id="cshop-socks-casual-white-sanrio",
        title="삭피엔스 산리오 패션 캐주얼 긴 중목 양말 기획전 (화이트)",
        tags=["양말", "중목양말", "화이트", "삭피엔스"],
        icon="🧦",
        note="삭피엔스 산리오 패션 캐주얼 긴 중목 양말 기획전 — 화이트 바탕에 캐릭터 포인트",
    ),
    97: dict(
        id="cshop-socks-midcalf-sanrio",
        title="삭피엔스 산리오캐릭터즈 중목 양말 기획전",
        tags=["양말", "중목양말", "산리오", "삭피엔스"],
        icon="🧦",
        note="삭피엔스 산리오캐릭터즈 중목 양말 기획전 (시나모롤·마이멜로디·쿠로미·헬로키티·포차코)",
    ),
    94: dict(
        id="cshop-pouch-cosmetic-handle-large-kitty",
        title="헬로키티 대용량 화장품 파우치 (손잡이형·블랙·레드)",
        tags=["파우치", "화장품파우치", "대용량", "손잡이"],
        icon="👜",
        note="손잡이와 헬로키티 참이 달린 대용량 화장품 파우치 (블랙·레드 2색)",
    ),
    93: dict(
        id="cshop-pouch-cosmetic-black-square-kitty",
        title="헬로키티 소프트 사각 화장품 파우치 (블랙)",
        tags=["파우치", "화장품파우치", "블랙", "여행"],
        icon="👝",
        note="헬로키티 자수가 들어간 블랙 소프트 사각 화장품 파우치",
    ),
    91: dict(
        id="cshop-bottle-steel-pink-flower-kitty",
        title="헬로키티 스텐 보온 물병 (핑크 플라워)",
        tags=["물병", "텀블러", "보온병", "유아"],
        icon="🍶",
        note="헬로키티 플라워 프린트 핑크 스텐 보온 물병 (유아·아동용)",
    ),
    88: dict(
        id="cshop-keyring-doll-monotone-sanrio",
        title="산리오 키링 인형 모노톤 (한교동·시나모롤·쿠로미·마이멜로디)",
        tags=["키링", "인형키링", "모노톤", "산리오"],
        icon="🧸",
        note="회색·화이트 모노톤 산리오 키링 인형 (한교동·헬로키티·포차코·시나모롤·폼폼푸린·마이멜로디·쿠로미)",
    ),
    87: dict(
        id="cshop-sticker-friends-sanrio",
        title="산리오 프렌즈 캐릭터 스티커 (헬로키티·쿠로미·마이멜로디)",
        tags=["스티커", "다꾸", "산리오", "캐릭터"],
        icon="✨",
        note="산리오 프렌즈 캐릭터 스티커 6종 세트 (헬로키티·쿠로미·마이멜로디 등)",
    ),
    85: dict(
        id="cshop-mug-ceramic-character-390-sanrio",
        title="산리오 캐릭터 도자기 머그컵 390ml (헬로키티·쿠로미)",
        tags=["머그컵", "도자기", "390ml", "캐릭터"],
        icon="☕",
        note="캐릭터 얼굴 모양 도자기 머그컵 390ml (쿠로미·헬로키티)",
    ),
    84: dict(
        id="cshop-mug-ceramic-milk-350-kitty",
        title="세라믹 우유 머그컵 350ml (헬로키티·쿠로미·마이멜로디)",
        tags=["머그컵", "세라믹", "350ml", "우유컵"],
        icon="☕",
        note="우유빛 세라믹 머그컵 350ml (헬로키티·쿠로미·마이멜로디 라인)",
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
        "sale_note": f"{WHEN} 크리에이터샵 소급 등록 · {link_kind}",
        "channel_type": "online",
        "dday": {"type": "always"},
        "price_table": [
            {"name": src["productName"], "released": "12.21 반영", "price": won(disc), "channel": "크리에이터샵"}
        ],
        "channels": [{"label": "네이버 크리에이터샵 (오늘의키티)", "url": CSHOP_URL}],
        "stock_guide": STOCK_GUIDE,
        "specs": specs,
        "content_type": "sale",
        "note": (
            f"2026-12-21 10:40 네이버 크리에이터샵(오늘의키티) 공개 목록에서 확인한 가격·이미지입니다. "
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
