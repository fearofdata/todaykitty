#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-20 01:00 회차 — '오늘 뜬 소식' 1건 추가 (하루 1~2건 상한 안).

2026-12-20-brilmy-kitty-6th — 宝島社 뷰티 브랜드 BRILMY(ブリルミー)의
하로키티 콜라보 6탄이 2026-12-18(금) 발매되고, 같은 날부터 12-25(금)까지
루미네에스트 신주쿠 1층에서 팝업스토어가 열린다. 공식 보도자료(PR TIMES,
산케이 프레스릴리스 2026-12-15)에 적힌 사실만 쓴다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / "archive.json"

NEW_ITEMS = [
    {
        "id": "2026-12-20-brilmy-kitty-6th",
        "date": "2026-12-20",
        "date_label": "2026.12.20",
        "category": "collab",
        "title": "체크무늬 키티 코스메 포치, BRILMY 6차 콜라보가 신주쿠에 열렸다",
        "summary": "宝島社 BRILMY의 하로키티 콜라보 6탄이 12월 18일 발매됐다. 같은 날부터 12월 25일까지 루미네에스트 신주쿠에서 팝업을 열고 체크무늬 레드 포치 등 팝업 한정 2종을 판다.",
        "place": "일본 · 루미네에스트 신주쿠 1층 (팝업) / 세븐일레븐·세븐넷·BRILMY 온라인 (상품)",
        "image": "./assets/archive/2026-12-brilmy-kitty-6th.jpg",
        "image_credit": "BRILMY (宝島社) · PR TIMES 보도자료",
        "docent": "宝島社의 뷰티 브랜드 BRILMY(ブリルミー)가 하로키티 콜라보 6탄을 12월 18일(금) 발매했습니다. 이번 시리즈는 처음으로 사방에 체크무늬를 넣은 디자인이 들어갔습니다. 상시 판매 3종은 하로키티 얼굴 포치(4,378엔), 타이니참 체크 미니 포치(3,289엔), 미러 달린 립 참(3,740엔)으로 세븐넷쇼핑·세븐일레븐·BRILMY 온라인스토어에서 팝니다. 같은 날부터 12월 25일(금)까지 루미네에스트 신주쿠 1층 남쪽 에스컬레이터 앞에서 팝업스토어가 열리고, 팝업 한정으로 RED CHECK 코스메 포치(4,488엔)와 봉제 스마트폰 숄더백(3,685엔)을 선보입니다. RED CHECK 포치는 리본을 떼어 헤어클립으로 쓸 수 있습니다. 팝업 첫 이틀인 12월 18일과 19일은 정리권으로 입장하고, 상품을 사고 LINE 친구를 추가하면 컬러 틴 미러를, 9,000엔 이상 사면 토트백을 줍니다(수량 소진 시 종료).",
        "facts": [
            ["기간", "상품 2026.12.18(금) 발매 · 팝업 12.18~12.25(금) (8일간)"],
            ["상시 3종", "하로키티 얼굴 포치 4,378엔 · 타이니참 미니 포치 3,289엔 · 립 참 3,740엔"],
            ["팝업 한정", "RED CHECK 코스메 포치 4,488엔 · BAMBI 스마트폰 숄더백 3,685엔"],
            ["장소·입장", "루미네에스트 신주쿠 1층 남쪽 에스컬레이터 앞 · 12.18~19는 정리권제"],
            ["증정", "구매 + LINE 추가 시 컬러 틴 미러 · 9,000엔 이상 구매 시 토트백"],
        ],
        "sources": [
            {"label": "宝島社 보도자료 (산케이 프레스릴리스, 2026.12.15)", "url": "https://www.sankei.com/pressrelease/prtimes/LVH6C7US7RN5DA7MX3YW6OG5PI/"},
            {"label": "PR-CAST 보도자료 정리 (2026.12.16)", "url": "https://pr-cast.jp/en/releases/8965"},
            {"label": "팝업 안내 (POPUP KAIWAI)", "url": "https://popup-kaiwai.com/event/785-brilmy-hello-kitty-collab-popup-store"},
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
    data["updated"] = "2026-12-20"
    data["checkline"] = "2026.12.20 확인 기준"
    ARCHIVE.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("archive items", len(data["items"]))
    for it in NEW_ITEMS:
        print("  +", it["id"], "| docent", len(it["docent"]), "자")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
