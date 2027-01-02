#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2027-01-02 10:05 '타 채널 일일 소싱' — 신규 반영분 51종.

원칙: **실시간 가격 확인·가격 기입 없이 검증된 상품 링크만 반영**.
- 신세계몰(SSG) 단독 프리미엄 쥬얼리 6종(보류 해소 4 + 신규 2) — price: "판매처 확인".
- 레스포색 × 헬로키티 Heart to Heart 9종 · 아떼 바네사브루노 Hello Kitty x athe 14종 — price: "판매처 확인".
- 알티피아 헬로키티 홀리데이 캐리어·레디백 2종 · 타카라바코 헬로키티 시계 2종 — price: "판매처 확인".
- 스노우피크 × 헬로키티 8종 · 뉴에라 × 산리오 헬로키티 5종 · 크록스 2종 — price: "판매처 확인".
- 일본 공식 발표 3종(산리오 当りくじ · 세가 프라이즈 · 반프레스토 프라이즈)은 공식 표시가/경품만 옮긴다.

    python3 tools/apply_0102_sourcing.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
DATE = "2027-01-02"
IMG_VER = "2027010201"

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


# ================================================================ SSG JEWELRY (6)
def ssg_jewelry(item_id, code, id_, title, kind, material, feature, dm, extra_tags):
    link = f"https://m-shinsegaemall.ssg.com/item/itemView.ssg?itemId={item_id}&siteNo=6004&salestrNo=6005"
    mat_tag = "14K골드" if "14K" in material else "실버"
    kind_root = kind.split()[0]
    tags = ["산리오", "헬로키티주얼리", kind_root, mat_tag] + extra_tags + ["프리미엄", "쥬얼리"]
    specs = [
        ["특징", feature],
        ["종류", kind],
        ["브랜드", "산리오 헬로키티주얼리 (제조·판매 쥬얼밸리)"],
        ["소재", material],
        ["품번", code],
        ["판매처", "신세계몰 (SSG)"],
        ["가격", "판매처 확인"],
    ]
    return base(
        id=id_,
        date_label="상시 판매 · 1.2 확인",
        badge="프리미엄 쥬얼리",
        category="패션·언더웨어",
        title=title,
        subtitle=f"프리미엄 {material} {kind} · 신세계몰",
        imageCredit="산리오 헬로키티주얼리 (쥬얼밸리) / 신세계몰",
        store="신세계몰 (SSG) 온라인",
        price="판매처 확인",
        icon="💍",
        link=link,
        link_label="신세계몰 상품 페이지",
        tags=tags,
        sale_method="온라인 판매",
        sale_note=f"신세계몰 온라인 판매 · 품번 {code}",
        channel_type="online",
        dday={"type": "always"},
        price_table=[],
        channels=[
            {"label": "신세계몰 상품 페이지", "url": link},
            {"label": "신세계몰 헬로키티 브랜드관", "url": SSG_BRAND_URL},
        ],
        stock_guide={
            "app": "신세계몰 (SSG)",
            "steps": [
                f"신세계몰에서 '헬로키티주얼리' 또는 품번 {code}를 검색",
                feature,
                "상품 페이지에서 재고·가격·배송 일정 확인",
            ],
            "tip": "가격·할인은 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
        },
        specs=specs,
        note=f"2027-01-02 신세계몰 헬로키티 브랜드관에서 확인했습니다. {title}입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        content_type="sale",
        role="revenue",
        season_themes=["신년"],
        curation_themes=["패션·소품"],
        dm_keyword=dm,
    )


SSG = [
    ssg_jewelry(
        "1000686740554", "HLSE363", "kr-jewelry-newheart-silver-earcuff-hlse363-kitty",
        "산리오 헬로키티주얼리 뉴하트컬렉션 실버 이어커프(외짝) HLSE363",
        "이어커프 (외짝)", "실버", "뉴하트컬렉션 실버 이어커프 (외짝)",
        "키티이어커프", ["이어커프", "귀걸이", "뉴하트"],
    ),
    ssg_jewelry(
        "1000686729266", "HLSBR373", "kr-jewelry-silver-freshwater-pearl-bead-bracelet-hlsbr373-kitty",
        "산리오 헬로키티주얼리 실버 담수진주 비드 팔찌 HLSBR373",
        "팔찌", "실버 · 담수진주", "실버 담수진주 비드 팔찌",
        "키티진주팔찌", ["팔찌", "담수진주", "진주"],
    ),
    ssg_jewelry(
        "1000687726622", "HLS177-W", "kr-jewelry-trendy-2set-white-hls177w-kitty",
        "산리오 헬로키티주얼리 트렌디 2종세트(화이트) HLS177-W",
        "2종세트 (목걸이·귀걸이)", "실버", "트렌디 2종세트 (화이트)",
        "키티트렌디세트", ["세트", "화이트", "목걸이", "귀걸이"],
    ),
    ssg_jewelry(
        "1000715122070", "HLBR236_12", "kr-jewelry-birthstone-ribbon-pearl-bracelet-hlbr236-kitty",
        "산리오 헬로키티주얼리 탄생석 리본 진주팔찌 12종 택1 (HLBR236_12)",
        "팔찌 (탄생석 12종 택1)", "실버 · 진주", "탄생석 리본 진주팔찌 12종 택1",
        "키티탄생석팔찌", ["팔찌", "탄생석", "리본", "진주"],
    ),
    ssg_jewelry(
        "1000715122066", "HLBR237_12", "kr-jewelry-signature-birthstone-pearl-bracelet-hlbr237-kitty",
        "산리오 헬로키티주얼리 시그니처 탄생석 진주 팔찌 12종 택1 (HLBR237_12)",
        "팔찌 (탄생석 12종 택1)", "실버 · 진주", "시그니처 탄생석 진주 팔찌 12종 택1",
        "키티시그니처팔찌", ["팔찌", "탄생석", "진주", "시그니처"],
    ),
    ssg_jewelry(
        "1000715939310", "미표기", "kr-jewelry-silver-yuhwa-petit-bracelet-charm-10types-kitty",
        "산리오 헬로키티주얼리 실버 유화 쁘띠 팔찌참 10종 택1",
        "팔찌참 (10종 택1)", "실버", "실버 유화 쁘띠 팔찌참 10종 택1",
        "키티팔찌참", ["팔찌참", "유화", "쁘띠", "참"],
    ),
]


