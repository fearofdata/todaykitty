#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-30 10:05 '타 채널 일일 소싱' — 신규 9건 등록.

원칙: **실시간 가격 확인·가격 기입 없이 검증된 상품 링크만 반영**.
- 국내(현대Hmall 쥬얼리)는 가격을 '판매처 확인'으로 둔다.
- 일본 공식 발표·보도 2건은 공식 표시가(세금 포함 엔화)만 옮긴다.

일본 신상 (2)
1) jp-clayge-kitty-cleansing-balm-2027 — CLAYGE(クレージュ) × 헬로키티 클렌징 밤 2종 + 한정 프래그런스 'リボンブーケの香り' (2027-01-08 발매)
2) jp-birthday-sanrio-silicone-tableware-2027 — 버스데이(バースデイ) × 산리오 캐릭터즈 유아 실리콘 식기 4종 (2027-01-01 매장 / 1-6 12:00 온라인)

프리미엄 쥬얼리 (7) — 현대Hmall 산리오 헬로키티주얼리
3) kr-jewelry-heart-silver-ring-earrings-hlse295p-kitty — 하트컬렉션 원터치 링귀걸이 HLSE295-P (2249965200)
4) kr-jewelry-ribbon-silver-earrings-hlse329p-kitty — 리본컬렉션 실버 귀걸이 HLSE329P (2249965212)
5) kr-jewelry-newheart-silver-heart-earrings-hlse365-kitty — 뉴하트컬렉션 실버 하트 귀걸이 HLSE365 (2249965166)
6) kr-jewelry-14k-gold-petite-ring-earrings-hlge401-kitty — 14K골드 쁘띠 원터치 귀걸이 HLGE401 (2250637707)
7) kr-jewelry-flower-earrings-hlse305p-kitty — 플라워컬렉션 귀걸이 HLSE305-P (2249965097)
8) kr-jewelry-gemstone-silver-white-shell-necklace-hlsn413pw-kitty — 원석컬렉션 실버 화이트자개 목걸이 HLSN413PW (2249966022)
9) kr-jewelry-gemstone-silver-white-shell-earrings-hlse413pw-kitty — 원석컬렉션 실버 화이트자개 귀걸이 HLSE413PW (2249965419)

    python3 tools/apply_1230_sourcing.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
DATE = "2026-12-30"
IMG_VER = "2026123001"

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


