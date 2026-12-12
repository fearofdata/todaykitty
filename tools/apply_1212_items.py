#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""insta-pack-2026-12-12.json 에 1상품1장용 items/closing 구성을 채워 넣는다."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-12.json"

data = json.loads(PACK.read_text(encoding="utf-8"))
pieces = {p["id"]: p for p in data["pieces"]}

pieces["pack-1212-weekend-new"].update({
    "cover_title": "이번 주말\n키티 신상 4건",
    "count_unit": "건",
    "summary": "총 4건 · 1,000원부터 11,900원까지 · 12.12 확인",
    "items": [
        {"name": "티머니 X 산리오 스테인드글라스 교통카드", "chip": "티머니 카드",
         "price": "5,000원", "store": "GS25",
         "meta": "11.30 판매 시작 · 전국 GS25",
         "desc": ["헬로키티·쿠로미·시나모롤·폼폼푸린·포차코 5종", "카드 뒷면엔 캐릭터 실루엣까지"],
         "image": "assets/items/gs25-tmoney-sanrio-card.jpg", "fit": "contain"},
        {"name": "켄트로얄 X 헬로키티 구강케어", "chip": "켄트로얄 구강케어",
         "price": "11,900원~", "store": "29CM",
         "meta": "11.21 선런칭 · 29CM 단독",
         "desc": ["치약·칫솔·가글까지 구강케어 라인", "선물하기 좋은 패키지 디자인"],
         "image": "assets/items/cm29-kentroyal-oral-care.jpg", "fit": "cover"},
        {"name": "다이소 키티 파우치 3종", "chip": "다이소 파우치",
         "price": "1,000~3,000원", "store": "다이소",
         "meta": "상시 판매 · 품번 1035681",
         "desc": ["얼굴 봉제·투명 납작·하트 퀼팅 3종", "1,000원대라 매장 방문이 낫습니다"],
         "image": "assets/items/daiso-kitty-face-pouch.jpg", "fit": "cover"},
        {"name": "세븐일레븐 키티 다이어리 2차", "chip": "세븐 다이어리",
         "price": "9,900원", "store": "세븐일레븐",
         "meta": "12.23 재입고 예정",
         "desc": ["1차 완판 뒤 풀리는 2차 물량", "오픈 당일 앱 재고찾기로 확인"],
         "image": "assets/items/fandom-seven-diary-restock.jpg", "fit": "cover"},
    ],
    "closing": {
        "title": "오늘 4건,\n한눈에 정리",
        "page_lines": ["전 판매처 가격 비교", "상시 베스트·신상 모아보기", "오늘 확인한 재고·가격 기준"],
        "cta": "댓글에 [키티] 남기면 링크 DM",
    },
})
pieces["pack-1212-weekend-new"]["price_table"] = [
    {"name": "티머니 X 산리오 교통카드 5종", "released": "11.30", "price": "5,000원", "channel": "GS25"},
    {"name": "켄트로얄 X 헬로키티 구강케어", "released": "11.21", "price": "11,900원~", "channel": "29CM"},
    {"name": "다이소 키티 파우치 3종", "released": "상시", "price": "1,000~3,000원", "channel": "다이소"},
    {"name": "세븐일레븐 키티 다이어리 2차", "released": "12.23", "price": "9,900원", "channel": "세븐일레븐"},
]
pieces["pack-1212-weekend-new"]["caption"] = (
    "이번 주말에 살 만한 키티 신상 4건\n\n"
    "1. 티머니 X 산리오 교통카드 5종 · 5,000원 (GS25)\n"
    "2. 켄트로얄 X 헬로키티 구강케어 · 11,900원부터 (29CM 단독)\n"
    "3. 다이소 키티 파우치 3종 · 1,000~3,000원\n"
    "4. 세븐일레븐 키티 다이어리 2차 · 9,900원 (12.23)\n\n"
    "가격은 12월 12일 확인 기준이고 판매처 사정에 따라 달라질 수 있어요.\n"
    "카드 한 장에 상품 하나씩, 사진과 가격 붙여서 정리했습니다.\n\n"
    "댓글에 [키티] 남겨주시면 판매처 링크를 DM으로 보내드려요.\n"
    "프로필 링크: todaykitty.kr\n\n"
    "#헬로키티 #산리오 #키티신상 #다이소 #GS25\n"
    "(대가성 고지: 본 게시물은 제휴 링크를 포함할 수 있습니다)"
)