# ================================================================ HMALL GENERIC
def hmall(
    id_, title, subtitle, slitm, kind, brand, dm, tags, icon,
    category="패션·언더웨어", badge="프리미엄 콜라보", model="",
    extra_specs=None, feature="",
):
    link = f"https://www.hmall.com/md/pda/itemPtc?slitmCd={slitm}"
    specs = []
    if feature:
        specs.append(["특징", feature])
    specs += [["종류", kind], ["브랜드", brand]]
    if model:
        specs.append(["모델", model])
    specs += [["판매처", "현대Hmall"], ["가격", "판매처 확인"]]
    if extra_specs:
        specs = extra_specs + specs
    return base(
        id=id_,
        date_label="상시 판매 · 1.2 확인",
        badge=badge,
        category=category,
        title=title,
        subtitle=subtitle,
        imageCredit=f"{brand} / 현대Hmall",
        store="현대Hmall (온라인)",
        price="판매처 확인",
        icon=icon,
        link=link,
        link_label="현대Hmall 상품 페이지",
        tags=tags,
        sale_method="온라인 판매",
        sale_note="현대Hmall 온라인 판매 · 옵션·재고·배송은 판매처 확인",
        channel_type="online",
        dday={"type": "always"},
        price_table=[],
        channels=[{"label": "현대Hmall 상품 페이지", "url": link}],
        stock_guide={
            "app": "현대Hmall",
            "steps": [
                f"현대Hmall에서 '{title}' 또는 모델명을 검색",
                subtitle,
                "상품 페이지에서 옵션·재고·가격 확인",
            ],
            "tip": "가격·할인은 실시간 확인 원칙에 따라 적지 않았습니다. 판매처에서 확인하세요.",
        },
        specs=specs,
        note=f"2027-01-02 현대Hmall 모바일 상품 페이지에서 확인했습니다. {title}입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
        content_type="sale",
        role="revenue",
        season_themes=["신년"],
        curation_themes=["패션·소품"],
        dm_keyword=dm,
    )


# ---------------- 레스포색 × 헬로키티 Heart to Heart (9)
LESPORTSAC = [
    hmall(
        "kr-lesportsac-hello-kitty-heart2heart-deluxe-weekender",
        "레스포색 × 헬로키티 하트 투 하트 디럭스 미디움 위켄더 (4318.HF61)",
        "프리미엄 콜라보 위켄더백 · 하트 투 하트 패턴 · 현대Hmall",
        "2252634982", "위켄더백", "레스포색 (LeSportsac) × 헬로키티", "키티레스포위켄더",
        ["레스포색", "LeSportsac", "헬로키티", "가방", "위켄더", "하트투하트", "콜라보", "프리미엄"],
        "👜", model="4318.HF61", feature="헬로키티 하트 투 하트 디럭스 미디움 위켄더",
    ),
    hmall(
        "kr-lesportsac-hello-kitty-heart2heart-small-voyager-backpack",
        "레스포색 × 헬로키티 하트 투 하트 스몰 보이저 백팩 (1429.HF61)",
        "프리미엄 콜라보 백팩 · 하트 투 하트 패턴 · 현대Hmall",
        "2251604399", "백팩 (스몰 보이저)", "레스포색 (LeSportsac) × 헬로키티", "키티레스포보이저",
        ["레스포색", "LeSportsac", "헬로키티", "가방", "백팩", "하트투하트", "콜라보", "프리미엄"],
        "🎒", model="1429.HF61", feature="헬로키티 하트 투 하트 스몰 보이저 백팩",
    ),
    hmall(
        "kr-lesportsac-hello-kitty-heart2heart-small-everyday-backpack",
        "레스포색 × 헬로키티 하트 투 하트 스몰 에브리데이 백팩 (1801.HF61)",
        "프리미엄 콜라보 백팩 · 하트 투 하트 패턴 · 현대Hmall",
        "2252634914", "백팩 (스몰 에브리데이)", "레스포색 (LeSportsac) × 헬로키티", "키티레스포백팩",
        ["레스포색", "LeSportsac", "헬로키티", "가방", "백팩", "하트투하트", "콜라보", "프리미엄"],
        "🎒", model="1801.HF61", feature="헬로키티 하트 투 하트 스몰 에브리데이 백팩",
    ),
    hmall(
        "kr-lesportsac-hello-kitty-heart2heart-classic-hobo",
        "레스포색 × 헬로키티 하트 투 하트 클래식 호보백 (7520.HF61)",
        "프리미엄 콜라보 호보백 · 하트 투 하트 패턴 · 현대Hmall",
        "2251604260", "호보백", "레스포색 (LeSportsac) × 헬로키티", "키티레스포호보",
        ["레스포색", "LeSportsac", "헬로키티", "가방", "호보백", "하트투하트", "콜라보", "프리미엄"],
        "👜", model="7520.HF61", feature="헬로키티 하트 투 하트 클래식 호보백",
    ),
    hmall(
        "kr-lesportsac-hello-kitty-heart2heart-everyday-small-satchel",
        "레스포색 × 헬로키티 하트 투 하트 에브리데이 스몰 사첼백 (3868.HF61)",
        "프리미엄 콜라보 사첼백 · 하트 투 하트 패턴 · 현대Hmall",
        "2251604320", "사첼백 (스몰)", "레스포색 (LeSportsac) × 헬로키티", "키티레스포사첼",
        ["레스포색", "LeSportsac", "헬로키티", "가방", "사첼백", "하트투하트", "콜라보", "프리미엄"],
        "👜", model="3868.HF61", feature="헬로키티 하트 투 하트 에브리데이 스몰 사첼백",
    ),
    hmall(
        "kr-lesportsac-hello-kitty-heart2heart-ew-handbag",
        "레스포색 × 헬로키티 하트 투 하트 E/W 핸드백 (1303.HF61)",
        "프리미엄 콜라보 핸드백 · 하트 투 하트 패턴 · 현대Hmall",
        "2251604267", "핸드백 (E/W)", "레스포색 (LeSportsac) × 헬로키티", "키티레스포핸드백",
        ["레스포색", "LeSportsac", "헬로키티", "가방", "핸드백", "하트투하트", "콜라보", "프리미엄"],
        "👜", model="1303.HF61", feature="헬로키티 하트 투 하트 E/W 핸드백",
    ),
    hmall(
        "kr-lesportsac-hello-kitty-heart2heart-large-emerald-tote",
        "레스포색 × 헬로키티 하트 투 하트 라지 에메랄드 토트백 (1589.HF61)",
        "프리미엄 콜라보 토트백 · 하트 투 하트 패턴 · 현대Hmall",
        "2251604010", "토트백 (라지)", "레스포색 (LeSportsac) × 헬로키티", "키티레스포토트",
        ["레스포색", "LeSportsac", "헬로키티", "가방", "토트백", "하트투하트", "콜라보", "프리미엄"],
        "👜", model="1589.HF61", feature="헬로키티 하트 투 하트 라지 에메랄드 토트백",
    ),
    hmall(
        "kr-lesportsac-hello-kitty-lotsoflove-heart-pouch",
        "레스포색 × 헬로키티 랏츠오브 러브 하트 파우치 (3861.HF62)",
        "프리미엄 콜라보 파우치 · 하트 패턴 · 현대Hmall",
        "2251604140", "파우치", "레스포색 (LeSportsac) × 헬로키티", "키티레스포파우치",
        ["레스포색", "LeSportsac", "헬로키티", "파우치", "하트", "콜라보", "프리미엄"],
        "👝", model="3861.HF62", feature="헬로키티 랏츠오브 러브 하트 파우치",
    ),
    hmall(
        "kr-lesportsac-hello-kitty-heart2heart-cosmetic-clutch",
        "레스포색 × 헬로키티 하트 투 하트 코스메틱 클러치 (7105.HH53)",
        "프리미엄 콜라보 코스메틱 클러치 · 하트 투 하트 패턴 · 현대Hmall",
        "2251604265", "코스메틱 클러치", "레스포색 (LeSportsac) × 헬로키티", "키티레스포클러치",
        ["레스포색", "LeSportsac", "헬로키티", "파우치", "클러치", "하트투하트", "콜라보", "프리미엄"],
        "👛", model="7105.HH53", feature="헬로키티 하트 투 하트 코스메틱 클러치",
    ),
]