# ---------------------------------------------------------------- 1. CLAYGE
CLAYGE = jp_item(
    id="jp-clayge-kitty-cleansing-balm-2027",
    date_label="2027.1.8 발매 · D-9",
    title="CLAYGE(クレージュ) × 헬로키티 클렌징 밤 2종 (모이스처라이징·포어스무딩 블랙) + 리본 부케 프래그런스",
    subtitle="2027.1.8 발매 · クレージュ 헬로키티 한정 디자인 · 95g 각 1,760엔 · 한정 프래그런스 'リボンブーケの香り'",
    imageCredit="© 2026 SANRIO CO., LTD. / 株式会社多田 (CLAYGE)",
    store="전국 버라이어티숍·드러그스토어 · CLAYGE 공식 웹스토어 (일본)",
    price="각 1,760엔 (세금 포함)",
    icon="🫧",
    link="https://prtimes.com/main/html/rd/p/000000084.000026461.html",
    link_label="PR TIMES (12.29)",
    tags=["일본", "산리오", "헬로키티", "CLAYGE", "クレージュ", "클렌징밤", "스킨케어", "화장품", "한정", "콜라보"],
    sale_method="온·오프라인",
    sale_note="2027-01-08(금) 발매 · 전국 버라이어티숍·드러그스토어(점포별 진열일 상이) · 공식 웹스토어 병행 · 95g 각 1,760엔 · 수량 한정",
    channel_type="both",
    dday={"type": "upcoming", "from": "2027-01-08", "label": "발매"},
    price_table=[
        {"name": "クレージュ モイスチャライジング クレンジングバーム ハローキティ 限定デザイン (95g)", "released": "2027.1.8", "price": "1,760엔", "channel": "버라이어티숍·드러그스토어"},
        {"name": "クレージュ ポアスムージング クレンジングバーム ブラック ハローキティ 限定デザイン (95g)", "released": "2027.1.8", "price": "1,760엔", "channel": "버라이어티숍·드러그스토어"},
    ],
    channels=[
        {"label": "PR TIMES (2026.12.29)", "url": "https://prtimes.com/main/html/rd/p/000000084.000026461.html"},
        {"label": "CLAYGE 공식 특설 페이지", "url": "https://clayge.com/topics/hellokitty2027/"},
        {"label": "CLAYGE 공식 웹스토어", "url": "https://betopstore.com/c/brand/clayge/ckc/cleansingbalm-hellokitty"},
        {"label": "kawaiiナビ (12.29)", "url": "https://kawaii.navilly.com/info/clayge-hellokitty-cleansing-balm-20270108/"},
    ],
    stock_guide={
        "app": "전국 버라이어티숍·드러그스토어 · CLAYGE 공식 웹스토어 (일본)",
        "steps": [
            "2027-01-08(금)부터 전국 버라이어티숍·드러그스토어에서 판매 (점포별 진열일은 다를 수 있음)",
            "공식 웹스토어(betopstore)에서도 취급 여부를 안내",
            "라인업: 모이스처라이징 クレンジングバーム(핑크) · ポアスムージング クレンジングバーム ブラック 각 95g 1,760엔",
        ],
        "tip": "수량 한정이라 조기 소진될 수 있습니다. 발매 점포는 CLAYGE 공식 사이트 안내에서 확인하세요.",
    },
    specs=[
        ["발매", "2027-01-08(금)"],
        ["브랜드", "CLAYGE (クレージュ · 株式会社多田) × 산리오 헬로키티"],
        ["라인업", "클렌징 밤 2종 — モイスチャライジング / ポアスムージング ブラック"],
        ["용량", "각 95g"],
        ["가격", "각 1,760엔 (세금 포함)"],
        ["한정", "수량 한정 · 한정 디자인 + 한정 프래그런스 'リボンブーケの香り'"],
        ["판매처", "전국 버라이어티숍·드러그스토어 · CLAYGE 공식 웹스토어"],
    ],
    note="2026-12-29 PR TIMES·CLAYGE 공식 페이지에서 확인했습니다. 쿠레쥬의 클렌징 밤 'モイスチャライジング'과 'ポアスムージング クレンジングバーム ブラック'이 헬로키티 한정 디자인으로 나옵니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    curation_themes=["뷰티·스킨케어"],
    dm_keyword="키티클레이지",
)

# ---------------------------------------------------------------- 2. BIRTHDAY
BIRTHDAY = jp_item(
    id="jp-birthday-sanrio-silicone-tableware-2027",
    date_label="2027.1.1 매장 발매 · D-2",
    title="버스데이(バースデイ) × 산리오 캐릭터즈 유아 실리콘 식기 4종 (헬로키티·포무포무푸린·시나모롤)",
    subtitle="2027.1.1 각 매장 초매출~ · 온라인 1.6 12:00~ · 실리콘 플레이트·3WAY 머그·스푼&포크·볼 4종 × 3캐릭터 · 979~1,639엔",
    imageCredit="© 2026 SANRIO CO., LTD. APPROVAL NO. L674104 / バースデイ",
    store="버스데이 각 매장 · 버스데이 온라인스토어 (일본)",
    price="979~1,639엔 (세금 포함)",
    icon="🍽️",
    link="https://nijimen.kusuguru.co.jp/articles/693404",
    link_label="にじめん (12.28)",
    tags=["일본", "산리오", "헬로키티", "バースデイ", "버스데이", "실리콘식기", "유아식기", "초매출", "신년", "키즈"],
    sale_method="온·오프라인",
    sale_note="2027-01-01(금·공휴일) 각 매장 초매출~ · 버스데이 온라인스토어 2027-01-06(수) 12:00~ · 초매출 전단 게재 상품(대상 외 매장 있음)",
    channel_type="both",
    dday={"type": "upcoming", "from": "2027-01-01", "label": "매장 발매"},
    price_table=[
        {"name": "シリコーンプレート (헬로키티 851-0683)", "released": "2027.1.1", "price": "1,639엔", "channel": "버스데이"},
        {"name": "3WAYシリコーンマグ (헬로키티 869-0052)", "released": "2027.1.1", "price": "1,529엔", "channel": "버스데이"},
        {"name": "スプーン＆フォーク (헬로키티 851-0707)", "released": "2027.1.1", "price": "979엔", "channel": "버스데이"},
        {"name": "シリコーンボウル (헬로키티 851-0667)", "released": "2027.1.1", "price": "1,089엔", "channel": "버스데이"},
    ],
    channels=[
        {"label": "にじめん (2026.12.28)", "url": "https://nijimen.kusuguru.co.jp/articles/693404"},
        {"label": "kawaiiナビ (12.28)", "url": "https://kawaii.navilly.com/info/birthday-sanrio-silicone-tableware-202701/"},
    ],
    stock_guide={
        "app": "버스데이 각 매장 · 버스데이 온라인스토어 (일본)",
        "steps": [
            "2027-01-01(금·공휴일) 각 매장 초매출부터 판매 (초매출 전단 게재 상품 · 대상 외 매장 있음)",
            "버스데이 온라인스토어는 2027-01-06(수) 12:00부터 판매",
            "헬로키티·포무포무푸린·시나모롤 3캐릭터 · 플레이트·3WAY 머그·스푼&포크·볼 4종",
        ],
        "tip": "방문 전 버스데이 공식 초매출 전단에서 대상 매장을 확인하세요.",
    },
    specs=[
        ["발매", "2027-01-01(금·공휴일) 매장 · 2027-01-06(수) 12:00 온라인"],
        ["브랜드", "버스데이 (バースデイ · しまむらグループ) × 산리오 캐릭터즈"],
        ["라인업", "シリコーンプレート 1,639엔 · 3WAYシリコーンマグ 1,529엔 · スプーン＆フォーク 979엔 · シリコーンボウル 1,089엔"],
        ["캐릭터", "헬로키티 · 포무포무푸린 · 시나모롤 (3캐릭터)"],
        ["헬로키티 품번", "플레이트 851-0683 · 3WAY 머그 869-0052 · 스푼&포크 851-0707 · 볼 851-0667"],
        ["가격", "979~1,639엔 (세금 포함)"],
        ["판매처", "버스데이 각 매장 · 버스데이 온라인스토어"],
    ],
    note="2026-12-28 にじめん·kawaiiナビ 보도에서 확인했습니다. 버스데이의 신년 초매출 상품으로 나오는 유아용 실리콘 식기 4종이며, 헬로키티 디자인이 포함됩니다. 가격은 공식 표시가(세금 포함 엔화)입니다.",
    curation_themes=["홈리빙·자취방"],
    dm_keyword="키티버스데이",
)


