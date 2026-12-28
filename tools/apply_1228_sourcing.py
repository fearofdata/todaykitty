#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-28 10:05 '타 채널 일일 소싱' — 신규 17건 등록.

원칙: **실시간 가격 확인·가격 기입 없이 검증된 상품 링크만 반영**.
- 국내(무신사·29CM·10x10·현대Hmall 쥬얼리)는 가격을 '판매처 확인'으로 둔다.
- 일본 공식 발표·보도 8건은 공식 표시가(세금 포함 엔화)만 옮긴다.

일본·해외 신상/콜라보 (8)
1) jp-zebra-clickart-sanrio-2026 — 제브라 클리카트 산리오 캐릭터즈 한정 디자인 4색 (12.28)
2) jp-perihapi-kitty-friends-part2-2026 — 타카라토미아츠 PERIHAPI! 어깨기댐 Hug. Hello Kitty and Friends PART.2 (12월 하순)
3) jp-avail-sanrio-strawberry-2027 — 아베일 × 산리오 캐릭터즈 2027 신년 신작 (2027.1.1)
4) jp-ayanokoji-kitty-70s-2027 — AYANOKOJI × 헬로키티 70's (가마구치 파우치 7종·사과 가방·가죽 지갑, 2027.1.7~8)
5) jp-puroland-acrylic-charm-2027 — 산리오 퓨로랜드 아크릴 참 전 35종 (2027.1.15)
6) jp-ecome-kids-cap-leopard-2027 — 이컴 레오파드 키즈 캡 3종 (2027.2 상순)
7) jp-american-holic-mymelody-birthday-2026 — AMERICAN HOLIC × 산리오 캐릭터즈 7종 (12.30)
8) jp-bandai-mochimaro-choco-charm-2026 — 반다이 캔디 모치마로 초코 참 (12.28)

국내 (3)
9) kr-weenybeeny-kitty-heart-teen-case-2026 — 위니비니 × 산리오 헬로키티 하트틴 케이스 (10x10)
10) musinsa-kinki-robot-winterdreams-figure — 킨키로봇 토키도키×헬로키티와 친구들 윈터드림즈 랜덤피규어 (무신사)
11) cm29-starbucks-greenribbon-kitty-plush — 스타벅스 스위트 그린리본 헬로키티 인형 (29CM)

프리미엄 쥬얼리 (6) — 현대Hmall 산리오 헬로키티주얼리
12) kr-jewelry-14k-gold-necklace-hlgn300-kitty — 14K골드 목걸이 HLGN300
13) kr-jewelry-14k-gold-petite-earrings-hlge300-kitty — 14K골드 쁘띠 원터치 귀걸이 HLGE300
14) kr-jewelry-14k-gold-kids-coin-pendant-hlgm260-kitty — 14K골드 키즈 코인 펜던트 3종 택1 HLGM260
15) kr-jewelry-heart-silver-ring-earrings-hlse296p-kitty — 하트컬렉션 실버 원터치 링귀걸이 HLSE296-P
16) kr-jewelry-luckyclover-malachite-ring-set-hls353-kitty — 럭키클로버컬렉션 실버 말라카이트 원석 반지 2종세트 HLS353
17) kr-jewelry-summermarine-silver-piercing-hlse345-kitty — 썸머마린컬렉션 실버 피어싱(외짝) 4종 패키지 HLSE345

    python3 tools/apply_1228_sourcing.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
DATE = "2026-12-28"
IMG_VER = "2026122801"

SSG_BRAND_URL = "https://shinsegaemall.ssg.com/disp/brandShop.ssg?brandId=2000003047"


def jp_item(**kw):
    base = {
        "date": DATE,
        "badge": "일본 현지",
        "category": "글로벌",
        "affiliate_links": {},
        "content_type": "global",
        "role": "bait",
        "season_themes": ["연말 선물"],
        "curation_themes": ["패션·소품"],
    }
    base.update(kw)
    base["image"] = f"./assets/items/{base['id']}.jpg?v={IMG_VER}"
    base["direct_url"] = f"https://todaykitty.kr/#{base['id']}"
    return base