# ---------------- 아떼 바네사브루노 Hello Kitty x athe (14)
ATHE = [
    hmall(
        "kr-athe-hello-kitty-rebon-glossy-nylon-back",
        "아떼 바네사브루노 × 헬로키티 르봉 글로시 나일론 백 (AABA6E003BK)",
        "프리미엄 콜라보 르봉 백 · 글로시 나일론 · 현대Hmall",
        "2252810413", "백 (르봉 · 글로시 나일론)", "아떼 바네사브루노 (Hello Kitty x athe)", "키티아떼글로시백",
        ["아떼바네사브루노", "athe", "헬로키티", "가방", "르봉", "나일론", "콜라보", "프리미엄"],
        "👜", model="AABA6E003BK", feature="Hello Kitty x athe 르봉 글로시 나일론 백",
    ),
    hmall(
        "kr-athe-hello-kitty-rebon-dot-navy-bag",
        "아떼 바네사브루노 × 헬로키티 르봉 도트 네이비 백 (AABA6E002G3)",
        "프리미엄 콜라보 르봉 백 · 도트 네이비 · 현대Hmall",
        "2252839446", "백 (르봉 · 도트 네이비)", "아떼 바네사브루노 (Hello Kitty x athe)", "키티아떼네이비백",
        ["아떼바네사브루노", "athe", "헬로키티", "가방", "르봉", "도트", "네이비", "콜라보", "프리미엄"],
        "👜", model="AABA6E002G3", feature="Hello Kitty x athe 르봉 도트 네이비 백",
    ),
    hmall(
        "kr-athe-hello-kitty-stud-rebon-pouch",
        "아떼 바네사브루노 × 헬로키티 스터드 르봉 파우치 (AAWA6E003BK)",
        "프리미엄 콜라보 파우치 · 스터드 르봉 · 현대Hmall",
        "2252400920", "파우치 (스터드 르봉)", "아떼 바네사브루노 (Hello Kitty x athe)", "키티아떼스터드파우치",
        ["아떼바네사브루노", "athe", "헬로키티", "파우치", "스터드", "르봉", "콜라보", "프리미엄"],
        "👝", model="AAWA6E003BK", feature="Hello Kitty x athe 스터드 르봉 파우치",
    ),
    hmall(
        "kr-athe-hello-kitty-black-pouch-keyring",
        "아떼 바네사브루노 × 헬로키티 블랙 파우치 키링 (AAWA6E015BK)",
        "프리미엄 콜라보 파우치 키링 · 블랙 · 현대Hmall",
        "2252839405", "파우치 키링", "아떼 바네사브루노 (Hello Kitty x athe)", "키티아떼키링",
        ["아떼바네사브루노", "athe", "헬로키티", "키링", "파우치", "블랙", "콜라보", "프리미엄"],
        "🔑", model="AAWA6E015BK", feature="Hello Kitty x athe 블랙 파우치 키링",
    ),
    hmall(
        "kr-athe-hello-kitty-stud-silver-strap",
        "아떼 바네사브루노 × 헬로키티 스터드 실버 스트랩 (AAWA6E006SV)",
        "프리미엄 콜라보 스트랩 · 스터드 실버 · 현대Hmall",
        "2245239368", "스트랩 (스터드 실버)", "아떼 바네사브루노 (Hello Kitty x athe)", "키티아떼실버스트랩",
        ["아떼바네사브루노", "athe", "헬로키티", "스트랩", "스터드", "실버", "콜라보", "프리미엄"],
        "🎀", model="AAWA6E006SV", feature="Hello Kitty x athe 스터드 실버 스트랩",
    ),
    hmall(
        "kr-athe-hello-kitty-stud-strap-mini",
        "아떼 바네사브루노 × 헬로키티 스터드 스트랩 미니 (AAWA6E005BK)",
        "프리미엄 콜라보 스트랩 미니 · 스터드 블랙 · 현대Hmall",
        "2245239370", "스트랩 미니 (스터드 블랙)", "아떼 바네사브루노 (Hello Kitty x athe)", "키티아떼스트랩미니",
        ["아떼바네사브루노", "athe", "헬로키티", "스트랩", "스터드", "미니", "콜라보", "프리미엄"],
        "🎀", model="AAWA6E005BK", feature="Hello Kitty x athe 스터드 스트랩 미니",
    ),
    hmall(
        "kr-athe-hello-kitty-stud-brown-strap",
        "아떼 바네사브루노 × 헬로키티 스터드 브라운 스트랩 (AAWA6E005W3)",
        "프리미엄 콜라보 스트랩 · 스터드 브라운 · 현대Hmall",
        "2245239372", "스트랩 (스터드 브라운)", "아떼 바네사브루노 (Hello Kitty x athe)", "키티아떼브라운스트랩",
        ["아떼바네사브루노", "athe", "헬로키티", "스트랩", "스터드", "브라운", "콜라보", "프리미엄"],
        "🎀", model="AAWA6E005W3", feature="Hello Kitty x athe 스터드 브라운 스트랩",
    ),
    hmall(
        "kr-athe-hello-kitty-dot-pink-rebon-pouch",
        "아떼 바네사브루노 × 헬로키티 도트 핑크 르봉 파우치 (AAWA6E002P2)",
        "프리미엄 콜라보 파우치 · 도트 핑크 · 현대Hmall",
        "2252423281", "파우치 (도트 핑크 르봉)", "아떼 바네사브루노 (Hello Kitty x athe)", "키티아떼핑크파우치",
        ["아떼바네사브루노", "athe", "헬로키티", "파우치", "도트", "핑크", "르봉", "콜라보", "프리미엄"],
        "👝", model="AAWA6E002P2", feature="Hello Kitty x athe 도트 핑크 르봉 파우치",
    ),
    hmall(
        "kr-athe-hello-kitty-dot-gray-rebon-pouch",
        "아떼 바네사브루노 × 헬로키티 도트 그레이 르봉 파우치 (AAWA6E002G3)",
        "프리미엄 콜라보 파우치 · 도트 그레이 · 현대Hmall",
        "2252423280", "파우치 (도트 그레이 르봉)", "아떼 바네사브루노 (Hello Kitty x athe)", "키티아떼그레이파우치",
        ["아떼바네사브루노", "athe", "헬로키티", "파우치", "도트", "그레이", "르봉", "콜라보", "프리미엄"],
        "👝", model="AAWA6E002G3", feature="Hello Kitty x athe 도트 그레이 르봉 파우치",
    ),
    hmall(
        "kr-athe-hello-kitty-dot-gray-tote",
        "아떼 바네사브루노 × 헬로키티 도트 그레이 토트백 (AABA6E022G3)",
        "프리미엄 콜라보 토트백 · 도트 그레이 · 현대Hmall",
        "2252839255", "토트백 (도트 그레이)", "아떼 바네사브루노 (Hello Kitty x athe)", "키티아떼그레이토트",
        ["아떼바네사브루노", "athe", "헬로키티", "가방", "토트백", "도트", "그레이", "콜라보", "프리미엄"],
        "👜", model="AABA6E022G3", feature="Hello Kitty x athe 도트 그레이 토트백",
    ),
    hmall(
        "kr-athe-hello-kitty-leopard-brown-tote",
        "아떼 바네사브루노 × 헬로키티 레오파드 브라운 토트백 (AABA6E021W2)",
        "프리미엄 콜라보 토트백 · 레오파드 브라운 · 현대Hmall",
        "2252839460", "토트백 (레오파드 브라운)", "아떼 바네사브루노 (Hello Kitty x athe)", "키티아떼레오파드브라운",
        ["아떼바네사브루노", "athe", "헬로키티", "가방", "토트백", "레오파드", "브라운", "콜라보", "프리미엄"],
        "👜", model="AABA6E021W2", feature="Hello Kitty x athe 레오파드 브라운 토트백",
    ),
    hmall(
        "kr-athe-hello-kitty-dot-pink-tote-s",
        "아떼 바네사브루노 × 헬로키티 도트 핑크 토트백 S (AABA6E022P2)",
        "프리미엄 콜라보 토트백 · 도트 핑크 · 현대Hmall",
        "2252839367", "토트백 (도트 핑크 S)", "아떼 바네사브루노 (Hello Kitty x athe)", "키티아떼핑크토트",
        ["아떼바네사브루노", "athe", "헬로키티", "가방", "토트백", "도트", "핑크", "콜라보", "프리미엄"],
        "👜", model="AABA6E022P2", feature="Hello Kitty x athe 도트 핑크 토트백 S",
    ),
    hmall(
        "kr-athe-hello-kitty-leopard-gray-tote",
        "아떼 바네사브루노 × 헬로키티 레오파드 그레이 토트백 (AABA6E021G3)",
        "프리미엄 콜라보 토트백 · 레오파드 그레이 · 현대Hmall",
        "2252839222", "토트백 (레오파드 그레이)", "아떼 바네사브루노 (Hello Kitty x athe)", "키티아떼레오파드그레이",
        ["아떼바네사브루노", "athe", "헬로키티", "가방", "토트백", "레오파드", "그레이", "콜라보", "프리미엄"],
        "👜", model="AABA6E021G3", feature="Hello Kitty x athe 레오파드 그레이 토트백",
    ),
    hmall(
        "kr-athe-hello-kitty-auto-3step-umbrella",
        "아떼 바네사브루노 × 헬로키티 자동 3단 우양산 (AAUM6E002G2)",
        "프리미엄 콜라보 자동 3단 우양산 · 네이비 · 현대Hmall",
        "2252498468", "우양산 (자동 3단)", "아떼 바네사브루노 (Hello Kitty x athe)", "키티아떼우산",
        ["아떼바네사브루노", "athe", "헬로키티", "우양산", "우산", "양산", "콜라보", "프리미엄"],
        "☂️", category="패션·언더웨어", model="AAUM6E002G2", feature="Hello Kitty x athe 자동 3단 우양산",
    ),
]

