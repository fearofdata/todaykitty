#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-21 01:00 회차 — '오늘 뜬 소식' 1건 추가 (하루 1~2건 상한 안).

2026-12-21-toptoy-lotteworld — 글로벌 아트토이 브랜드 탑토이(TOP TOY)가
2026-12-18(금)부터 2027-01-03(일)까지 롯데월드몰 1층 아트리움에서 국내 첫 공식
팝업스토어를 연다. 시장경제신문 현장 르포(2026-12-20 입력)에 적힌 사실만 쓴다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / "archive.json"

NEW_ITEMS = [
    {
        "id": "2026-12-21-toptoy-lotteworld",
        "date": "2026-12-21",
        "date_label": "2026.12.21",
        "category": "collab",
        "title": "하루 6,000명이 찾은 탑토이, 24일 산리오 신상 5종을 푼다",
        "summary": "글로벌 아트토이 브랜드 탑토이가 12월 18일 롯데월드몰 1층에 국내 첫 공식 팝업을 열었다. 170여 종을 선보이며 하루 평균 6,000명 이상이 찾았고, 24일부터 산리오 신제품 5종과 재입고분을 더한다.",
        "place": "서울 송파구 롯데월드몰 1층 아트리움",
        "image": "./assets/archive/2026-12-toptoy-lotteworld.jpg",
        "image_credit": "시장경제신문 · 김민정 기자",
        "docent": "중국 미니소그룹이 2020년 12월 선보인 아트토이 브랜드 탑토이(TOP TOY)가 12월 18일 서울 잠실 롯데월드몰 1층 아트리움에서 국내 첫 공식 팝업스토어를 열었습니다. 2027년 1월 3일까지 17일간 열리고 운영 시간은 롯데월드몰 영업시간과 같은 오전 10:30~오후 10:00입니다. 약 1,000개의 캐릭터 가운데 170여 종을 골라 피규어·봉제인형·키링·블록을 선보입니다. 헬로키티 매대는 붉은 리본 대형 조형물과 과일을 모티브로 한 인형들로 꾸몄고, 헬로키티와 디어다니엘을 웨딩 콘셉트로 담은 '센추리 웨딩' 시리즈가 대표 상품입니다. 주요 제품은 1만~2만 원대입니다. 헬로키티 & 디어 다니엘 센추리 웨딩 피규어 16,900원, 산리오 패밀리 리틀 콘 인형 키링 19,900원, 노미 스위트니스 100% 인형 11,900원입니다. 한정판 '헬로키티 브릭 화이트·골드'는 추첨 판매로, 회차마다 상품별 12개씩 배정됩니다. 모든 구매 고객에게 경품을 주는 스크래치 카드 51,000장을 준비했습니다. 탑토이 관계자에 따르면 개장 뒤 하루 평균 6,000명 이상이 찾고, 이 가운데 절반 가까이가 실제로 구매합니다. 오는 24일부터는 산리오 신제품 5종과 재입고분을 추가로 내놓고, 내년 2월 11일에는 여의도 더현대 서울에서 두 번째 팝업을 엽니다.",
        "facts": [
            ["기간·장소", "2026.12.18(금)~2027.1.3(일) 17일 · 롯데월드몰 1층 아트리움 · 10:30~22:00"],
            ["규모", "약 1,000개 캐릭터 중 170여 종 선별"],
            ["헬로키티", "센추리 웨딩 피규어 16,900원 · 산리오 패밀리 리틀 콘 인형 키링 19,900원"],
            ["한정·이벤트", "헬로키티 브릭 화이트·골드 추첨(회차당 12개) · 스크래치 카드 51,000장"],
            ["방문", "하루 평균 6,000명 이상 · 절반 가까이 구매 (탑토이 관계자)"],
            ["다음 일정", "12.24부터 산리오 신제품 5종·재입고 · 2027.2.11 더현대 서울 팝업"],
        ],
        "sources": [
            {"label": "시장경제신문 현장 르포 (2026.12.20)", "url": "https://www.meconomynews.com/news/articleView.html?idxno=205074"},
            {"label": "TOP TOY 코리아 보도자료 (뉴스와이어, 2026.12.17)", "url": "https://www.newswire.co.kr/newsRead.php?no=1049704"},
        ],
        "related": [],
    },
]


def main() -> int:
    data = json.loads(ARCHIVE.read_text(encoding="utf-8"))
    ids = {it["id"] for it in data["items"]}
    for it in NEW_ITEMS:
        if it["id"] in ids:
            raise SystemExit("[x] 이미 있는 id: %s" % it["id"])
        img = ROOT / it["image"].lstrip("./")
        if not img.exists():
            raise SystemExit("[x] 이미지 없음: %s" % img)
        data["items"].append(it)
    data["items"].sort(key=lambda x: x["date"], reverse=True)
    data["updated"] = "2026-12-21"
    data["checkline"] = "2026.12.21 확인 기준"
    ARCHIVE.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("archive items", len(data["items"]))
    for it in NEW_ITEMS:
        print("  +", it["id"], "| docent", len(it["docent"]), "자")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