# ---------------------------------------------------------------- JEWELRY (7)
def jewelry(id_, title, subtitle, link, code, kind, material, size, dm, note, tags,
            extra_specs=None, icon="💍", country="중국"):
    specs = [
        ["종류", kind],
        ["브랜드", "산리오 헬로키티주얼리 (제조·판매 쥬얼밸리)"],
        ["소재", material],
    ]
    if size:
        specs.append(["치수", size])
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
        "date_label": "상시 판매 · 12.30 확인",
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


HLSE295P = jewelry(
    "kr-jewelry-heart-silver-ring-earrings-hlse295p-kitty",
    "산리오 헬로키티주얼리 하트컬렉션 원터치 링귀걸이 HLSE295-P",
    "프리미엄 실버 원터치 링 귀걸이 · 메인 3.9×14mm · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965200",
    "HLSE295-P", "귀걸이 (원터치 링귀걸이)", "실버", "메인 3.9×14mm", "키티295링귀걸이",
    "2026-12-30 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 하트컬렉션 원터치 링귀걸이 HLSE295-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "귀걸이", "링귀걸이", "원터치귀걸이", "하트", "실버", "프리미엄", "쥬얼리"],
    [["특징", "하트컬렉션 원터치 링귀걸이"]],
)
HLSE329P = jewelry(
    "kr-jewelry-ribbon-silver-earrings-hlse329p-kitty",
    "산리오 헬로키티주얼리 리본컬렉션 실버 귀걸이 HLSE329P",
    "프리미엄 리본컬렉션 실버 귀걸이 · 메인 12.1×7.3mm · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965212",
    "HLSE329P", "귀걸이", "실버", "메인 12.1×7.3mm", "키티329귀걸이",
    "2026-12-30 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 리본컬렉션 실버 귀걸이 HLSE329P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "귀걸이", "리본", "실버", "프리미엄", "쥬얼리"],
    [["특징", "리본컬렉션 실버 귀걸이"]],
)
HLSE365 = jewelry(
    "kr-jewelry-newheart-silver-heart-earrings-hlse365-kitty",
    "산리오 헬로키티주얼리 뉴하트컬렉션 실버 하트 귀걸이 HLSE365",
    "프리미엄 뉴하트컬렉션 실버 하트 귀걸이 · 메인 9.3×10.9mm · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965166",
    "HLSE365", "귀걸이", "실버", "메인 9.3×10.9mm", "키티365하트귀걸이",
    "2026-12-30 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 뉴하트컬렉션 실버 하트 귀걸이 HLSE365입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "귀걸이", "뉴하트", "하트", "실버", "프리미엄", "쥬얼리"],
    [["특징", "뉴하트컬렉션 실버 하트 귀걸이"]],
)
HLGE401 = jewelry(
    "kr-jewelry-14k-gold-petite-ring-earrings-hlge401-kitty",
    "산리오 헬로키티주얼리 14K골드 쁘띠 원터치 귀걸이 HLGE401",
    "프리미엄 14K 핑크골드 원터치 귀걸이 · 약 1.6g · 메인 4.4×10.2mm · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2250637707",
    "HLGE401", "귀걸이 (원터치)", "14K 핑크골드 · C.Z", "메인 4.4×10.2mm / 약 1.6g", "키티401귀걸이",
    "2026-12-30 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 14K 골드 쁘띠 원터치 귀걸이 HLGE401입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "귀걸이", "원터치귀걸이", "14K골드", "쁘띠", "프리미엄", "쥬얼리"],
    [["특징", "14K 핑크골드 쁘띠 원터치 귀걸이 · C.Z"]],
    country="대한민국",
)
HLSE305P = jewelry(
    "kr-jewelry-flower-earrings-hlse305p-kitty",
    "산리오 헬로키티주얼리 플라워컬렉션 귀걸이 HLSE305-P",
    "프리미엄 플라워컬렉션 귀걸이 · 메인 6.1×11mm · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965097",
    "HLSE305-P", "귀걸이", "실버", "메인 6.1×11mm", "키티305귀걸이",
    "2026-12-30 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 플라워컬렉션 귀걸이 HLSE305-P입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "귀걸이", "플라워", "실버", "프리미엄", "쥬얼리"],
    [["특징", "플라워컬렉션 귀걸이"]],
)
HLSN413PW = jewelry(
    "kr-jewelry-gemstone-silver-white-shell-necklace-hlsn413pw-kitty",
    "산리오 헬로키티주얼리 원석컬렉션 실버 화이트자개 목걸이 HLSN413PW",
    "프리미엄 원석컬렉션 실버 화이트자개 목걸이 · 키티 10.9×9.4mm · 총장 42cm · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249966022",
    "HLSN413PW", "목걸이", "925 실버(핑크특수도금) · 화이트자개", "키티 10.9×9.4mm · 총장 42cm", "키티413목걸이",
    "2026-12-30 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 원석컬렉션 실버 화이트자개 목걸이 HLSN413PW입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "목걸이", "원석", "화이트자개", "자개", "실버", "프리미엄", "쥬얼리"],
    [["특징", "원석컬렉션 실버 화이트자개 목걸이"]],
)
HLSE413PW = jewelry(
    "kr-jewelry-gemstone-silver-white-shell-earrings-hlse413pw-kitty",
    "산리오 헬로키티주얼리 원석컬렉션 실버 화이트자개 귀걸이 HLSE413PW",
    "프리미엄 원석컬렉션 실버 화이트자개 귀걸이 · 메인 10.9×9.4mm · 현대Hmall·신세계몰",
    "https://www.hmall.com/md/pda/itemPtc?slitmCd=2249965419",
    "HLSE413PW", "귀걸이", "925 실버 · 화이트자개", "메인 10.9×9.4mm", "키티413귀걸이",
    "2026-12-30 현대Hmall 모바일 상품 페이지에서 확인했습니다. 산리오 헬로키티주얼리 원석컬렉션 실버 화이트자개 귀걸이 HLSE413PW입니다. 가격·할인은 실시간 확인 원칙에 따라 기재하지 않습니다.",
    ["산리오", "헬로키티주얼리", "귀걸이", "원석", "화이트자개", "자개", "실버", "프리미엄", "쥬얼리"],
    [["특징", "원석컬렉션 실버 화이트자개 귀걸이"]],
)

NEW_ITEMS = [CLAYGE, BIRTHDAY, HLSE295P, HLSE329P, HLSE365, HLGE401, HLSE305P, HLSN413PW, HLSE413PW]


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
    data["notice"] = "가격·재고·행사 기간은 2026-12-30 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("items", len(items))
    for it in NEW_ITEMS:
        print("  +", it["id"], "|", it["title"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