# ---------------- 알티피아 · 타카라바코 (4)
ACCESSORY = [
    hmall(
        "kr-altipia-hello-kitty-holiday-carrier-18",
        "알티피아 × 헬로키티 홀리데이 여행용 캐리어 18인치",
        "프리미엄 여행 캐리어 18인치 · 헬로키티 홀리데이 · 현대Hmall",
        "2247602837", "여행용 캐리어 (18인치)", "알티피아 × 헬로키티", "키티캐리어",
        ["알티피아", "헬로키티", "캐리어", "여행", "가방", "프리미엄"],
        "🧳", badge="프리미엄 굿즈", feature="헬로키티 홀리데이 여행용 캐리어 18인치",
    ),
    hmall(
        "kr-altipia-hello-kitty-holiday-cross-readybag-16",
        "알티피아 × 헬로키티 홀리데이 크로스 레디백 16인치",
        "프리미엄 크로스 레디백 16인치 · 헬로키티 홀리데이 · 현대Hmall",
        "2247602838", "크로스 레디백 (16인치)", "알티피아 × 헬로키티", "키티레디백",
        ["알티피아", "헬로키티", "레디백", "크로스백", "여행", "가방", "프리미엄"],
        "👜", badge="프리미엄 굿즈", feature="헬로키티 홀리데이 크로스 레디백 16인치",
    ),
    hmall(
        "kr-takarabako-hello-kitty-pink-leather-watch",
        "타카라바코 × 헬로키티 핑크 가죽 밴드 손목시계",
        "프리미엄 손목시계 · 핑크 가죽 밴드 · 현대Hmall",
        "2253782514", "손목시계 (가죽 밴드)", "다는없소 타카라바코 × 헬로키티", "키티가죽시계",
        ["타카라바코", "다는없소", "헬로키티", "손목시계", "시계", "가죽", "프리미엄"],
        "⌚", badge="프리미엄 굿즈", feature="헬로키티 핑크 가죽 밴드 시계",
    ),
    hmall(
        "kr-takarabako-hello-kitty-fashion-watch",
        "타카라바코 × 헬로키티 패션 워치",
        "프리미엄 손목시계 · 패션 워치 · 현대Hmall",
        "2253782518", "손목시계 (패션 워치)", "다는없소 타카라바코 × 헬로키티", "키티패션워치",
        ["타카라바코", "다는없소", "헬로키티", "손목시계", "시계", "패션워치", "프리미엄"],
        "⌚", badge="프리미엄 굿즈", feature="헬로키티 패션 워치",
    ),
]

