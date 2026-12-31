#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-31 10:05 '타 채널 일일 소싱' — 신규 22건 등록.

원칙: **실시간 가격 확인·가격 기입 없이 검증된 상품 링크만 반영**.
- 국내(현대Hmall 쥬얼리)는 가격을 '판매처 확인'으로 둔다.
- 일본 공식 발표·보도와 국내 출시 보도는 기사에 표시된 가격만 옮긴다.

뉴스 신상 (4)
1) kr-seven-sanrio-newyear-goods-2027 — 세븐일레븐 산리오캐릭터즈 신년 기획 굿즈 7종 (2026-12-30 출시)
2) jp-uniqlo-sanrio-baby-pajama-2027 — 유니클로 산리오캐릭터즈 베이비 파자마 3종 (2027-01-01 발매)
3) kr-sombrilla-hello-kitty-vibes-2027 — Sombrilla(솜브리야) × 헬로키티 'Vibes & Glitter' 2027 신작 8종 (2027-01-01)
4) jp-hiroshima-toshogu-sanrio-omamori-2027 — 히로시마 도쇼구 산리오캐릭터즈 오마모리 7종 (2027-01-01 수여 시작)

프리미엄 쥬얼리 (18) — 현대Hmall 산리오 헬로키티주얼리 (전날 재확인 후보 포함)
5) kr-jewelry-twin-necklace-white-hlsn180-kitty — 트윈목걸이 (화이트) HLSN180 (2249965757)
6) kr-jewelry-twin-necklace-pink-hlsn180p-kitty — 트윈목걸이 (핑크) HLSN180-P (2249965614)
7) kr-jewelry-14k-gold-ribbon-pearl-earrings-hlge251p-kitty — 14K골드 리본진주 귀걸이 HLGE251-P (2250637636)
8) kr-jewelry-14k-gold-pearl-earrings-hlge253p-kitty — 14K골드 진주 귀걸이 HLGE253-P (2250637583)
9) kr-jewelry-14k-gold-heart-kitty-earrings-hlge265p-kitty — 14K골드 하트키티 귀걸이 HLGE265-P (2250637548)
10) kr-jewelry-14k-gold-petite-ring-earrings-hlge301-kitty — 14K골드 쁘띠 원터치 귀걸이 HLGE301 (2250637647)
11) kr-jewelry-14k-gold-petite-ribbon-ring-earrings-hlge302-kitty — 14K골드 쁘띠 리본 원터치 귀걸이 HLGE302 (2250637857)
12) kr-jewelry-14k-gold-petite-ring-earrings-hlge402-kitty — 14K골드 쁘띠 원터치 귀걸이 HLGE402 (2250637674)
13) kr-jewelry-14k-gold-petite-ring-earrings-hlge403-kitty — 14K골드 쁘띠 원터치 귀걸이 HLGE403 (2250637653)
14) kr-jewelry-14k-gold-heart-kitty-necklace-hlgn297p-kitty — 14K골드 하트키티 목걸이 HLGN297-P (2250637680)
15) kr-jewelry-14k-gold-heart-necklace-hlgn299p-kitty — 14K골드 하트 목걸이 HLGN299-P (2250637639)
16) kr-jewelry-14k-gold-moving-kitty-necklace-hlgn383-kitty — 무빙컬렉션 14K골드 움직이는 헬로키티 목걸이 HLGN383 (2250637591)
17) kr-jewelry-14k-gold-lab-diamond-ribbon-necklace-hlgn36901lab-kitty — 14K골드 1부 랩그로운 다이아몬드 리본 목걸이 HLGN36901LAB (2250637679)
18) kr-jewelry-14k-gold-pearl-pin-earrings-hlge318p-kitty — 14K골드 시그니쳐 테두리 진주 침 귀걸이 HLGE318-P (2250637651)
19) kr-jewelry-14k-gold-double-pearl-pin-earrings-hlge319p-kitty — 14K골드 시그니쳐 쌍 진주 침 귀걸이 HLGE319-P (2250637688)
20) kr-jewelry-signature-silver-ball-chain-necklace-hlsn340w-kitty — 시그니처 실버 볼체인 목걸이 HLSN340W (2249965574)
21) kr-jewelry-signature-silver-long-necklace-hlsn430w-kitty — 시그니처 실버 롱 목걸이 L사이즈 HLSN430W (2249965185)
22) kr-jewelry-silver-italy-stone-chain-necklace-hlsn411pw-kitty — 실버 이태리 스톤 체인 목걸이 HLSN411PW (2249965925)

    python3 tools/apply_1231_sourcing.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
DATE = "2026-12-31"
IMG_VER = "2026123101"

SSG_BRAND_URL = "https://shinsegaemall.ssg.com/disp/brandShop.ssg?brandId=2000003047"