# ---------------------------------------------------------------- 1. ZEBRA CLICKART
ZEBRA = jp_item(
    id="jp-zebra-clickart-sanrio-2026",
    date_label="12.28 발매 · 문구",
    title="제브라 클리카트(CLICKART) × 산리오 캐릭터즈 한정 디자인 4색 (헬로키티·마이멜로디 레드)",
    subtitle="12.28 발매 · 노크식 수성 컬러펜 · 헬로키티·마이멜로디는 레드 한정 디자인 · 전 4색 각 242엔·4색 세트 968엔",
    imageCredit="© 2026 SANRIO CO., LTD. APPROVAL NO. L672885 / ZEBRA",
    store="전국 문구 취급점 · Amazon 등 (일본)",
    price="각 242엔 · 4색 세트 968엔",
    icon="🖊️",
    link="https://www.sanrio.co.jp/news/goods/mx-zebra-clickart-20261225/",
    link_label="산리오 공식 뉴스 (12.25)",
    tags=["일본", "산리오", "헬로키티", "제브라", "ZEBRA", "CLICKART", "클리카트", "컬러펜", "문구", "콜라보"],
    sale_method="온·오프라인",
    sale_note="2026-12-28(월) 발매 · 전국 문구 취급점·Amazon 등 · 수량 한정 · Amazon은 4색 세트만 취급",
    channel_type="both",
    dday={"type": "upcoming", "from": "2026-12-28", "label": "발매"},
    price_table=[
        {"name": "클리카트 4색 단품 — 검정(크로미·배드바츠마루) / 파랑(시나모롤·리틀트윈스타즈) / 빨강(헬로키티·마이멜로디) / 주황(폼폼푸린·포차코)", "released": "12.28", "price": "각 242엔", "channel": "전국 문구점·Amazon"},
        {"name": "클리카트 4색 세트 (검정·파랑·빨강·주황)", "released": "12.28", "price": "968엔", "channel": "전국 문구점·Amazon"},
    ],
    channels=[
        {"label": "산리오 공식 뉴스 (2026.12.25)", "url": "https://www.sanrio.co.jp/news/goods/mx-zebra-clickart-20261225/"},
    ],
    stock_guide={
        "app": "전국 문구 취급점 · Amazon (일본)",
        "steps": [
            "2026-12-28(월)부터 전국 문구 취급점과 Amazon 등에서 판매 (수량 한정)",
            "헬로키티·마이멜로디 디자인은 레드(빨강) 한 색에 함께 들어감",
            "Amazon에서는 4색 세트만 취급",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 수량 한정이라 소진 시 종료될 수 있습니다.",
    },
    specs=[
        ["발매", "2026-12-28(월)"],
        ["브랜드", "제브라 (ZEBRA) × 산리오 캐릭터즈"],
        ["라인업", "전 4색 — 검정·파랑·빨강·주황"],
        ["가격", "단품 각 242엔 · 4색 세트 968엔 (세금 포함)"],
        ["특징", "노크식 수성 컬러펜 · 캐릭터와 공부 모티프 디자인 · 수량 한정"],
    ],
    note="2026-12-28 산리오 공식 뉴스(12.25)에서 확인했습니다. 제브라의 노크식 수성 컬러펜 'CLICKART(클리카트)'에 산리오 캐릭터즈 한정 디자인이 나왔고, 헬로키티는 마이멜로디와 함께 빨강 한정 디자인에 들어갑니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    curation_themes=["문구·다이어리"],
    dm_keyword="키티클리카트",
)

# ---------------------------------------------------------------- 2. PERIHAPI PART.2
PERIHAPI = jp_item(
    id="jp-perihapi-kitty-friends-part2-2026",
    date_label="12월 하순 발매 · 일본",
    title="타카라토미아츠 PERIHAPI! 어깨기댐 Hug. Hello Kitty and Friends PART.2 (전 8종)",
    subtitle="12월 하순 발매 · 캐릭터 아이템을 껴안고 옆에 기대는 블라인드 피규어 전 8종(시크릿 2종) · 각 1,870엔",
    imageCredit="© 2026 SANRIO CO., LTD. / タカラトミーアーツ",
    store="전국 잡화 전문점 · 버라이어티숍 · 일부 산리오 숍·온라인 (일본)",
    price="각 1,870엔",
    icon="🐱",
    link="https://www.sanrio.co.jp/news/goods/mx-takaratomy-arts-perihapi-20261224/",
    link_label="산리오 공식 뉴스 (12.24)",
    tags=["일본", "산리오", "헬로키티", "타카라토미아츠", "PERIHAPI", "페리하피", "피규어", "블라인드", "굿즈"],
    sale_method="온·오프라인",
    sale_note="2026년 12월 하순부터 발매 · 전국 잡화 전문점·버라이어티숍·일부 산리오 숍·백화점 산리오 코너·산리오 온라인 숍 · 블라인드 패키지",
    channel_type="both",
    dday={"type": "ongoing", "from": "2026-12-25"},
    price_table=[
        {"name": "어깨기댐 Hug. Hello Kitty and Friends PART.2 (전 8종·시크릿 2종 포함, 블라인드)", "released": "12월 하순", "price": "각 1,870엔", "channel": "전국 잡화점·산리오 숍 등"},
    ],
    channels=[
        {"label": "산리오 공식 뉴스 (2026.12.24)", "url": "https://www.sanrio.co.jp/news/goods/mx-takaratomy-arts-perihapi-20261224/"},
    ],
    stock_guide={
        "app": "전국 잡화 전문점 · 버라이어티숍 · 산리오 숍 (일본)",
        "steps": [
            "2026년 12월 하순부터 전국 잡화 전문점·버라이어티숍에서 발매",
            "일부 산리오 숍·백화점 산리오 코너·산리오 온라인 숍에서는 순차 발매",
            "블라인드 패키지라 디자인은 고를 수 없음",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 점포에 따라 취급하지 않거나 품절될 수 있습니다.",
    },
    specs=[
        ["발매", "2026년 12월 하순"],
        ["브랜드", "타카라토미아츠 (タカラトミーアーツ) × Hello Kitty and Friends"],
        ["라인업", "전 8종 — 쵸코캣·포차코·헬로키티·폼폼푸린·시나모롤·한교동·폼폼푸린(시크릿)·시나모롤(시크릿)"],
        ["가격", "각 1,870엔 (세금 포함)"],
        ["크기", "전고 최대 약 80mm"],
        ["특징", "캐릭터에 얽힌 아이템을 안고 옆에 기대는 '어깨ズンHug.' 시리즈 PART.2 · 블라인드"],
    ],
    note="2026-12-28 산리오 공식 뉴스(12.24)에서 확인했습니다. 타카라토미아츠 'PERIHAPI!(페리하피!)' 어깨기댐 Hug. 시리즈에 Hello Kitty and Friends PART.2가 나옵니다. 헬로키티가 라인업에 포함되며 가격은 공식 표시가(세금 포함 엔화)입니다.",
    curation_themes=["선물·파티"],
    dm_keyword="키티페리하피",
)

# ---------------------------------------------------------------- 3. AVAIL 2027
AVAIL = jp_item(
    id="jp-avail-sanrio-strawberry-2027",
    date_label="2027.1.1 발매 · D-4",
    title="아베일 × 산리오 캐릭터즈 2027 신작 (이치고맨 헬로키티 가마구치 지갑·이치고 아트·자수 풀오버)",
    subtitle="2027.1.1 매장 발매 · 온라인 1.4 12:00 · 딸기 아트·이치고맨 헬로키티 가마구치 지갑·헬로키티 자수 풀오버·가방·쿠션 등",
    imageCredit="© 2026 SANRIO CO., LTD. / アベイル",
    store="전국 아베일 매장 · 시마무라파크 온라인 (일본)",
    price="판매처 확인",
    icon="🍓",
    link="https://www.sanrio.co.jp/news/goods/mx-avail-20261225/",
    link_label="산리오 공식 뉴스 (12.25)",
    tags=["일본", "산리오", "헬로키티", "아베일", "이치고맨", "딸기", "가마구치", "가방", "콜라보"],
    sale_method="온·오프라인",
    sale_note="2027-01-01(금·공휴일) 아베일 매장 발매 · 온라인 '시마무라파크' 2027-01-04(월) 12:00부터 · 일부 상품 온라인 전용",
    channel_type="both",
    dday={"type": "upcoming", "from": "2027-01-01", "label": "발매"},
    price_table=[],
    channels=[
        {"label": "산리오 공식 뉴스 (2026.12.25)", "url": "https://www.sanrio.co.jp/news/goods/mx-avail-20261225/"},
        {"label": "인사이드 보도 (12.28)", "url": "https://www.inside-games.jp/article/2026/12/28/193432.html"},
    ],
    stock_guide={
        "app": "아베일 매장 · 시마무라파크 온라인 (일본)",
        "steps": [
            "2027-01-01(금·공휴일)부터 전국 아베일 매장에서 판매",
            "온라인 스토어 '시마무라파크'는 2027-01-04(월) 12:00부터",
            "대부분 상품은 1인 1개 한정 · 일부 상품(★ 표시)은 온라인 전용",
        ],
        "tip": "가격은 공식 뉴스 본문에 글로 적혀 있지 않아 적지 않았습니다. 매장 라인업 이미지와 시마무라파크에서 확인하세요.",
    },
    specs=[
        ["발매", "2027-01-01(금·공휴일) 매장 · 2027-01-04(월) 12:00 온라인"],
        ["브랜드", "아베일 (アベイル · 시마무라 그룹) × 산리오 캐릭터즈"],
        ["라인업", "헬로키티 자수 풀오버·T셔츠, 이치고맨 헬로키티 가마구치 지갑, 딸기 아트 가방·가마구치 지갑·수납박스·쿠션 등"],
        ["판매처", "전국 아베일 매장 · 시마무라파크"],
        ["가격", "판매처 확인"],
        ["특징", "마이멜로디 생일(1.18) 기념 아이템과 함께 '이치고 아트'·'이치고맨' 헬로키티 라인업"],
    ],
    note="2026-12-28 산리오 공식 뉴스(12.25)와 인사이드 보도(12.28)에서 확인했습니다. 아베일이 2027년 1월 1일 내는 산리오 캐릭터즈 신작으로, 헬로키티 자수 풀오버·T셔츠와 '이치고맨' 헬로키티 가마구치 지갑, 딸기 모티프 '이치고 아트' 잡화가 들어갑니다. 가격은 실시간 확인 원칙에 따라 적지 않았습니다.",
    dm_keyword="키티이치고",
)

# ---------------------------------------------------------------- 4. AYANOKOJI
AYANOKOJI = jp_item(
    id="jp-ayanokoji-kitty-70s-2027",
    date_label="2027.1.7 온라인 19:00 · 1.8 매장 · D-10",
    title="AYANOKOJI(아야노코지) × 헬로키티 70's 컬렉션 (가마구치 파우치 7종·사과 가방·가죽 지갑)",
    subtitle="2027.1.7 온라인 19:00 · 1.8 전 매장 · 헬로키티 70's 복각 7종 + 사과 가방 9,955엔 + 가죽 지갑 22,000엔 (전 9종)",
    imageCredit="© 2027 SANRIO CO., LTD. APPROVAL NO. L680059 / AYANOKOJI",
    store="AYANOKOJI 온라인숍 본점 · 전국 실점 (일본)",
    price="3,465~22,000엔",
    icon="👛",
    link="https://ayanokoji.jp/item/collaboration-item/7210/",
    link_label="AYANOKOJI 공식 뉴스 (12.12)",
    tags=["일본", "산리오", "헬로키티", "AYANOKOJI", "아야노코지", "가마구치", "사과가방", "가죽지갑", "프리미엄", "콜라보"],
    sale_method="온·오프라인",
    sale_note="온라인숍 본점 2027-01-07(목) 19:00 · 전 실점 2027-01-08(금) · 1인 수량 제한 있음 · 회원 한정 선행예약은 2026-12-21~23 종료",
    channel_type="both",
    dday={"type": "upcoming", "from": "2027-01-07", "label": "온라인 판매"},
    price_table=[
        {"name": "4寸 가마구치 평 파우치 (マチ有)", "released": "1.7", "price": "3,465엔", "channel": "AYANOKOJI 온라인·매장"},
        {"name": "가마구치 스탠드 파우치", "released": "1.7", "price": "4,455엔", "channel": "AYANOKOJI 온라인·매장"},
        {"name": "포켓 달린 가마구치 립 케이스", "released": "1.7", "price": "3,960엔", "channel": "AYANOKOJI 온라인·매장"},
        {"name": "산형 가마구치 안경 케이스", "released": "1.7", "price": "4,290엔", "channel": "AYANOKOJI 온라인·매장"},
        {"name": "텐가마구치 패스포트 케이스", "released": "1.7", "price": "5,445엔", "channel": "AYANOKOJI 온라인·매장"},
        {"name": "스트랩 달린 가로형 가마구치 패스 케이스", "released": "1.7", "price": "5,940엔", "channel": "AYANOKOJI 온라인·매장"},
        {"name": "가마구치 산책 포셰트", "released": "1.7", "price": "7,975엔", "channel": "AYANOKOJI 온라인·매장"},
        {"name": "가마구치 사과 가방 (がま口りんごバッグ)", "released": "1.7", "price": "9,955엔", "channel": "AYANOKOJI 온라인·매장"},
        {"name": "두 접 가마구치 컴팩트 가죽 지갑 (블랙·보르도 2색)", "released": "1.7", "price": "22,000엔", "channel": "AYANOKOJI 온라인·매장"},
    ],
    channels=[
        {"label": "AYANOKOJI 공식 뉴스 (2026.12.12)", "url": "https://ayanokoji.jp/item/collaboration-item/7210/"},
        {"label": "AYANOKOJI HELLO KITTY 상품 목록", "url": "https://ayanokoji.jp/c/item/character/c-2159"},
        {"label": "JOINUS 요코하마 숍 뉴스 (12.25)", "url": "https://www.sotetsu-joinus.com/shopnews/11746"},
    ],
    stock_guide={
        "app": "AYANOKOJI 온라인숍 본점 · 전국 실점 (일본)",
        "steps": [
            "2027-01-07(목) 19:00부터 AYANOKOJI 온라인숍 본점에서 판매",
            "2027-01-08(금)부터 전 실점에서 판매 (점포·상품별 구매 수량 제한)",
            "회원 한정 선행예약은 2026-12-21~23에 진행돼 이미 종료",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 사과 가방은 1인 2점, 파우치는 1인 5점 등 수량 제한이 있습니다.",
    },
    specs=[
        ["발매", "2027-01-07(목) 19:00 온라인 · 2027-01-08(금) 실점"],
        ["브랜드", "AYANOKOJI (あやの小路 · 교토 가마구치) × 헬로키티"],
        ["라인업", "헬로키티 70's 복각 7종 · 가마구치 사과 가방 · 가마구치 컴팩트 가죽 지갑 (전 9종)"],
        ["가격", "3,465~22,000엔 (세금 포함)"],
        ["특징", "1970년대 헬로키티·미미와 함께한 레트로 디자인 · 사과 가방은 재생 원단 사용 · 가죽 지갑은 헬로키티 페이스 압형"],
        ["동시 발매", "시나모롤 25주년 컬렉션 4종과 동시 발매"],
    ],
    note="2026-12-28 AYANOKOJI 공식 뉴스(12.12)와 JOINUS 숍 뉴스(12.25)에서 확인했습니다. 교토 가마구치 브랜드 아야노코지가 헬로키티 70's 복각 7종과 사과 가방, 22,000엔 가죽 지갑을 냅니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    curation_themes=["패션·소품"],
    role="revenue",
    dm_keyword="키티가마구치",
)

# ---------------------------------------------------------------- 5. PUROLAND ACRYLIC CHARM
PURO = jp_item(
    id="jp-puroland-acrylic-charm-2027",
    date_label="2027.1.15 발매 · D-18",
    title="산리오 퓨로랜드 아크릴 참 전 35종 (헬로키티·마이멜로디·시나모롤 등)",
    subtitle="2027.1.15 발매 · 캐릭터별 아크릴 참 전 35종 · 각 935엔 · 퓨로랜드 엔트런스 숍",
    imageCredit="© 2026 SANRIO CO., LTD. / サンリオピューロランド",
    store="산리오 퓨로랜드 엔트런스 숍 (일본)",
    price="각 935엔",
    icon="🎠",
    link="https://www.puroland.jp/news/acrylic_charm/",
    link_label="산리오 퓨로랜드 공식 (굿즈 특집)",
    tags=["일본", "산리오", "헬로키티", "퓨로랜드", "아크릴참", "키홀더", "굿즈", "테마파크"],
    sale_method="현장 판매",
    sale_note="2027-01-15(금) 발매 · 산리오 퓨로랜드 엔트런스 숍 · 입장권 별도 · 조기 품절 가능",
    channel_type="offline",
    dday={"type": "upcoming", "from": "2027-01-15", "label": "발매"},
    price_table=[
        {"name": "아크릴 참 (헬로키티·마이멜로디·크로미·시나모롤·폼폼푸린 등 전 35종)", "released": "1.15", "price": "각 935엔", "channel": "퓨로랜드 엔트런스 숍"},
    ],
    channels=[
        {"label": "산리오 퓨로랜드 공식 (굿즈 특집)", "url": "https://www.puroland.jp/news/acrylic_charm/"},
        {"label": "kawaii 나비 정리 (12.25)", "url": "https://kawaii.navilly.com/info/puroland-acrylic-charm-35types-20270115/"},
    ],
    stock_guide={
        "app": "산리오 퓨로랜드 엔트런스 숍 (일본)",
        "steps": [
            "2027-01-15(금)부터 퓨로랜드 엔트런스 숍에서 판매",
            "공식 페이지에 실린 캐릭터별 아크릴 참 전 35종 (헬로키티 포함)",
            "예고 없이 품절·완매될 수 있음 · 통신 판매 안내 없음",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 퓨로랜드 입장권이 별도로 필요합니다.",
    },
    specs=[
        ["발매", "2027-01-15(금)"],
        ["브랜드", "산리오 퓨로랜드 (サンリオピューロランド)"],
        ["라인업", "아크릴 참 전 35종 (헬로키티·마이멜로디·크로미·시나모롤·폼폼푸린·포차코 등)"],
        ["가격", "각 935엔 (세금 포함)"],
        ["판매처", "엔트런스 숍 (퓨로랜드 내 최대 숍)"],
    ],
    note="2026-12-28 산리오 퓨로랜드 공식 굿즈 페이지에서 확인했습니다. 2027년 1월 15일부터 엔트런스 숍에서 캐릭터별 아크릴 참 35종을 각 935엔에 팝니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    dm_keyword="키티퓨로참",
)

# ---------------------------------------------------------------- 6. ECOME KIDS CAP
ECOME = jp_item(
    id="jp-ecome-kids-cap-leopard-2027",
    date_label="2027.2 상순 발매 예정",
    title="이컴(イーカム) 산리오 캐릭터즈 레오파드 키즈 캡 3종 (헬로키티·크로미)",
    subtitle="2027.2 상순 발매 · 블랙 크라운×레오파드 챙·천보턴 · 헬로키티(레드리본·태닝 하이비스커스)·크로미 3종 · 각 1,650엔",
    imageCredit="© 2026 SANRIO CO., LTD. APPROVAL NO. L674491 / イーカムグループ",
    store="전국 취급점 (일본)",
    price="각 1,650엔",
    icon="🧢",
    link="https://prtimes.jp/main/html/rd/p/000000439.000085881.html",
    link_label="이컴그룹 공식 발표 (PR TIMES 12.25)",
    tags=["일본", "산리오", "헬로키티", "크로미", "이컴", "키즈", "캡", "모자", "레오파드"],
    sale_method="현장 판매",
    sale_note="2027년 2월 상순 발매 예정 (정확한 날짜 미정) · 전국 취급점 · 정가 1,650엔",
    channel_type="offline",
    dday={"type": "upcoming", "from": "2027-02-01", "label": "발매"},
    price_table=[
        {"name": "키즈 캡 헬로키티 (레드리본)", "released": "2월 상순", "price": "1,650엔", "channel": "전국 취급점"},
        {"name": "키즈 캡 헬로키티 (태닝·핑크 하이비스커스)", "released": "2월 상순", "price": "1,650엔", "channel": "전국 취급점"},
        {"name": "키즈 캡 크로미 (퍼플 로고)", "released": "2월 상순", "price": "1,650엔", "channel": "전국 취급점"},
    ],
    channels=[
        {"label": "이컴그룹 공식 발표 (PR TIMES 2026.12.25)", "url": "https://prtimes.jp/main/html/rd/p/000000439.000085881.html"},
        {"label": "kawaii 나비 정리 (12.25)", "url": "https://kawaii.navilly.com/info/ecome-sanrio-kids-cap-leopard-202702/"},
    ],
    stock_guide={
        "app": "전국 취급점 (일본)",
        "steps": [
            "2027년 2월 상순부터 전국 취급점에서 판매 예정 (정확한 날짜는 미정)",
            "헬로키티 2종(레드리본·태닝 하이비스커스)과 크로미 1종, 전 3종",
            "취급점 목록은 이컴그룹 공식 홈페이지·인스타그램에서 안내",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 발매일은 정해지는 대로 공식 안내를 확인하세요.",
    },
    specs=[
        ["발매", "2027년 2월 상순 예정 (정확한 날짜 미정)"],
        ["브랜드", "이컴그룹 (イーカムグループ) × 산리오 캐릭터즈"],
        ["라인업", "전 3종 — 헬로키티(레드리본)·헬로키티(태닝·하이비스커스)·크로미"],
        ["가격", "각 1,650엔 (세금 포함)"],
        ["특징", "블랙 크라운에 레오파드 챙·천보턴, 앞면에 캐릭터 얼굴과 필기체 로고 자수"],
    ],
    note="2026-12-28 이컴그룹 공식 발표(PR TIMES 12.25)에서 확인했습니다. 헬로키티 2종과 크로미 1종으로 나오는 키즈 캡으로, 2027년 2월 상순 발매 예정입니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    curation_themes=["패션·소품"],
    dm_keyword="키티레오캡",
)

# ---------------------------------------------------------------- 7. AMERICAN HOLIC
AHOLIC = jp_item(
    id="jp-american-holic-mymelody-birthday-2026",
    date_label="12.30 순차 발매 · D-2",
    title="AMERICAN HOLIC × 산리오 캐릭터즈 마이멜로디 생일 컬렉션 7종 (헬로키티 포함)",
    subtitle="12.30 순차 발매 · 마이멜로디 생일 기념 · 총무늬 스웨트·헬로키티 자수 보아 파우치·토트백·슈슈 참 등 7형 · 2,990~6,990엔",
    imageCredit="© 2026 SANRIO CO., LTD. APPROVAL NO. L674024 / AMERICAN HOLIC",
    store="AMERICAN HOLIC 매장 · STRIPE CLUB · ZOZOTOWN (일본)",
    price="2,990~6,990엔",
    icon="🎀",
    link="https://prtimes.jp/main/html/rd/p/000001406.000036659.html",
    link_label="스트라이프인터내셔널 공식 발표 (PR TIMES 12.25)",
    tags=["일본", "산리오", "헬로키티", "마이멜로디", "AMERICAN HOLIC", "아메리칸홀릭", "니트", "파우치", "토트백", "콜라보"],
    sale_method="온·오프라인",
    sale_note="2026-12-30(수)부터 순차 발매 · AMERICAN HOLIC 전 매장 · 공식 WEB 스토어 STRIPE CLUB(10:00~)·ZOZOTOWN 등 · 점포별 취급 차이",
    channel_type="both",
    dday={"type": "upcoming", "from": "2026-12-30", "label": "발매"},
    price_table=[
        {"name": "원포인트 섀기 니트 카디건 (아이보리·멜란지·핑크)", "released": "12.30", "price": "6,990엔", "channel": "AMERICAN HOLIC"},
        {"name": "헨리넥 프릴 니트 풀오버 (핑크·레드·보더)", "released": "12.30", "price": "5,990엔", "channel": "AMERICAN HOLIC"},
        {"name": "총무늬 백플리스 풀오버 (마이멜로디·헬로키티)", "released": "12.30", "price": "5,990엔", "channel": "AMERICAN HOLIC"},
        {"name": "자수 보아 파우치 (오프화이트=헬로키티 / 핑크=마이멜로디)", "released": "12.30", "price": "3,990엔", "channel": "AMERICAN HOLIC"},
        {"name": "파우치 달린 프릴 토트백 (블랙=헬로키티·포차코 / 블루 / 핑크)", "released": "12.30", "price": "3,990엔", "channel": "AMERICAN HOLIC"},
        {"name": "슈슈 참 (핑크=마이멜로디·헬로키티 등 4색)", "released": "12.30", "price": "2,990엔", "channel": "AMERICAN HOLIC"},
        {"name": "페이스 파우치 참 (레드=마이멜로디 등 4색)", "released": "12.30", "price": "3,990엔", "channel": "AMERICAN HOLIC"},
    ],
    channels=[
        {"label": "스트라이프인터내셔널 공식 발표 (PR TIMES 2026.12.25)", "url": "https://prtimes.jp/main/html/rd/p/000001406.000036659.html"},
        {"label": "특집 페이지 (STRIPE CLUB)", "url": "https://stcl.page.link/B1f9"},
        {"label": "kawaii 나비 정리 (12.25)", "url": "https://kawaii.navilly.com/info/american-holic-mymelody-birthday-collab-20261230/"},
    ],
    stock_guide={
        "app": "AMERICAN HOLIC 매장 · STRIPE CLUB · ZOZOTOWN (일본)",
        "steps": [
            "2026-12-30(수)부터 전국 AMERICAN HOLIC 매장과 공식 WEB 스토어 STRIPE CLUB에서 순차 판매",
            "STRIPE CLUB은 같은 날 10:00부터 · ZOZOTOWN에서도 판매",
            "헬로키티가 들어간 아이템은 총무늬 풀오버·헬로키티 자수 보아 파우치·블랙 프릴 토트백·핑크 슈슈 참",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 매장별로 취급하는 색·타입이 다를 수 있습니다.",
    },
    specs=[
        ["발매", "2026-12-30(수)부터 순차 · WEB 스토어 10:00~"],
        ["브랜드", "AMERICAN HOLIC (스트라이프인터내셔널) × 산리오 캐릭터즈"],
        ["라인업", "토퍼 3형 · 파우치 2형 · 토트백 · 슈슈 참 등 전 7형"],
        ["가격", "2,990~6,990엔 (세금 포함)"],
        ["특징", "마이멜로디 생일(1.18) 기념 컬렉션 · 헬로키티는 총무늬 스웨트·보아 파우치·토트백·슈슈 참에 등장"],
    ],
    note="2026-12-28 스트라이프인터내셔널 공식 발표(PR TIMES 12.25)에서 확인했습니다. 마이멜로디 생일을 기념한 산리오 캐릭터즈 콜라보 7형으로, 헬로키티는 총무늬 스웨트·보아 파우치·토트백·슈슈 참에 들어갑니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    curation_themes=["패션·소품"],
    dm_keyword="키티아메리칸홀릭",
)

# ---------------------------------------------------------------- 8. BANDAI MOCHIMARO
BANDAI = jp_item(
    id="jp-bandai-mochimaro-choco-charm-2026",
    date_label="12.28 발매 · 과자 코너",
    title="반다이 캔디 산리오 캐릭터즈 모치마로 초코 참 & 초코 마시멜로 (전 8종)",
    subtitle="12.28 발매 · 초코 마시멜로 모양 참 + 초코 마시멜로 18g · 헬로키티 포함 전 8종 · 각 396엔",
    imageCredit="© 2026 SANRIO CO., LTD. APPROVAL NO. L671530 / BANDAI",
    store="전국 양판점 과자 코너 등 (일본)",
    price="각 396엔",
    icon="🍫",
    link="https://www.bandai.co.jp/candy/products/2026/4570117928352000.html",
    link_label="반다이 캔디 공식 상품 페이지",
    tags=["일본", "산리오", "헬로키티", "반다이", "식완", "초코", "마시멜로", "참", "굿즈"],
    sale_method="현장 판매",
    sale_note="2026-12-28(월) 발매 · 전국 양판점 과자 코너 등 · 블라인드 · 점포별 취급 시점 차이",
    channel_type="offline",
    dday={"type": "upcoming", "from": "2026-12-28", "label": "발매"},
    price_table=[
        {"name": "모치마로 초코 참 & 초코 마시멜로 (전 8종 블라인드, 헬로키티 1번)", "released": "12.28", "price": "각 396엔", "channel": "전국 양판점 과자 코너"},
    ],
    channels=[
        {"label": "반다이 캔디 공식 상품 페이지", "url": "https://www.bandai.co.jp/candy/products/2026/4570117928352000.html"},
        {"label": "반다이 상품 정보 (JAN 4570117928352000)", "url": "https://www.bandai.co.jp/catalog/item.php?jan_cd=4570117928352000"},
    ],
    stock_guide={
        "app": "전국 양판점 과자 코너 (일본)",
        "steps": [
            "2026-12-28(월)부터 전국 양판점 과자 코너에서 판매",
            "볼체인 피규어 1개(전 8종 중 랜덤) + 초코 마시멜로 18g 세트",
            "점포에 따라 진열 시점이 다를 수 있음",
        ],
        "tip": "가격은 공식 표시가(세금 포함 엔화)입니다. 블라인드 상품이라 캐릭터를 고를 수 없습니다.",
    },
    specs=[
        ["발매", "2026-12-28(월)"],
        ["브랜드", "반다이 캔디 (バンダイ キャンディ) × 산리오 캐릭터즈"],
        ["라인업", "전 8종 — 헬로키티·시나모롤·마이멜로디·크로미·폼폼푸린·포차코·턱시도샘·한교동"],
        ["가격", "각 396엔 (세금 포함)"],
        ["구성", "볼체인 부착 피규어 1개 + 초코 마시멜로 18g"],
        ["대상 연령", "15세 이상"],
    ],
    note="2026-12-28 반다이 캔디 공식 상품 페이지에서 확인했습니다. 초코 마시멜로 같은 참 피규어와 초코 마시멜로가 함께 든 식완으로, 헬로키티가 라인업 1번입니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    curation_themes=["선물·파티"],
    dm_keyword="키티모찌마로",
)

# ---------------------------------------------------------------- 9. WEENYBEENY HEART TIN CASE
WEENY = {
    "id": "kr-weenybeeny-kitty-heart-teen-case-2026",
    "date": DATE,
    "date_label": "상시 판매 · 12.28 확인",
    "badge": "국내 신상",
    "category": "굿즈",
    "title": "위니비니 × 산리오 헬로키티 하트틴 케이스 (한정수량)",
    "subtitle": "텐바이텐 한정수량 · 헬로키티 하트 모양 틴 케이스 + 딸기 캔디 · 위니비니 콜라보",
    "image": f"./assets/items/kr-weenybeeny-kitty-heart-teen-case-2026.jpg?v={IMG_VER}",
    "imageCredit": "WEENYBEENY × SANRIO / 텐바이텐",
    "store": "텐바이텐 (10x10) 온라인",
    "price": "판매처 확인",
    "icon": "💝",
    "link": "https://www.10x10.co.kr/shopping/category_prd.asp?itemid=7544274",
    "link_label": "텐바이텐 상품 페이지",
    "affiliate_links": {},
    "tags": ["위니비니", "WEENYBEENY", "헬로키티", "하트틴케이스", "틴케이스", "캔디", "텐바이텐", "한정수량", "국내"],
    "sale_method": "온라인 판매",
    "sale_note": "텐바이텐 온라인 판매 · 한정수량 · 상품코드 7544274",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "텐바이텐 상품 페이지", "url": "https://www.10x10.co.kr/shopping/category_prd.asp?itemid=7544274"},
    ],
    "stock_guide": {
        "app": "텐바이텐 (10x10)",
        "steps": [
            "텐바이텐에서 '위니비니 헬로키티 하트틴 케이스'로 검색",
            "한정수량 상품이라 재고 소진 시 종료",
            "상품 페이지에서 옵션·배송비·유통기한 확인",
        ],
        "tip": "가격·재고는 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
    },
    "specs": [
        ["품명", "위니비니 X 산리오 헬로키티 하트틴 케이스"],
        ["브랜드", "위니비니 (WEENYBEENY) × 산리오 헬로키티"],
        ["분류", "푸드 > 가공식품 > 캐러멜/젤리 (텐바이텐 분류)"],
        ["구성", "헬로키티 하트 모양 틴 케이스 + 딸기맛 캔디"],
        ["판매처", "텐바이텐 (10x10)"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-28 텐바이텐 상품 페이지에서 확인했습니다. 위니비니가 산리오 헬로키티와 함께 낸 한정수량 하트 모양 틴 케이스로, 딸기맛 캔디가 들어 있습니다. 가격은 실시간 확인 원칙에 따라 적지 않았습니다.",
    "content_type": "sale",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["선물·파티"],
    "dm_keyword": "키티하트틴",
    "direct_url": "https://todaykitty.kr/#kr-weenybeeny-kitty-heart-teen-case-2026",
}

# ---------------------------------------------------------------- 10. MUSINSA KINKI ROBOT
KINKI = {
    "id": "musinsa-kinki-robot-winterdreams-figure",
    "date": DATE,
    "date_label": "상시 판매 · 12.28 확인",
    "badge": "무신사",
    "category": "굿즈",
    "title": "킨키로봇 토키도키 × 헬로키티와 친구들 윈터드림즈 랜덤피규어 (2412012)",
    "subtitle": "토키도키 × 헬로키티와 친구들 윈터드림즈 콜라보 랜덤피규어 · 무신사 스페셜 · 품번 2412012",
    "image": f"./assets/items/musinsa-kinki-robot-winterdreams-figure.jpg?v={IMG_VER}",
    "imageCredit": "킨키로봇 (KINKI ROBOT) × 토키도키 × 헬로키티와 친구들 / 무신사",
    "store": "무신사 (온라인)",
    "price": "판매처 확인",
    "icon": "🧸",
    "link": "https://www.musinsa.com/products/4669287",
    "link_label": "무신사 상품 페이지",
    "affiliate_links": {},
    "tags": ["킨키로봇", "KINKI ROBOT", "토키도키", "헬로키티", "윈터드림즈", "랜덤피규어", "무신사", "아트토이"],
    "sale_method": "온라인 판매",
    "sale_note": "무신사 온라인 판매 · 품번 2412012 · 무신사 회원 무료배송",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "무신사 상품 페이지", "url": "https://www.musinsa.com/products/4669287"},
    ],
    "stock_guide": {
        "app": "무신사",
        "steps": [
            "무신사에서 '킨키로봇 윈터드림즈' 또는 '토키도키 헬로키티'로 검색",
            "랜덤피규어라 디자인은 고를 수 없음",
            "상품 페이지에서 재고·배송 일정 확인",
        ],
        "tip": "가격·재고는 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
    },
    "specs": [
        ["품명", "토키도키X헬로키티와 친구들 윈터드림즈 랜덤피규어"],
        ["브랜드", "킨키로봇 (KINKI ROBOT) · 토키도키 × 헬로키티와 친구들"],
        ["품번", "2412012"],
        ["분류", "토이/피규어 · 취미"],
        ["판매처", "무신사"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-28 무신사 상품 페이지에서 확인했습니다. 국내 아트토이 브랜드 킨키로봇이 토키도키·헬로키티와 친구들과 함께 낸 윈터드림즈 랜덤피규어입니다. 가격은 실시간 확인 원칙에 따라 적지 않았습니다.",
    "content_type": "sale",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["선물·파티"],
    "dm_keyword": "키티윈터피규어",
    "direct_url": "https://todaykitty.kr/#musinsa-kinki-robot-winterdreams-figure",
}

# ---------------------------------------------------------------- 11. STARBUCKS GREEN RIBBON PLUSH (29CM)
SBGREEN = {
    "id": "cm29-starbucks-greenribbon-kitty-plush",
    "date": DATE,
    "date_label": "상시 판매 · 12.28 확인",
    "badge": "스타벅스",
    "category": "카페·푸드",
    "title": "스타벅스 스위트 그린리본 헬로키티 인형 (29CM)",
    "subtitle": "스타벅스 X 헬로키티 · 그린 리본 헬로키티 인형 · 손에 쿠키를 붙였다 뗄 수 있는 디테일 · 29CM 47,000원",
    "image": f"./assets/items/cm29-starbucks-greenribbon-kitty-plush.jpg?v={IMG_VER}",
    "imageCredit": "스타벅스 코리아 (STARBUCKS) / 29CM",
    "store": "29CM (온라인)",
    "price": "판매처 확인",
    "icon": "🎄",
    "link": "https://www.29cm.co.kr/products/4370049",
    "link_label": "29CM 상품 페이지",
    "affiliate_links": {},
    "tags": ["스타벅스", "STARBUCKS", "헬로키티", "그린리본", "인형", "29CM", "크리스마스", "콜라보"],
    "sale_method": "온라인 판매",
    "sale_note": "29CM 온라인 판매 · 상품번호 4370049 · 스페셜 신상품",
    "channel_type": "online",
    "dday": {"type": "always"},
    "price_table": [],
    "channels": [
        {"label": "29CM 상품 페이지", "url": "https://www.29cm.co.kr/products/4370049"},
    ],
    "stock_guide": {
        "app": "29CM",
        "steps": [
            "29CM에서 '스타벅스 스위트 그린리본 헬로키티 인형'으로 검색",
            "상품번호 4370049 · 스타벅스 브랜드관에서 구매",
            "상품 페이지에서 재고·배송비 확인",
        ],
        "tip": "가격·재고는 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
    },
    "specs": [
        ["품명", "스타벅스 스위트 그린리본 헬로키티 인형"],
        ["브랜드", "스타벅스 코리아 (STARBUCKS) × 헬로키티"],
        ["상품번호", "4370049"],
        ["특징", "그린 리본 헬로키티 인형 · 손에 쿠키를 붙였다 뗄 수 있는 디테일"],
        ["제조국", "중국"],
        ["판매처", "29CM"],
        ["가격", "판매처 확인"],
    ],
    "note": "2026-12-28 29CM 상품 페이지에서 확인했습니다. 스타벅스가 산리오 헬로키티와 함께 낸 '스위트 그린리본 헬로키티' 인형입니다. 가격은 실시간 확인 원칙에 따라 적지 않았습니다.",
    "content_type": "sale",
    "role": "bait",
    "season_themes": ["연말 선물"],
    "curation_themes": ["선물·파티"],
    "dm_keyword": "키티그린리본",
    "direct_url": "https://todaykitty.kr/#cm29-starbucks-greenribbon-kitty-plush",
}


# ---------------------------------------------------------------- JEWELRY (6)
def jewelry(id_, title, subtitle, link, code, kind, material, size, dm, note, tags,
             extra_specs=None, icon="💍"):
    specs = [
        ["종류", kind],
        ["브랜드", "산리오 헬로키티주얼리 (제조·판매 쥬얼밸리)"],
        ["소재", material],
    ]
    if size:
        specs.append(["치수", size])
    specs += [
        ["품번", code],
        ["제조국", "중국"],
        ["판매처", "현대Hmall·신세계몰"],
        ["가격", "판매처 확인"],
    ]
    if extra_specs:
        specs = extra_specs + specs
    return {
        "id": id_,
        "date": DATE,
        "date_label": "상시 판매 · 12.28 확인",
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


KR_HLGN300 = jewelry(
    "kr-jewelry-14k-gold-necklace-hlgn300-kitty",
    "산리오 헬로키티주얼리 14K골드 목걸이 HLGN300",
    "프리미엄 14K 골드 헬로키티 목걸이 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637605",
    "HLGN300", "목걸이", "14K 골드", "HLGN300",
    "키티300목걸이",
    "2026-12-28 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 목걸이 HLGN300입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "목걸이", "14K골드", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "14K 골드 헬로키티 목걸이"]],
)

KR_HLGE300 = jewelry(
    "kr-jewelry-14k-gold-petite-earrings-hlge300-kitty",
    "산리오 헬로키티주얼리 14K골드 쁘띠 원터치 귀걸이 HLGE300",
    "프리미엄 14K 골드 쁘띠 원터치 귀걸이 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637795",
    "HLGE300", "귀걸이 (원터치)", "14K 골드", "HLGE300",
    "키티300귀걸이",
    "2026-12-28 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 쁘띠 원터치 귀걸이 HLGE300입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "귀걸이", "14K골드", "쁘띠", "원터치", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "14K 골드 쁘띠 원터치 귀걸이"]],
)

KR_HLGM260 = jewelry(
    "kr-jewelry-14k-gold-kids-coin-pendant-hlgm260-kitty",
    "산리오 헬로키티주얼리 14K골드 키즈 코인 펜던트 3종 택1 HLGM260",
    "프리미엄 14K 골드 키즈 코인 펜던트 3종 중 택1 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637821",
    "HLGM260", "펜던트 (3종 택1)", "14K 골드", "3종 옵션 중 1개 선택",
    "키티코인펜던트",
    "2026-12-28 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 키즈 코인 펜던트 3종 택1 HLGM260입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "펜던트", "14K골드", "키즈", "코인", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "14K 골드 키즈 코인 펜던트 · 3종 옵션 중 택1"]],
)

KR_HLSE296 = jewelry(
    "kr-jewelry-heart-silver-ring-earrings-hlse296p-kitty",
    "산리오 헬로키티주얼리 하트컬렉션 원터치 링귀걸이 HLSE296-P",
    "프리미엄 실버 하트컬렉션 원터치 링귀걸이 · 진주 드롭 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965162",
    "HLSE296-P", "링귀걸이 (원터치)", "실버 (925)", "HLSE296-P",
    "키티296귀걸이",
    "2026-12-28 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 하트컬렉션 실버 원터치 링귀걸이 HLSE296-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "링귀걸이", "실버", "하트", "원터치", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "하트컬렉션 실버 원터치 링귀걸이"]],
)

KR_HLS353 = jewelry(
    "kr-jewelry-luckyclover-malachite-ring-set-hls353-kitty",
    "산리오 헬로키티주얼리 럭키클로버컬렉션 실버 말라카이트 원석 반지 2종세트 HLS353",
    "프리미엄 실버 말라카이트 원석 반지 2종세트 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965149",
    "HLS353", "반지 2종세트", "실버 (925) · 말라카이트 원석", "HLS353",
    "키티말라카이트",
    "2026-12-28 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 럭키클로버컬렉션 실버 말라카이트 원석 반지 2종세트 HLS353입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "반지", "실버", "말라카이트", "럭키클로버", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "럭키클로버컬렉션 실버 말라카이트 원석 반지 2종세트"]],
)

KR_HLSE345 = jewelry(
    "kr-jewelry-summermarine-silver-piercing-hlse345-kitty",
    "산리오 헬로키티주얼리 썸머마린컬렉션 실버 피어싱(외짝) 4종 패키지 HLSE345",
    "프리미엄 실버 피어싱 외짝 4종 패키지 · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965595",
    "HLSE345", "피어싱 4종 패키지", "실버 (925)", "HLSE345",
    "키티썸머피어싱",
    "2026-12-28 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 썸머마린컬렉션 실버 피어싱(외짝) 4종 패키지 HLSE345입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "피어싱", "실버", "썸머마린", "프리미엄", "쥬얼리"],
    extra_specs=[["특징", "썸머마린컬렉션 실버 피어싱(외짝) 4종 패키지"]],
)

NEW_ITEMS = [
    ZEBRA,
    PERIHAPI,
    AVAIL,
    AYANOKOJI,
    PURO,
    ECOME,
    AHOLIC,
    BANDAI,
    WEENY,
    KINKI,
    SBGREEN,
    KR_HLGN300,
    KR_HLGE300,
    KR_HLGM260,
    KR_HLSE296,
    KR_HLS353,
    KR_HLSE345,
]


def main() -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    items = data["items"]
    ids = {it["id"] for it in items}
    kws = {it.get("dm_keyword") for it in items if it.get("dm_keyword")}

    for new in NEW_ITEMS:
        if new["id"] in ids:
            raise SystemExit("[x] 이미 있는 id: %s" % new["id"])
        if new.get("dm_keyword") in kws:
            raise SystemExit("[x] 이미 있는 dm_keyword: %s" % new.get("dm_keyword"))
        img = ROOT / new["image"].split("?")[0].lstrip("./")
        if not img.exists():
            raise SystemExit("[x] 이미지 없음: %s" % img)
        ids.add(new["id"])
        kws.add(new.get("dm_keyword"))

    for new in reversed(NEW_ITEMS):
        items.insert(0, new)

    data["updated"] = DATE
    data["notice"] = "가격·재고·행사 기간은 2026-12-28 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("items", len(items))
    for it in NEW_ITEMS:
        print("  +", it["id"], "|", it["title"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