# ---------------- 스노우피크 × 헬로키티 (8)
SNOWPEAK = [
    hmall(
        "kr-snowpeak-kitty-pigment-dye-sweatshirt-s26fwfht85",
        "스노우피크 × 헬로키티 피그먼트 다잉 여성 맨투맨 (초코 브라운, S26FWFHT85)",
        "프리미엄 콜라보 맨투맨 · 피그먼트 다잉 · 초코 브라운 · 현대Hmall",
        "2259911664", "맨투맨 (여성)", "스노우피크 (SNOW PEAK) × 헬로키티", "키티피그먼트맨투맨",
        ["스노우피크", "SNOW PEAK", "헬로키티", "맨투맨", "피그먼트", "콜라보", "프리미엄", "의류"],
        "🧥", model="S26FWFHT85", feature="피그먼트 다잉 여성 맨투맨 · 초코 브라운 (다른 컬러 별도)",
    ),
    hmall(
        "kr-snowpeak-kitty-fleece-pants-s26wwffp85",
        "스노우피크 × 헬로키티 플리스 여성 팬츠 (라이트 핑크, S26WWFFP85)",
        "프리미엄 콜라보 플리스 팬츠 · 라이트 핑크 · 현대Hmall",
        "2259909869", "팬츠 (여성 플리스)", "스노우피크 (SNOW PEAK) × 헬로키티", "키티플리스팬츠",
        ["스노우피크", "SNOW PEAK", "헬로키티", "팬츠", "플리스", "콜라보", "프리미엄", "의류"],
        "👖", model="S26WWFFP85", feature="플리스 여성 팬츠 · 라이트 핑크",
    ),
    hmall(
        "kr-snowpeak-kitty-light-brushed-sweatshirt-s26wwfht87",
        "스노우피크 × 헬로키티 약기모 여성 맨투맨 (라이트 블루, S26WWFHT87)",
        "프리미엄 콜라보 약기모 맨투맨 · 라이트 블루 · 현대Hmall",
        "2259909425", "맨투맨 (여성 약기모)", "스노우피크 (SNOW PEAK) × 헬로키티", "키티약기모맨투맨",
        ["스노우피크", "SNOW PEAK", "헬로키티", "맨투맨", "약기모", "콜라보", "프리미엄", "의류"],
        "🧥", model="S26WWFHT87", feature="약기모 여성 맨투맨 · 라이트 블루",
    ),
    hmall(
        "kr-snowpeak-kitty-waffle-longsleeve-s26fwftl87",
        "스노우피크 × 헬로키티 와플 여성 긴팔 티셔츠 (라이트 핑크, S26FWFTL87)",
        "프리미엄 콜라보 와플 긴팔 티셔츠 · 라이트 핑크 · 현대Hmall",
        "2259909423", "긴팔 티셔츠 (여성 와플)", "스노우피크 (SNOW PEAK) × 헬로키티", "키티와플티",
        ["스노우피크", "SNOW PEAK", "헬로키티", "티셔츠", "긴팔", "와플", "콜라보", "프리미엄", "의류"],
        "👕", model="S26FWFTL87", feature="와플 여성 긴팔 티셔츠 · 라이트 핑크",
    ),
    hmall(
        "kr-snowpeak-kitty-pigment-longsleeve-s26fwftl85",
        "스노우피크 × 헬로키티 피그먼트 여성 긴팔 티셔츠 (차콜, S26FWFTL85)",
        "프리미엄 콜라보 피그먼트 긴팔 티셔츠 · 차콜 · 현대Hmall",
        "2259909575", "긴팔 티셔츠 (여성 피그먼트)", "스노우피크 (SNOW PEAK) × 헬로키티", "키티피그먼트티",
        ["스노우피크", "SNOW PEAK", "헬로키티", "티셔츠", "긴팔", "피그먼트", "콜라보", "프리미엄", "의류"],
        "👕", model="S26FWFTL85", feature="피그먼트 여성 긴팔 티셔츠 · 차콜",
    ),
    hmall(
        "kr-snowpeak-kitty-kids-light-brushed-sweatshirt-s26wkfht88",
        "스노우피크 × 헬로키티 키즈 약기모 맨투맨 (라이트 베이지, S26WKFHT88)",
        "프리미엄 콜라보 키즈 약기모 맨투맨 · 라이트 베이지 · 현대Hmall",
        "2258959509", "맨투맨 (키즈 약기모)", "스노우피크 (SNOW PEAK) × 헬로키티", "키티키즈맨투맨",
        ["스노우피크", "SNOW PEAK", "헬로키티", "맨투맨", "키즈", "약기모", "콜라보", "프리미엄", "의류"],
        "🧥", model="S26WKFHT88", feature="키즈 약기모 맨투맨 · 라이트 베이지",
    ),
    hmall(
        "kr-snowpeak-kitty-kids-waffle-longsleeve-s26fkftl88",
        "스노우피크 × 헬로키티 키즈 와플 긴팔 티셔츠 (라이트 핑크, S26FKFTL88)",
        "프리미엄 콜라보 키즈 와플 긴팔 티셔츠 · 라이트 핑크 · 현대Hmall",
        "2258959558", "긴팔 티셔츠 (키즈 와플)", "스노우피크 (SNOW PEAK) × 헬로키티", "키티키즈와플티",
        ["스노우피크", "SNOW PEAK", "헬로키티", "티셔츠", "키즈", "긴팔", "와플", "콜라보", "프리미엄", "의류"],
        "👕", model="S26FKFTL88", feature="키즈 와플 긴팔 티셔츠 · 라이트 핑크",
    ),
    hmall(
        "kr-snowpeak-kitty-fleece-earflap-cap-s26wwfcp67",
        "스노우피크 × 헬로키티 플리스 고소모 (라이트 핑크, S26WWFCP67)",
        "프리미엄 콜라보 플리스 방한모 · 라이트 핑크 · 현대Hmall",
        "2256403969", "방한모 (플리스 고소모)", "스노우피크 (SNOW PEAK) × 헬로키티", "키티플리스고소모",
        ["스노우피크", "SNOW PEAK", "헬로키티", "고소모", "방한모", "플리스", "콜라보", "프리미엄"],
        "🧢", model="S26WWFCP67", feature="플리스 고소모 · 라이트 핑크",
    ),
]