def base(**kw):
    b = {
        "date": DATE,
        "affiliate_links": {},
        "direct_url": "https://todaykitty.kr/#" + kw["id"],
        "image": f"./assets/items/{kw['id']}.jpg?v={IMG_VER}",
    }
    b.update(kw)
    return b


# ================================================================ 1. 세븐일레븐 신년 굿즈
SEVEN = base(
    id="kr-seven-sanrio-newyear-goods-2027",
    date_label="12.30 출시 · 세븐일레븐",
    badge="신년 한정",
    category="편의점·마트",
    title="세븐일레븐 산리오캐릭터즈 신년 기획 굿즈 7종 (마그넷 봉제인형 키링·부적 키링·댕기 스크런치)",
    subtitle="2026.12.30 출시 · 마그넷 짝꿍 봉제인형 키링 4종 각 19,800원 · 랜덤 부적 키링 3,500원 · 헬로키티 비즈스트랩 키링 12,900원 · 헬로키티 댕기 스크런치 19,800원",
    imageCredit="연합뉴스 (세븐일레븐 제공)",
    store="세븐일레븐 전국 매장",
    price="3,500~19,800원",
    icon="🧧",
    link="https://www.yna.co.kr/view/AKR20261231024300030",
    link_label="출시 보도 (연합뉴스 12.31)",
    tags=["헬로키티", "산리오", "세븐일레븐", "신년", "부적키링", "키링", "스크런치", "한정", "편의점"],
    sale_method="현장 판매",
    sale_note="2026-12-30 출시 · 세븐일레븐 전국 매장 · 점포별 입고 수량 한정",
    channel_type="offline",
    dday={"type": "ongoing", "from": "2026-12-30"},
    price_table=[
        {"name": "마그넷 짝꿍 봉제인형 키링 4종 (헬로키티·디어다니엘·마이멜로디·마이스윗피아노)", "released": "12.30", "price": "각 19,800원", "channel": "세븐일레븐"},
        {"name": "산리오캐릭터즈 랜덤 부적 키링 (전 5종 랜덤)", "released": "12.30", "price": "3,500원", "channel": "세븐일레븐"},
        {"name": "헬로키티 비즈스트랩 키링", "released": "12.30", "price": "12,900원", "channel": "세븐일레븐"},
        {"name": "헬로키티 댕기 스크런치 (머리끈)", "released": "12.30", "price": "19,800원", "channel": "세븐일레븐"},
    ],
    channels=[
        {"label": "출시 보도 (연합뉴스 2026.12.31)", "url": "https://www.yna.co.kr/view/AKR20261231024300030"},
        {"label": "보도 (뉴스핌 12.31)", "url": "https://member.newspim.com/news/view/20261231000077"},
        {"label": "보도 (ZDNet 코리아 12.31)", "url": "https://zdnet.co.kr/view/?no=20261231083607"},
    ],
    stock_guide={
        "app": "세븐일레븐 앱",
        "steps": [
            "세븐일레븐 앱 실행 → '재고찾기'에서 상품명 검색",
            "마그넷 짝꿍 봉제인형 키링 4종 · 랜덤 부적 키링 · 헬로키티 비즈스트랩 키링 · 헬로키티 댕기 스크런치 구성",
            "점포별 입고 수량이 한정이라 앱 재고 표시 후 방문 전 전화로 남은 수량 확인",
        ],
        "tip": "앱 재고는 입고 반영까지 최대 2일 걸릴 수 있습니다.",
    },
    specs=[
        ["출시", "2026-12-30"],
        ["판매처", "세븐일레븐 전국 매장"],
        ["구성", "마그넷 짝꿍 봉제인형 키링 4종 · 랜덤 부적 키링 · 헬로키티 비즈스트랩 키링 · 헬로키티 댕기 스크런치"],
        ["가격", "키링 3,500~19,800원"],
        ["재고", "점포별 입고·재고 상이 (세븐일레븐 앱 재고찾기)"],
    ],
    note="2026-12-31 연합뉴스·뉴스핌·ZDNet 코리아 보도에서 확인했습니다. 세븐일레븐이 새해를 맞아 산리오캐릭터즈 신년 기획 굿즈 7종을 출시했습니다. 헬로키티는 마그넷 봉제인형 키링·비즈스트랩 키링·댕기 스크런치에 포함됩니다.",
    content_type="sale",
    role="revenue",
    season_themes=["신년"],
    curation_themes=["패션·소품"],
    dm_keyword="키티신년굿즈",
)