pieces["pack-1212-weekend-popup"].update({
    "cover_title": "이번 주말\n키티 팝업 2곳",
    "count_unit": "곳",
    "summary": "총 2곳 · 성수 12.31까지 · 용산 12.27까지",
    "items": [
        {"name": "베리시 X 헬로키티 팝업", "chip": "성수 베리시",
         "price": "12.01~12.31", "store": "베리시 성수",
         "meta": "연무장길 36 · 매일 11:00~22:00",
         "desc": ["키티 패턴 언더웨어·슬립웨어·수영복", "예약 없이 현장 입장"],
         "image": "assets/items/popup-verish-hello-kitty.jpg", "fit": "contain"},
        {"name": "산리오캐릭터즈 물음표 상점", "chip": "용산 물음표 상점",
         "price": "11.25~12.27", "store": "용산 아이파크몰 6층",
         "meta": "일~목 10:30~20:30 · 금·토 21:00까지",
         "desc": ["크리스마스 한정 굿즈·스티커 19종", "주말·공휴일은 네이버 사전예약"],
         "image": "assets/items/popup-sanrio-question-shop.jpg", "fit": "contain"},
    ],
    "closing": {
        "title": "오늘 2곳,\n한눈에 정리",
        "page_lines": ["팝업·전시 일정 한 번에", "위치·예약 방법 정리", "가는 길 지도 링크까지"],
        "cta": "댓글에 [키티] 남기면 지도 DM",
    },
})

pieces["pack-1212-starbucks-rush"].update({
    "cover_title": "10분 컷\n키티 컵",
    "count_unit": "건",
    "summary": "1건 · 오픈 10분 완판 · 팬 커뮤니티 정리",
    "items": [
        {"name": "헬로키티 리유저블컵 증정", "chip": "리유저블컵",
         "price": "10분 컷", "store": "스타벅스",
         "meta": "12.05 화제 · 공식 정보 아님",
         "desc": ["지정 음료 그란데 구매 시 증정", "오픈 10분 만에 소진 · 대리 줄서기까지"],
         "image": "assets/items/fandom-starbucks-openrun-guide.jpg", "fit": "contain"},
    ],
    "closing": {
        "title": "오늘 1건,\n한눈에 정리",
        "page_lines": ["전 판매처 가격 비교", "다음 차수 소식 모아보기", "재입고 알림은 앱 공지 기준"],
        "cta": "댓글에 [키티] 남기면 DM",
    },
})

pieces["pack-1212-japan-new"].update({
    "cover_title": "일본 키티\n신상 2건",
    "count_unit": "건",
    "summary": "2건 · 12.10 발매·예약 · 세금 포함 엔화",
    "items": [
        {"name": "메조피아노 X 산리오캐릭터즈 2차", "chip": "메조피아노",
         "price": "3,696엔~", "store": "산리오 온라인숍",
         "meta": "12.10 10:00 발매 · 세금 포함",
         "desc": ["마스코트홀더 3,696엔 · 토트백 2,970엔", "산리오 온라인숍 10시 오픈"],
         "image": "assets/items/global-mezzo-piano-sanrio.jpg", "fit": "cover"},
        {"name": "OJAGA DESIGN X 헬로키티 레더 24종", "chip": "오자가 레더",
         "price": "4,950엔~", "store": "히키다시",
         "meta": "12.10 예약 · 2027년 2월 발송",
         "desc": ["키캡 4,950엔 · 백참 5,500엔 · 카드케이스 13,200엔", "도쿄 다치카와 공방 수제 소가죽"],
         "image": "assets/items/global-ojaga-leather.jpg", "fit": "cover"},
    ],
    "closing": {
        "title": "오늘 2건,\n한눈에 정리",
        "page_lines": ["일본 발매·예약 일정", "구매대행 수수료까지 비교", "엔화 가격은 세금 포함"],
        "cta": "댓글에 [키티] 남기면 링크 DM",
    },
})

PACK.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("updated", PACK)
for pid, p in pieces.items():
    print(pid, "items", len(p.get("items") or []), "slides", (len(p.get("items") or []) + 2))