# ---------------- 뉴에라 × 산리오 헬로키티 (5)
NEWERA = [
    hmall(
        "kr-newera-kitty-swarovski-fitted-cap-black",
        "뉴에라 × 산리오 헬로키티 스와로브스키 피티드캡 블랙 (15211884)",
        "프리미엄 콜라보 스와로브스키 피티드캡 · 블랙 · 현대Hmall",
        "2259936956", "피티드캡 (스와로브스키)", "뉴에라 (NEW ERA) × 산리오 헬로키티", "키티스와로피티드",
        ["뉴에라", "NEW ERA", "헬로키티", "스와로브스키", "피티드캡", "모자", "콜라보", "프리미엄"],
        "🧢", model="15211884", feature="스와로브스키 피티드캡 블랙",
    ),
    hmall(
        "kr-newera-kitty-swarovski-ball-cap-black",
        "뉴에라 × 산리오 헬로키티 스와로브스키 볼캡 블랙 (15211882)",
        "프리미엄 콜라보 스와로브스키 볼캡 · 블랙 · 현대Hmall",
        "2259937338", "볼캡 (스와로브스키)", "뉴에라 (NEW ERA) × 산리오 헬로키티", "키티스와로볼캡",
        ["뉴에라", "NEW ERA", "헬로키티", "스와로브스키", "볼캡", "모자", "콜라보", "프리미엄"],
        "🧢", model="15211882", feature="스와로브스키 볼캡 블랙",
    ),
    hmall(
        "kr-newera-kitty-fitted-cap-burnt-wood",
        "뉴에라 × 산리오 헬로키티 59FIFTY 피티드캡 번트 우드 (15211885)",
        "프리미엄 콜라보 59FIFTY 피티드캡 · 번트 우드 · 현대Hmall",
        "2260789600", "피티드캡 (59FIFTY)", "뉴에라 (NEW ERA) × 산리오 헬로키티", "키티번트캡",
        ["뉴에라", "NEW ERA", "헬로키티", "59FIFTY", "피티드캡", "모자", "콜라보", "프리미엄"],
        "🧢", model="15211885", feature="59FIFTY 피티드캡 번트 우드",
    ),
    hmall(
        "kr-newera-kitty-mesh-tee-pink",
        "뉴에라 × 산리오 헬로키티 메쉬 티셔츠 핑크 (15178365)",
        "프리미엄 콜라보 메쉬 티셔츠 · 핑크 · 현대Hmall",
        "2259936856", "티셔츠 (메쉬)", "뉴에라 (NEW ERA) × 산리오 헬로키티", "키티메쉬티",
        ["뉴에라", "NEW ERA", "헬로키티", "티셔츠", "메쉬", "핑크", "콜라보", "프리미엄", "의류"],
        "👕", model="15178365", feature="메쉬 티셔츠 핑크",
    ),
    hmall(
        "kr-newera-kitty-a-frame-trucker-cap-black",
        "뉴에라 × 산리오 헬로키티 A프레임 트러커 볼캡 블랙 (15211880)",
        "프리미엄 콜라보 A프레임 트러커 볼캡 · 블랙 · 현대Hmall",
        "2259937086", "트러커 볼캡 (A프레임)", "뉴에라 (NEW ERA) × 산리오 헬로키티", "키티트러커캡",
        ["뉴에라", "NEW ERA", "헬로키티", "트러커캡", "볼캡", "모자", "콜라보", "프리미엄"],
        "🧢", model="15211880", feature="A프레임 트러커 볼캡 블랙",
    ),
]

