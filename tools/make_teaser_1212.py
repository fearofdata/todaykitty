#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12/12 대기 편 → 티저 퍼널 버전(5장) 입력 JSON 생성.

인스타 카드에 전 품목·전 스펙을 쏟으면 todaykitty.kr 유입이 떨어지므로,
편마다 대표 3개(또는 핵심 3포인트)만 맛보기로 보여 주고 마지막 장에서 사이트로 넘긴다.

- 원본: insta-pack-2026-12-12.json (검수된 상품·가격·사진 그대로)
- 출력: insta-pack-2026-12-12-teaser.json  (render_cards.py --item-json 입력)

실행: python3 tools/make_teaser_1212.py
"""
from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "insta-pack-2026-12-12.json"
OUT = ROOT / "insta-pack-2026-12-12-teaser.json"

# 편별 티저 구성 — pick 은 원본 items 의 name 과 정확히 같아야 한다(검수된 데이터만 쓴다).
TEASER = {
    "pack-1212-weekend-new": {
        "pick": [
            "티머니 X 산리오 스테인드글라스 교통카드",
            "다이소 키티 파우치 3종",
            "세븐일레븐 키티 다이어리 2차",
        ],
        "title": "이번 주말 키티 신상, 먼저 3개만",
        "cover_title": "이번 주말\n키티 신상 3개만",
        "subtitle": "5,000원 교통카드 · 1,000원 파우치 · 다이어리 2차",
        "summary": "전체 4건 중 3건 먼저 · 나머지는 todaykitty.kr",
        "bundle_pill": "전체 4건 중 3건",
        "closing": {
            "title": "나머지 1건은\ntodaykitty.kr에",
            "page_lines": ["전체 4건 가격표·판매처 직링크", "재고·신상 한 번에 보기", "오늘 확인한 가격 기준"],
            "cta": "댓글에 [키티] 남기면 링크 DM",
        },
        "caption": (
            "이번 주말에 살 만한 키티 신상, 먼저 볼 3개만 골랐어요\n\n"
            "1. 티머니 X 산리오 스테인드글라스 교통카드 5종 · 5,000원 (GS25)\n"
            "2. 다이소 키티 파우치 3종 · 1,000~3,000원\n"
            "3. 세븐일레븐 키티 다이어리 2차 · 9,900원 (12.23 예정)\n\n"
            "가격은 12월 12일 확인 기준이고 판매처 사정에 따라 달라질 수 있어요.\n"
            "나머지 1건과 전 품목 가격표·판매처 직링크는 프로필 링크(todaykitty.kr)에 다 정리해 뒀습니다.\n\n"
            "댓글에 [키티] 남겨주시면 링크를 DM으로 보내드려요.\n\n"
            "#헬로키티 #산리오 #키티신상 #다이소 #GS25\n"
            "(대가성 고지: 본 게시물은 제휴 링크를 포함할 수 있습니다)"
        ),
    },
    "pack-1212-weekend-popup": {
        "pick": [
            "베리시 X 헬로키티 팝업 (성수)",
            "산리오 물음표 상점 (용산)",
            "방문 전 체크리스트",
        ],
        "title": "연말 키티 팝업 2곳, 갈 것만 골랐어요",
        "cover_title": "연말 키티 팝업 2곳\n갈 것만 골랐어요",
        "subtitle": "성수 베리시 · 용산 물음표 상점 + 방문 전 3체크",
        "summary": "팝업 2곳 + 방문 전 체크 3 · 12.12 확인",
        "bundle_pill": "팝업 2곳 + 체크 3",
        "closing": {
            "title": "지도·혜택은\ntodaykitty.kr에",
            "page_lines": ["팝업 2곳 위치·지도·운영시간", "베리시 콜라보 20종 가격", "사전예약·재고 링크까지"],
            "cta": "댓글에 [키티] 남기면 지도 DM",
        },
        "caption": (
            "연말 키티 팝업, 이번 주말 갈 2곳만 먼저 정리했어요\n\n"
            "1. 베리시 X 헬로키티 팝업 (성수)\n"
            "서울 성동구 연무장길 36 · 12.01~12.31 · 매일 11:00~22:00\n"
            "콜라보 20종을 직접 입어보고 살 수 있고, 예약 없이 현장 입장이에요.\n\n"
            "2. 산리오 물음표 상점 (용산)\n"
            "아이파크몰 용산점 리빙파크 6층 · 11.25~12.27\n"
            "금·토·일·공휴일은 네이버 사전예약과 현장 웨이팅을 함께 운영해요.\n\n"
            "방문 전 체크 3가지\n"
            "성수는 11시 오픈이라 12시 전에 들어가면 여유가 있어요\n"
            "용산은 사전예약 먼저, 못 잡으면 09:30 현장 접수\n"
            "품절 3종(파우치·코튼 파자마·타월 로브)은 매장 재고를 먼저 확인\n\n"
            "자세한 일정·지도·혜택·가격은 프로필 링크(todaykitty.kr)에 있어요.\n\n"
            "댓글에 [키티] 남겨주시면 지도 링크를 DM으로 보내드려요.\n\n"
            "#헬로키티 #산리오 #키티팝업 #성수팝업 #용산팝업\n"
            "(정보 안내: 본 게시물은 제휴 링크를 포함할 수 있습니다)"
        ),
    },
    "pack-1212-verish-underwear": {
        "pick": [
            "베리시 X 헬로키티 트라이앵글 브라렛",
            "베리시 X 헬로키티 로고 푸시업 브라 차콜",
            "베리시 X 헬로키티 보이쇼츠",
        ],
        "title": "베리시 키티 언더웨어, 이 3개만 먼저",
        "cover_title": "키티 입는 속옷\n이 3개만 먼저",
        "subtitle": "브라렛 42,900원 · 푸시업 · 보이쇼츠 19,900원",
        "summary": "전체 5종 중 3종 먼저 · KREAM 정가",
        "bundle_pill": "전체 5종 중 3종",
        "closing": {
            "title": "나머지 2종은\ntodaykitty.kr에",
            "page_lines": ["전체 5종 가격·사이즈·재고", "베리시 콜라보 20종 한 번에", "성수 팝업 위치·혜택"],
            "cta": "댓글에 [키티] 남기면 링크 DM",
        },
        "caption": (
            "베리시 X 헬로키티 언더웨어, 먼저 볼 3개만 골랐어요\n\n"
            "1. 트라이앵글 브라렛 · 42,900원\n"
            "레이스 트리밍 + 잔잔한 키티 패턴, 핑크·그레이 2색\n\n"
            "2. 로고 푸시업 브라 · 42,900원 (차콜)\n"
            "프론트에 키티 로고, 볼륨 패드 내장\n\n"
            "3. 보이쇼츠 · 각 19,900원 (핑크·그레이)\n"
            "하트·키티 패턴, 잠옷 대용으로 한 사이즈 크게 사는 편\n\n"
            "가격은 12월 12일 기준 KREAM 정가이고, 11월 27일 선발매 때의 10% 할인은 끝났어요.\n"
            "나머지 2종(참 브라렛 SET·브리프팬티)과 사이즈별 재고는 프로필 링크(todaykitty.kr)에 정리해 뒀습니다.\n\n"
            "댓글에 [키티] 남겨주시면 상품 링크를 DM으로 보내드려요.\n\n"
            "#헬로키티 #산리오 #베리시 #키티언더웨어 #콜라보\n"
            "(정보 안내: 본 게시물은 제휴 링크를 포함할 수 있습니다)"
        ),
    },
    "pack-1212-verish-loungewear": {
        "pick": [
            "베리시 X 헬로키티 슬립 그레이",
            "베리시 X 헬로키티 포인텔 릴렉스드 라운지웨어 세트 차콜",
            "베리시 X 헬로키티 코튼 파자마 세트",
        ],
        "title": "베리시 키티 파자마, 이 3개만 먼저",
        "cover_title": "키티 파자마\n이 3개만 먼저",
        "subtitle": "슬립 64,000원 · 라운지웨어 세트 · 코튼 파자마",
        "summary": "전체 6종 중 3종 먼저 · KREAM 정가",
        "bundle_pill": "전체 6종 중 3종",
        "closing": {
            "title": "나머지 3종은\ntodaykitty.kr에",
            "page_lines": ["전체 6종 가격·사이즈·재고", "품절·입고 한눈에", "성수 팝업 위치·혜택"],
            "cta": "댓글에 [키티] 남기면 링크 DM",
        },
        "caption": (
            "베리시 X 헬로키티 파자마·라운지웨어, 먼저 볼 3개만 골랐어요\n\n"
            "1. 슬립 그레이 · 64,000원\n"
            "면 소재, 리뷰에 촉감이 부드럽고 편하다는 평이 많아요\n\n"
            "2. 포인텔 릴렉스드 라운지웨어 세트 · 118,000원\n"
            "키티 전판 패턴 팬츠 + 프린트 상의 + 스크런치\n\n"
            "3. 코튼 파자마 세트 · 각 128,000원 (차콜·핑크)\n"
            "핑크 파이핑 + 가슴 포켓 키티 자수, 이번 라인 최고가\n\n"
            "가격은 KREAM 정가 기준이에요. 12월 12일 기준 라운지웨어 세트·코튼 파자마·타월 로브는 품절이라\n"
            "성수 팝업(12.31까지) 매장 재고를 같이 확인하는 게 좋습니다.\n"
            "나머지 3종(가디건 세트·브라탑 세트·타월 로브)과 사이즈별 재고는 프로필 링크(todaykitty.kr)에 있어요.\n\n"
            "댓글에 [키티] 남겨주시면 상품 링크를 DM으로 보내드려요.\n\n"
            "#헬로키티 #산리오 #베리시 #키티파자마 #라운지웨어\n"
            "(정보 안내: 본 게시물은 제휴 링크를 포함할 수 있습니다)"
        ),
    },
    "pack-1212-japan-new": {
        "pick": [
            "메조피아노 X 산리오캐릭터즈 2차",
            "CASETiFY X 헬로키티 Y2K",
            "유니클로 UT X 헬로키티 리본",
        ],
        "title": "일본 키티 12월 신상, 먼저 3개",
        "cover_title": "일본 키티\n12월 신상 3개",
        "subtitle": "메조피아노 · 케이스티파이 Y2K · 유니클로 1,990엔",
        "summary": "전체 5선 중 3선 먼저 · 세금 포함 엔화",
        "bundle_pill": "전체 5선 중 3선",
        "closing": {
            "title": "나머지 2선은\ntodaykitty.kr에",
            "page_lines": ["전체 5선 엔화 가격·발매일", "구매대행 수수료 비교", "예약·판매처 링크까지"],
            "cta": "댓글에 [키티] 남기면 링크 DM",
        },
        "caption": (
            "일본에서 12월에 나온 키티 신상, 먼저 볼 3개만 골랐어요\n\n"
            "1. 메조피아노 X 산리오캐릭터즈 2차 (12.10)\n"
            "마스코트홀더 3,696엔 · 토트백 2,970엔 · 키홀더·플랫파우치 1,793엔\n\n"
            "2. CASETiFY X 헬로키티 Y2K (12.08 세계 동시 발매)\n"
            "케이스 6,380~15,180엔 · 3D 리본 마그세이프 그립 스탠드가 대표작\n\n"
            "3. 유니클로 UT X 헬로키티 리본 (12.07)\n"
            "박시핏 그래픽 티셔츠 4종 각 1,990엔 (XS~3XL)\n\n"
            "가격은 세금 포함 엔화이고 일본 현지 판매 기준이에요. 구매대행을 쓰면 수수료와 배송비가 더해집니다.\n"
            "나머지 2선(오자가 레더·어반소피스티케이션)은 프로필 링크(todaykitty.kr)에 정리해 뒀습니다.\n\n"
            "댓글에 [키티] 남겨주시면 링크를 DM으로 보내드려요.\n\n"
            "#헬로키티 #산리오 #일본신상 #키티굿즈 #해외구매\n"
            "(정보 안내: 본 게시물은 제휴 링크를 포함할 수 있습니다)"
        ),
    },
}

# 팝업 편 체크리스트는 '핵심 3포인트'만 남기고 나머지는 사이트로 넘긴다.
BULLET_KEEP = {"방문 전 체크리스트": 3}


def main():
    pack = json.loads(SRC.read_text(encoding="utf-8"))
    pieces = {p["id"]: p for p in pack["pieces"]}
    out = []
    for pid, conf in TEASER.items():
        base = json.loads(json.dumps(pieces[pid]))  # 원본 보존
        by_name = {it.get("name"): it for it in base.get("items", [])}
        missing = [n for n in conf["pick"] if n not in by_name]
        if missing:
            raise SystemExit("[x] %s: 원본에 없는 상품 %s" % (pid, missing))
        picks = []
        for name in conf["pick"]:
            item = by_name[name]
            keep = BULLET_KEEP.get(name)
            if keep and item.get("bullets"):
                item["bullets"] = item["bullets"][:keep]
            picks.append(item)
        base["items"] = picks
        base["teaser"] = True
        base["title"] = conf["title"]
        base["cover_title"] = conf["cover_title"]
        base["subtitle"] = conf["subtitle"]
        base["summary"] = conf["summary"]
        base["bundle_pill"] = conf["bundle_pill"]
        base["closing"] = conf["closing"]
        base["caption"] = conf["caption"]
        out.append(base)

    doc = {
        "date": pack.get("date", "2026-12-12"),
        "handle": pack.get("handle", "@todaykitty.kr"),
        "hub": pack.get("hub", "https://todaykitty.kr"),
        "note": "티저 퍼널판 — 편당 5장(표지 1 + 맛보기 3 + todaykitty.kr 랩업 1). 원본 상품·가격·사진은 insta-pack-2026-12-12.json 그대로.",
        "pieces": out,
    }
    OUT.write_text(json.dumps(doc, ensure_ascii=False, indent=2), encoding="utf-8")
    for p in out:
        print("%-30s slides=%d items=%d caption=%d자" % (p["id"], len(p["items"]) + 2, len(p["items"]), len(p["caption"])))
    print("출력:", OUT)


if __name__ == "__main__":
    main()