# ================================================================ 2. 유니클로 베이비 파자마
UNIQLO = base(
    id="jp-uniqlo-sanrio-baby-pajama-2027",
    date_label="2027.1.1 발매 · D-1",
    badge="일본 현지",
    category="글로벌",
    title="유니클로 산리오캐릭터즈 베이비 파자마 3종 (헬로키티·헬로키티&미미·포차코&시나모롤)",
    subtitle="2027.1.1 발매 · 각 2,490엔 · 80~120cm (120 사이즈는 온라인 한정) · 온라인스토어 8:15부터",
    imageCredit="© 2026 SANRIO CO., LTD. / ユニクロ",
    store="유니클로 베이비 상품 취급 매장 · 유니클로 온라인스토어 (일본)",
    price="각 2,490엔 (세금 포함)",
    icon="🛌",
    link="https://www.inside-games.jp/article/2026/12/31/193536.html",
    link_label="발매 보도 (インサイド 12.31)",
    tags=["일본", "산리오", "헬로키티", "유니클로", "파자마", "베이비", "아동복", "신년"],
    sale_method="온·오프라인",
    sale_note="2027-01-01 발매 · 유니클로 베이비 상품 취급 매장 및 온라인스토어 (온라인은 같은 날 8:15 시작) · 80~120cm 5사이즈, 120은 온라인 한정",
    channel_type="both",
    dday={"type": "upcoming", "from": "2027-01-01", "label": "발매"},
    price_table=[
        {"name": "01 OFF WHITE (헬로키티)", "released": "2027.1.1", "price": "2,490엔", "channel": "유니클로"},
        {"name": "10 PINK (헬로키티&미미)", "released": "2027.1.1", "price": "2,490엔", "channel": "유니클로"},
        {"name": "60 LIGHT BLUE (포차코&시나모롤)", "released": "2027.1.1", "price": "2,490엔", "channel": "유니클로"},
    ],
    channels=[
        {"label": "발매 보도 (インサイド 2026.12.31)", "url": "https://www.inside-games.jp/article/2026/12/31/193536.html"},
    ],
    stock_guide={
        "app": "유니클로 온라인스토어 (일본)",
        "steps": [
            "2027-01-01(금·공휴일) 전국 유니클로 베이비 상품 취급 매장 및 온라인스토어에서 발매",
            "온라인스토어는 같은 날 8:15부터 판매",
            "사이즈 80~120cm 5종 · 120 사이즈는 온라인스토어 한정",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 취급 매장은 유니클로 공식 사이트에서 확인하세요.",
    },
    specs=[
        ["발매", "2027-01-01(금·공휴일) · 온라인스토어 8:15 시작"],
        ["브랜드", "유니클로 × 산리오 캐릭터즈"],
        ["라인업", "베이비 파자마 3종 — 헬로키티 / 헬로키티&미미 / 포차코&시나모롤"],
        ["사이즈", "80~120cm 5사이즈 (120은 온라인스토어 한정)"],
        ["가격", "각 2,490엔 (세금 포함)"],
    ],
    note="2026-12-31 インサイド 보도에서 확인했습니다. 유니클로가 2027년 1월 1일 베이비용 '산리오캐릭터즈 パジャマ' 3종을 발매합니다. 헬로키티 단독 디자인과 헬로키티&미미 디자인이 포함됩니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    content_type="global",
    role="bait",
    season_themes=["신년"],
    curation_themes=["패션·소품"],
    dm_keyword="키티유니클로파자마",
)

# ================================================================ 3. Sombrilla × 헬로키티
SOMBRILLA = base(
    id="kr-sombrilla-hello-kitty-vibes-2027",
    date_label="2027.1.1 발매 · D-1",
    badge="한정 콜라보",
    category="패션·언더웨어",
    title="Sombrilla(솜브리야) × 헬로키티 'Vibes & Glitter' 2027 신작 8종 (스노클 마스크·숏핀·비치타월·피크닉매트·소프트드라이백)",
    subtitle="2027.1.1 발매 · 스노클 마스크 2색·숏핀 2종·비치타월·피크닉매트 (소프트드라이백 2종은 1.11) · 공식 온라인 11:00·성수 쇼룸 13:00",
    imageCredit="© 2026 SANRIO CO., LTD. / Sombrilla",
    store="Sombrilla 공식 온라인숍 · Sombrilla 성수 쇼룸",
    price="가격 미정 (상품 준비중)",
    icon="🤿",
    link="https://www.k-trendtimes.com/articles/sombrilla-8-1-1-261230",
    link_label="발매 보도 (K-TREND TIMES 12.30)",
    tags=["헬로키티", "산리오", "Sombrilla", "솜브리야", "비치", "스노클", "숏핀", "비치타월", "피크닉매트", "소프트드라이백", "콜라보", "한정"],
    sale_method="온·오프라인",
    sale_note="2027-01-01(금) 공식 온라인숍 11:00 · 성수 쇼룸 13:00 · 소프트드라이백 5L·10L 2종은 2027-01-11(월) 발매 예정",
    channel_type="both",
    dday={"type": "upcoming", "from": "2027-01-01", "label": "발매"},
    price_table=[
        {"name": "Snorkel Mask (Hello Kitty) Vibes Blue / Vibes Pink", "released": "2027.1.1", "price": "상품 준비중", "channel": "Sombrilla"},
        {"name": "Short Fin (Hello Kitty) Vibes Glitter / Vibes PPP", "released": "2027.1.1", "price": "상품 준비중", "channel": "Sombrilla"},
        {"name": "Beach Towel (Hello Kitty) Vibes", "released": "2027.1.1", "price": "상품 준비중", "channel": "Sombrilla"},
        {"name": "Picnic Mat (Hello Kitty) Vibes", "released": "2027.1.1", "price": "상품 준비중", "channel": "Sombrilla"},
        {"name": "Soft DryBag 5L / 10L (Hello Kitty) Vibes", "released": "2027.1.11", "price": "상품 준비중", "channel": "Sombrilla"},
    ],
    channels=[
        {"label": "발매 보도 (K-TREND TIMES 2026.12.30)", "url": "https://www.k-trendtimes.com/articles/sombrilla-8-1-1-261230"},
        {"label": "Sombrilla Hello Kitty edition (공식)", "url": "https://sombrilla.me/product/list.html?cate_no=51"},
    ],
    stock_guide={
        "app": "Sombrilla 공식 온라인숍 · 성수 쇼룸",
        "steps": [
            "2027-01-01(금) Sombrilla 공식 온라인숍 11:00 오픈 · 서울 성수 쇼룸 13:00 오픈",
            "스노클 마스크 2색 · 숏핀 2종 · 비치타월 · 피크닉매트는 1월 1일, 소프트드라이백 5L·10L 2종은 1월 11일 발매 예정",
            "신라 인터넷 면세점 취급 일정은 추후 안내 예정",
        ],
        "tip": "2026-12-31 시점 공식 온라인숍에서 가격은 '상품 준비중'으로 표시됩니다. 판매처에서 확인하세요.",
    },
    specs=[
        ["발매", "2027-01-01(금) 공식 온라인 11:00 · 성수 쇼룸 13:00 (소프트드라이백 2종은 2027-01-11)"],
        ["브랜드", "Sombrilla (솜브리야 · 한국) × 헬로키티"],
        ["라인업", "8종 — 스노클 마스크 2색 · 숏핀 2종 · 비치타월 · 피크닉매트 · 소프트드라이백 5L·10L"],
        ["가격", "미정 (공식 온라인숍 '상품 준비중')"],
        ["판매처", "Sombrilla 공식 온라인숍 · 성수 쇼룸"],
    ],
    note="2026-12-30 K-TREND TIMES 보도와 Sombrilla 공식 온라인숍에서 확인했습니다. Sombrilla의 2027년 헬로키티 컬렉션 'Vibes & Glitter' 8종입니다. 12-31 시점 공식 온라인숍 가격은 '상품 준비중'으로 표시되어 가격을 적지 않았습니다.",
    content_type="sale",
    role="revenue",
    season_themes=["신년"],
    curation_themes=["여행·테마파크", "패션·소품"],
    dm_keyword="키티솜브리야",
)

# ================================================================ 4. 히로시마 도쇼구 오마모리
HIROSHIMA = base(
    id="jp-hiroshima-toshogu-sanrio-omamori-2027",
    date_label="2027.1.1 수여 시작 · D-1",
    badge="일본 현지",
    category="글로벌",
    title="히로시마 도쇼구 산리오캐릭터즈 오마모리 7종 (헬로키티·마이멜로디·크로미·시나모롤 등)",
    subtitle="2027.1.1 9:00부터 수여 · 7종 각 초의 800엔 · 1인 1체 · 현장 수여만 (우송·예약 불가)",
    imageCredit="© 2026 SANRIO CO., LTD. / 広島東照宮",
    store="히로시마 도쇼구 (히로시마시 히가시구 후타바노사토)",
    price="각 800엔 (初穂料)",
    icon="🎐",
    link="https://kawaii.navilly.com/info/hiroshima-toshogu-sanrio-omamori-20270101/",
    link_label="수여 안내 (kawaiiナビ 12.28)",
    tags=["일본", "산리오", "헬로키티", "히로시마", "도쇼구", "오마모리", "신년", "한정"],
    sale_method="현장 판매",
    sale_note="2027-01-01(금·공휴일) 9:00부터 수여 · 히로시마 도쇼구 · 1인 1체 · 현장만 (우송·예약·보관 불가) · 현금만",
    channel_type="offline",
    dday={"type": "upcoming", "from": "2027-01-01", "label": "수여 시작"},
    price_table=[
        {"name": "산리오캐릭터즈 오마모리 7종 (헬로키티·마이멜로디·크로미·시나모롤·포차코·포무포무푸린·마이스위트피아노)", "released": "2027.1.1", "price": "각 800엔", "channel": "히로시마 도쇼구"},
    ],
    channels=[
        {"label": "수여 안내 (kawaiiナビ 2026.12.28)", "url": "https://kawaii.navilly.com/info/hiroshima-toshogu-sanrio-omamori-20270101/"},
        {"label": "보도 (히로시마 경제신문)", "url": "https://hiroshima.keizai.biz/headline/4785/"},
    ],
    stock_guide={
        "app": "히로시마 도쇼구 (현지)",
        "steps": [
            "2027-01-01(금·공휴일) 9:00부터 수여 시작",
            "7종 — 헬로키티·마이멜로디·크로미·시나모롤·포차코·포무포무푸린·마이스위트피아노",
            "초의 800엔 · 현금만 · 1인 1체 · 우송·예약·보관 불가 (본인 방문만)",
        ],
        "tip": "수량 한정이고 원일 초참이 혼잡합니다. 시나모롤 25주년 오마모리는 2027년 1월 중순 추가 예정입니다.",
    },
    specs=[
        ["수여 시작", "2027-01-01(금·공휴일) 9:00"],
        ["장소", "히로시마 도쇼구 (広島東照宮 · 히로시마시 히가시구)"],
        ["종류", "7종 — 헬로키티·마이멜로디·크로미·시나모롤·포차코·포무포무푸린·마이스위트피아노"],
        ["초의", "각 800엔 (현금만)"],
        ["제한", "수량 한정 · 1인 1체 · 현장 수여만 (우송·예약 불가)"],
    ],
    note="2026-12-28 kawaiiナビ·히로시마 경제신문 보도에서 확인했습니다. 히로시마 도쇼구가 2027년 원일부터 산리오캐릭터즈 오마모리 7종을 수여합니다. 현장 수여만 하며 온라인 판매는 없습니다.",
    content_type="global",
    role="bait",
    season_themes=["신년"],
    curation_themes=["여행·테마파크"],
    dm_keyword="키티오마모리",
)


# ================================================================ JEWELRY (18)
def jewelry(id_, title, subtitle, slitm, code, kind, material, dm, note, tags,
            extra_specs=None, icon="💍", country="중국"):
    link = f"https://www.hmall.com/md/pda/itemPtc?slitmCd={slitm}"
    specs = [
        ["종류", kind],
        ["브랜드", "산리오 헬로키티주얼리 (제조·판매 쥬얼밸리)"],
        ["소재", material],
    ]
    specs += [
        ["품번", code],
        ["제조국", country],
        ["판매처", "현대Hmall·신세계몰"],
        ["가격", "판매처 확인"],
    ]
    if extra_specs:
        specs = extra_specs + specs
    return {
        "id": id_,
        "date": DATE,
        "date_label": "상시 판매 · 12.31 확인",
        "badge": "프리미엄 쥬얼리",
        "category": "패션·언더웨어",
        "title": title,
        "subtitle": subtitle,
        "image": f"./assets/items/{id_}.jpg?v={IMG_VER}",
        "imageCredit": "산리오 헬로키티주얼리 (쥬얼밸리) / 현대Hmall·신세계몰",
        "store": "현대Hmall·신세계몰 (온라인)",
        "price": "판매처 확인",
        "icon": icon,
        "link": link,
        "link_label": "현대Hmall 상품 페이지",
        "affiliate_links": {},
        "tags": tags,
        "sale_method": "온라인 판매",
        "sale_note": f"현대Hmall·신세계몰 온라인 판매 · 품번 {code}",
        "channel_type": "online",
        "dday": {"type": "always"},
        "price_table": [],
        "channels": [
            {"label": "현대Hmall 상품 페이지", "url": link},
            {"label": "신세계몰 헬로키티 브랜드관", "url": SSG_BRAND_URL},
        ],
        "stock_guide": {
            "app": "현대Hmall · 신세계몰",
            "steps": [
                f"판매처에서 '헬로키티주얼리' 또는 품번 {code}를 검색",
                subtitle,
                "상품 페이지에서 재고·가격·배송 일정 확인",
            ],
            "tip": "가격·할인은 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
        },
        "specs": specs,
        "note": note,
        "content_type": "sale",
        "role": "revenue",
        "season_themes": ["연말 선물"],
        "curation_themes": ["패션·소품"],
        "dm_keyword": dm,
        "direct_url": f"https://todaykitty.kr/#{id_}",
    }


JEWELRY = [
    jewelry(
        "kr-jewelry-twin-necklace-white-hlsn180-kitty",
        "산리오 헬로키티주얼리 트윈목걸이 (화이트) HLSN180",
        "프리미엄 실버 트윈목걸이 (화이트) · 현대Hmall·신세계몰",
        "2249965757", "HLSN180", "목걸이", "실버", "키티트윈목걸이",
        "2026-12-31 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 트윈목걸이(화이트) HLSN180입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "트윈", "화이트", "실버", "프리미엄", "쥬얼리"],
        [["특징", "트윈목걸이 (화이트)"]],
    ),
    jewelry(
        "kr-jewelry-twin-necklace-pink-hlsn180p-kitty",
        "산리오 헬로키티주얼리 트윈목걸이 (핑크) HLSN180-P",
        "프리미엄 실버 트윈목걸이 (핑크) · 현대Hmall·신세계몰",
        "2249965614", "HLSN180-P", "목걸이", "실버", "키티트윈핑크",
        "2026-12-31 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 트윈목걸이(핑크) HLSN180-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "트윈", "핑크", "실버", "프리미엄", "쥬얼리"],
        [["특징", "트윈목걸이 (핑크)"]],
    ),
    jewelry(
        "kr-jewelry-14k-gold-ribbon-pearl-earrings-hlge251p-kitty",
        "산리오 헬로키티주얼리 14K골드 리본진주 귀걸이 HLGE251-P",
        "프리미엄 14K 골드 리본진주 귀걸이 · 현대Hmall·신세계몰",
        "2250637636", "HLGE251-P", "귀걸이", "14K 골드", "키티251귀걸이",
        "2026-12-31 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 리본진주 귀걸이 HLGE251-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "귀걸이", "14K골드", "리본", "진주", "프리미엄", "쥬얼리"],
        [["특징", "14K 골드 리본진주 귀걸이"]],
    ),
    jewelry(
        "kr-jewelry-14k-gold-pearl-earrings-hlge253p-kitty",
        "산리오 헬로키티주얼리 14K골드 진주 귀걸이 HLGE253-P",
        "프리미엄 14K 골드 진주 귀걸이 · 현대Hmall·신세계몰",
        "2250637583", "HLGE253-P", "귀걸이", "14K 골드", "키티253귀걸이",
        "2026-12-31 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 진주 귀걸이 HLGE253-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "귀걸이", "14K골드", "진주", "프리미엄", "쥬얼리"],
        [["특징", "14K 골드 진주 귀걸이"]],
    ),
    jewelry(
        "kr-jewelry-14k-gold-heart-kitty-earrings-hlge265p-kitty",
        "산리오 헬로키티주얼리 14K골드 하트키티 귀걸이 HLGE265-P",
        "프리미엄 14K 골드 하트키티 귀걸이 · 현대Hmall·신세계몰",
        "2250637548", "HLGE265-P", "귀걸이", "14K 골드", "키티265귀걸이",
        "2026-12-31 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 하트키티 귀걸이 HLGE265-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "귀걸이", "14K골드", "하트", "키티", "프리미엄", "쥬얼리"],
        [["특징", "14K 골드 하트키티 귀걸이"]],
    ),
    jewelry(
        "kr-jewelry-14k-gold-petite-ring-earrings-hlge301-kitty",
        "산리오 헬로키티주얼리 14K골드 쁘띠 원터치 귀걸이 HLGE301",
        "프리미엄 14K 골드 쁘띠 원터치 귀걸이 · 현대Hmall·신세계몰",
        "2250637647", "HLGE301", "귀걸이 (원터치)", "14K 골드", "키티301귀걸이",
        "2026-12-31 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 쁘띠 원터치 귀걸이 HLGE301입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "귀걸이", "원터치귀걸이", "14K골드", "쁘띠", "프리미엄", "쥬얼리"],
        [["특징", "14K 골드 쁘띠 원터치 귀걸이"]],
    ),
    jewelry(
        "kr-jewelry-14k-gold-petite-ribbon-ring-earrings-hlge302-kitty",
        "산리오 헬로키티주얼리 14K골드 쁘띠 리본 원터치 귀걸이 HLGE302",
        "프리미엄 14K 골드 쁘띠 리본 원터치 귀걸이 · 현대Hmall·신세계몰",
        "2250637857", "HLGE302", "귀걸이 (원터치)", "14K 골드", "키티302귀걸이",
        "2026-12-31 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 쁘띠 리본 원터치 귀걸이 HLGE302입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "귀걸이", "원터치귀걸이", "14K골드", "리본", "쁘띠", "프리미엄", "쥬얼리"],
        [["특징", "14K 골드 쁘띠 리본 원터치 귀걸이"]],
    ),
    jewelry(
        "kr-jewelry-14k-gold-petite-ring-earrings-hlge402-kitty",
        "산리오 헬로키티주얼리 14K골드 쁘띠 원터치 귀걸이 HLGE402",
        "프리미엄 14K 골드 쁘띠 원터치 귀걸이 · 현대Hmall·신세계몰",
        "2250637674", "HLGE402", "귀걸이 (원터치)", "14K 골드", "키티402귀걸이",
        "2026-12-31 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 쁘띠 원터치 귀걸이 HLGE402입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "귀걸이", "원터치귀걸이", "14K골드", "쁘띠", "프리미엄", "쥬얼리"],
        [["특징", "14K 골드 쁘띠 원터치 귀걸이"]],
    ),
    jewelry(
        "kr-jewelry-14k-gold-petite-ring-earrings-hlge403-kitty",
        "산리오 헬로키티주얼리 14K골드 쁘띠 원터치 귀걸이 HLGE403",
        "프리미엄 14K 골드 쁘띠 원터치 귀걸이 · 현대Hmall·신세계몰",
        "2250637653", "HLGE403", "귀걸이 (원터치)", "14K 골드", "키티403귀걸이",
        "2026-12-31 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 쁘띠 원터치 귀걸이 HLGE403입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "귀걸이", "원터치귀걸이", "14K골드", "쁘띠", "프리미엄", "쥬얼리"],
        [["특징", "14K 골드 쁘띠 원터치 귀걸이"]],
    ),
    jewelry(
        "kr-jewelry-14k-gold-heart-kitty-necklace-hlgn297p-kitty",
        "산리오 헬로키티주얼리 14K골드 하트키티 목걸이 HLGN297-P",
        "프리미엄 14K 골드 하트키티 목걸이 · 현대Hmall·신세계몰",
        "2250637680", "HLGN297-P", "목걸이", "14K 골드", "키티297목걸이",
        "2026-12-31 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 하트키티 목걸이 HLGN297-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "14K골드", "하트", "키티", "프리미엄", "쥬얼리"],
        [["특징", "14K 골드 하트키티 목걸이"]],
    ),
    jewelry(
        "kr-jewelry-14k-gold-heart-necklace-hlgn299p-kitty",
        "산리오 헬로키티주얼리 14K골드 하트 목걸이 HLGN299-P",
        "프리미엄 14K 골드 하트 목걸이 · 현대Hmall·신세계몰",
        "2250637639", "HLGN299-P", "목걸이", "14K 골드", "키티299목걸이",
        "2026-12-31 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 하트 목걸이 HLGN299-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "14K골드", "하트", "프리미엄", "쥬얼리"],
        [["특징", "14K 골드 하트 목걸이"]],
    ),
    jewelry(
        "kr-jewelry-14k-gold-moving-kitty-necklace-hlgn383-kitty",
        "산리오 헬로키티주얼리 무빙컬렉션 14K골드 움직이는 헬로키티 목걸이 HLGN383",
        "프리미엄 무빙컬렉션 14K 골드 움직이는 헬로키티 목걸이 · 현대Hmall·신세계몰",
        "2250637591", "HLGN383", "목걸이", "14K 골드", "키티383목걸이",
        "2026-12-31 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 무빙컬렉션 14K 골드 움직이는 헬로키티 목걸이 HLGN383입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "14K골드", "무빙", "움직이는", "프리미엄", "쥬얼리"],
        [["특징", "무빙컬렉션 14K 골드 움직이는 헬로키티 목걸이"]],
    ),
    jewelry(
        "kr-jewelry-14k-gold-lab-diamond-ribbon-necklace-hlgn36901lab-kitty",
        "산리오 헬로키티주얼리 14K골드 1부 랩그로운 다이아몬드 리본 목걸이 HLGN36901LAB",
        "프리미엄 14K 골드 1부 랩그로운 다이아몬드 리본 목걸이 · 현대Hmall·신세계몰",
        "2250637679", "HLGN36901LAB", "목걸이", "14K 골드 · 랩그로운 다이아몬드", "키티369목걸이",
        "2026-12-31 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 1부 랩그로운 다이아몬드 리본 목걸이 HLGN36901LAB입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "14K골드", "랩그로운다이아몬드", "다이아몬드", "리본", "프리미엄", "쥬얼리"],
        [["특징", "14K 골드 1부 랩그로운 다이아몬드 리본 목걸이"]],
    ),
    jewelry(
        "kr-jewelry-14k-gold-pearl-pin-earrings-hlge318p-kitty",
        "산리오 헬로키티주얼리 14K골드 시그니쳐 테두리 진주 침 귀걸이 HLGE318-P",
        "프리미엄 14K 골드 시그니쳐 테두리 진주 침 귀걸이 · 현대Hmall·신세계몰",
        "2250637651", "HLGE318-P", "귀걸이 (침)", "14K 골드", "키티318귀걸이",
        "2026-12-31 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 시그니쳐 테두리 진주 침 귀걸이 HLGE318-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "귀걸이", "14K골드", "진주", "시그니쳐", "프리미엄", "쥬얼리"],
        [["특징", "14K 골드 시그니쳐 테두리 진주 침 귀걸이"]],
    ),
    jewelry(
        "kr-jewelry-14k-gold-double-pearl-pin-earrings-hlge319p-kitty",
        "산리오 헬로키티주얼리 14K골드 시그니쳐 쌍 진주 침 귀걸이 HLGE319-P",
        "프리미엄 14K 골드 시그니쳐 쌍 진주 침 귀걸이 · 현대Hmall·신세계몰",
        "2250637688", "HLGE319-P", "귀걸이 (침)", "14K 골드", "키티319귀걸이",
        "2026-12-31 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 시그니쳐 쌍 진주 침 귀걸이 HLGE319-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "귀걸이", "14K골드", "진주", "시그니쳐", "프리미엄", "쥬얼리"],
        [["특징", "14K 골드 시그니쳐 쌍 진주 침 귀걸이"]],
    ),
    jewelry(
        "kr-jewelry-signature-silver-ball-chain-necklace-hlsn340w-kitty",
        "산리오 헬로키티주얼리 시그니처 실버 볼체인 목걸이 HLSN340W",
        "프리미엄 시그니처 실버 볼체인 목걸이 · 현대Hmall·신세계몰",
        "2249965574", "HLSN340W", "목걸이", "실버", "키티340목걸이",
        "2026-12-31 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 시그니처 실버 볼체인 목걸이 HLSN340W입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "실버", "볼체인", "시그니처", "프리미엄", "쥬얼리"],
        [["특징", "시그니처 실버 볼체인 목걸이"]],
    ),
    jewelry(
        "kr-jewelry-signature-silver-long-necklace-hlsn430w-kitty",
        "산리오 헬로키티주얼리 시그니처 실버 롱 목걸이 (L사이즈) HLSN430W",
        "프리미엄 시그니처 실버 롱 목걸이 (L사이즈) · 현대Hmall·신세계몰",
        "2249965185", "HLSN430W", "목걸이 (롱)", "실버", "키티430목걸이",
        "2026-12-31 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 시그니처 실버 롱 목걸이(L사이즈) HLSN430W입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "롱목걸이", "실버", "시그니처", "프리미엄", "쥬얼리"],
        [["특징", "시그니처 실버 롱 목걸이 (L사이즈)"]],
    ),
    jewelry(
        "kr-jewelry-silver-italy-stone-chain-necklace-hlsn411pw-kitty",
        "산리오 헬로키티주얼리 실버 이태리 스톤 체인 목걸이 HLSN411PW",
        "프리미엄 실버 이태리 스톤 체인 목걸이 · 현대Hmall·신세계몰",
        "2249965925", "HLSN411PW", "목걸이", "실버", "키티411목걸이",
        "2026-12-31 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 실버 이태리 스톤 체인 목걸이 HLSN411PW입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        ["산리오", "헬로키티주얼리", "목걸이", "실버", "스톤", "체인", "프리미엄", "쥬얼리"],
        [["특징", "실버 이태리 스톤 체인 목걸이"]],
    ),
]

NEW_ITEMS = [SEVEN, UNIQLO, SOMBRILLA, HIROSHIMA] + JEWELRY


def main() -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    items = data["items"]
    ids = {it["id"] for it in items}
    kws = {it.get("dm_keyword") for it in items if it.get("dm_keyword")}
    seen_kw = set()

    for new in NEW_ITEMS:
        if new["id"] in ids:
            raise SystemExit("[x] 이미 있는 id: %s" % new["id"])
        kw = new.get("dm_keyword")
        if kw in kws or kw in seen_kw:
            raise SystemExit("[x] 이미 있는 dm_keyword: %s" % kw)
        img = ROOT / new["image"].split("?")[0].lstrip("./")
        if not img.exists():
            raise SystemExit("[x] 이미지 없음: %s" % img)
        ids.add(new["id"])
        seen_kw.add(kw)
        kws.add(kw)

    for new in reversed(NEW_ITEMS):
        items.insert(0, new)

    data["updated"] = DATE
    data["notice"] = "가격·재고·행사 기간은 2026-12-31 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("items", len(items))
    for it in NEW_ITEMS:
        print("  +", it["id"], "|", it["title"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