# ---------------- 크록스 (2)
CROCS = [
    hmall(
        "kr-crocs-hello-kitty-friends-pastel-classic-clog",
        "크록스 × 헬로키티 앤 프렌즈 파스텔 클래식 클로그 (212684-90H)",
        "프리미엄 콜라보 클로그 · 파스텔 멀티 · 현대Hmall",
        "2259909144", "클로그 (샌들)", "크록스 × 헬로키티 앤 프렌즈", "키티파스텔크록스",
        ["크록스", "헬로키티", "클로그", "샌들", "파스텔", "콜라보", "프리미엄", "신발"],
        "👟", model="212684-90H", feature="헬로키티 앤 프렌즈 파스텔 클래식 클로그 멀티",
    ),
    hmall(
        "kr-crocs-hello-kitty-scuff-clog",
        "크록스 × 헬로키티 앤 스커프 클로그 (214258-90H)",
        "프리미엄 콜라보 스커프 클로그 · 라일락 멀티 · 현대Hmall",
        "2259868301", "스커프 클로그 (슬라이드)", "크록스 × 헬로키티 앤 스커프", "키티스커프크록스",
        ["크록스", "헬로키티", "스커프", "클로그", "슬라이드", "콜라보", "프리미엄", "신발"],
        "👟", model="214258-90H", feature="헬로키티 앤 스커프 클로그 멀티",
    ),
]

# ---------------- JAPAN (3)
ATARIKUJI = base(
    id="jp-kitty-atarikuji-tweed-2027",
    date_label="2027년 1월 하순 발매 예정 · 일본",
    badge="일본 현지",
    category="글로벌",
    title="산리오 ハローキティ当りくじ (트위드 무늬) — 2027년 1월 하순 발매 예정",
    subtitle="2027.1 하순 발매 예정 · 1회 950.40엔(세금 포함) · 세븐일레븐·이토요카도 · 하즈레 없음",
    imageCredit="© 2027 SANRIO CO., LTD.",
    store="전국 세븐일레븐 · 이토요카도 (일본)",
    price="950.40엔 (1회)",
    icon="🎟️",
    link="https://www.sanrio.co.jp/news/goods/kt-atarikuji-yokoku-20260904/",
    link_label="산리오 공식 발매 예고 페이지",
    tags=["일본", "산리오", "헬로키티", "당첨쿠지", "아타리쿠지", "트위드", "세븐일레븐", "이토요카도"],
    sale_method="오프라인",
    sale_note="2027년 1월 하순 발매 예정 · 전국 세븐일레븐·이토요카도 (일부 점포 제외) · 확정일은 공식 후속 발표",
    channel_type="offline",
    dday={"type": "always"},
    price_table=[
        {"name": "ハローキティ当りくじ (트위드 무늬) 1회", "released": "2027.1 하순", "price": "950.40엔", "channel": "세븐일레븐·이토요카도"},
    ],
    channels=[
        {"label": "산리오 공식 발매 예고 페이지", "url": "https://www.sanrio.co.jp/news/goods/kt-atarikuji-yokoku-20260904/"},
    ],
    stock_guide={
        "app": "세븐일레븐 · 이토요카도 (일본)",
        "steps": [
            "2027년 1월 하순 발매 예정 (확정일은 공식 후속 발표)",
            "전국 세븐일레븐·이토요카도에서 판매 (취급하지 않는 점포 있음)",
            "1회 950.40엔(세금 포함) · 하즈레 없음",
        ],
        "tip": "발매일·취급 점포는 변경될 수 있습니다. 매장 문의는 삼가라는 공식 안내가 있습니다.",
    },
    specs=[
        ["발매 예정", "2027년 1월 하순"],
        ["판매처", "전국 세븐일레븐·이토요카도 (일부 매장 제외)"],
        ["가격", "1회 950.40엔 (세금 포함)"],
        ["경품", "바니티 포셰트 · 마스코트 · 미니 토트 · 파우치 · 리본 참 · 글라스 · 핸드타월 · 링 노트 · 라스트 스페셜상"],
        ["특징", "트위드 무늬 · 하즈레 없음"],
        ["기획·판매", "산리오 (サンリオ)"],
    ],
    note="2027-01-02 산리오 공식 발매 예고 페이지에서 확인했습니다. 2027년 1월 하순 발매 예정인 'ハローキティ当りくじ'로, 1회 950.40엔(세금 포함)입니다. 확정일은 아직 공식 발표되지 않았습니다.",
    content_type="global",
    role="bait",
    season_themes=["신년"],
    curation_themes=["선물·파티"],
    dm_keyword="키티아타리쿠지",
)

SEGA_CUSHION = base(
    id="jp-sega-kitty-instant-noodle-cushion-2027",
    date_label="2027.1.8 등장 · D-6",
    badge="일본 현지",
    category="글로벌",
    title="세가 프라이즈 헬로키티 PtZ 인스턴트면풍 쿠션 Kawaii YumYum MART",
    subtitle="2027.1.8부터 순차 등장 · 전 1종 · 약 36×46×12cm · 게임센터 경품",
    imageCredit="© 2026 SANRIO CO., LTD. APPROVAL NO. L670145 / © SEGA",
    store="전국 게임센터 · 온라인 크레인 (일본)",
    price="경품",
    icon="🍜",
    link="https://segaplaza.jp/prize/H120642/",
    link_label="세가 프라자 공식 상품 페이지",
    tags=["일본", "산리오", "헬로키티", "세가", "프라이즈", "쿠션", "라면", "KawaiiYumYumMART"],
    sale_method="게임센터 경품",
    sale_note="전국 게임센터 · 온라인 크레인 · 2027-01-08(금)부터 순차 등장",
    channel_type="offline",
    dday={"type": "upcoming", "from": "2027-01-08", "label": "등장"},
    price_table=[
        {"name": "ハローキティ [PtZ] インスタント麺風クッション Kawaii YumYum MART (전 1종)", "released": "1.8", "price": "경품", "channel": "게임센터"},
    ],
    channels=[
        {"label": "세가 프라자 공식 상품 페이지", "url": "https://segaplaza.jp/prize/H120642/"},
        {"label": "Kawaii YumYum MART 시리즈 페이지", "url": "https://segaplaza.jp/lp/sanrio-kawaii-mart/"},
    ],
    stock_guide={
        "app": "전국 게임센터 (일본)",
        "steps": [
            "2027-01-08(금)부터 전국 게임센터·온라인 크레인에 순차 등장",
            "전 1종 · 약 36×46×12cm 인스턴트면풍 쿠션",
            "Kawaii YumYum MART 시리즈의 헬로키티 프라이즈",
        ],
        "tip": "게임센터 경품으로 직접 구매는 불가합니다. 일본 현지 매장·온라인 크레인에서 확인하세요.",
    },
    specs=[
        ["등장", "2027.1.8(금)부터 순차"],
        ["라인업", "전 1종"],
        ["사이즈", "약 36×46×12cm"],
        ["가격", "경품 (게임센터)"],
        ["제조", "SEGA"],
        ["시리즈", "Kawaii YumYum MART"],
    ],
    note="2027-01-02 세가 프라자 공식 상품 페이지에서 확인했습니다. 'Kawaii YumYum MART' 시리즈의 인스턴트면풍 디자인 쿠션으로, 2027-01-08부터 전국 게임센터에 순차 등장하는 경품입니다.",
    content_type="global",
    role="bait",
    season_themes=["신년"],
    curation_themes=["패션·소품"],
    dm_keyword="키티라면쿠션",
)

BSP_DEVIL = base(
    id="jp-bsp-kitty-little-devil-figure-keychain-2027",
    date_label="2027.1.21 등장 · D-19",
    badge="일본 현지",
    category="글로벌",
    title="반프레스토 산리오캐릭터즈 着ぐるみフィギュアキーホルダー ~헬로키티 小悪魔ver.~",
    subtitle="2027.1.21부터 순차 등장 · 전 1종 · 약 11cm · PVC+플로키 피규어 키홀더 · 게임센터 경품",
    imageCredit="©BANDAI SPIRITS / BANDAI SPIRITS (バンプレスト)",
    store="전국 게임센터 · 온라인 크레인 (일본)",
    price="경품",
    icon="😈",
    link="https://bsp-prize.jp/item/2856343/",
    link_label="반프레스토 공식 상품 페이지",
    tags=["일본", "산리오", "헬로키티", "반프레스토", "프라이즈", "피규어", "키홀더", "소악마"],
    sale_method="게임센터 경품",
    sale_note="전국 게임센터 · 온라인 크레인 · 2027-01-21(목)부터 순차 등장",
    channel_type="offline",
    dday={"type": "upcoming", "from": "2027-01-21", "label": "등장"},
    price_table=[
        {"name": "サンリオキャラクターズ 着ぐるみフィギュアキーホルダー～ハローキティ小悪魔ver.～ (전 1종)", "released": "1.21", "price": "경품", "channel": "게임센터"},
    ],
    channels=[
        {"label": "반프레스토 공식 상품 페이지", "url": "https://bsp-prize.jp/item/2856343/"},
    ],
    stock_guide={
        "app": "전국 게임센터 (일본)",
        "steps": [
            "2027-01-21(목)부터 전국 게임센터·온라인 크레인에 순차 등장 (점포에 따라 시기 상이)",
            "전 1종 · 약 11cm · PVC와 플로키 하이브리드 피규어 키홀더",
            "고리에 달아 소지할 수 있는 키홀더 사양",
        ],
        "tip": "게임센터 경품으로 직접 구매는 불가합니다. 일본 현지 매장·온라인 크레인에서 확인하세요.",
    },
    specs=[
        ["등장", "2027.1.21(목)부터 순차"],
        ["라인업", "전 1종 (헬로키티 小悪魔ver.)"],
        ["사이즈", "약 11cm"],
        ["소재", "PVC · 플로키 (하이브리드)"],
        ["가격", "경품 (게임센터)"],
        ["제조", "BANDAI SPIRITS (バンプレスト)"],
    ],
    note="2027-01-02 반프레스토 공식 상품 페이지에서 확인했습니다. 헬로키티가 작은 뿔 달린 소악마 복장을 한 着ぐるみ(인형옷) 피규어 키홀더로, 2027-01-21부터 전국 게임센터에 순차 등장하는 경품입니다.",
    content_type="global",
    role="bait",
    season_themes=["신년"],
    curation_themes=["패션·소품"],
    dm_keyword="키티소악마키링",
)

NEW_ITEMS = SSG + LESPORTSAC + ATHE + ACCESSORY + SNOWPEAK + NEWERA + CROCS + [ATARIKUJI, SEGA_CUSHION, BSP_DEVIL]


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
    data["notice"] = "가격·재고·행사 기간은 2027-01-02 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("items", len(items))
    for it in NEW_ITEMS:
        print("  +", it["id"], "|", it["title"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
