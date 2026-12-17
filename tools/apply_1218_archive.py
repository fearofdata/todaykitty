#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 01:00 회차 — '오늘 뜬 소식' 2건 추가 (하루 1~2건 상한 안).

1) 2026-12-18-heralbony-puroland — 헬로키티 × 헤랄보니, 퓨어로랜드 12/18 발매
2) 2026-12-17-emart-gift — 이마트 한정 헬로키티 스페셜 기프트 세트

둘 다 원문(발표 기사)에 적힌 사실만 쓴다. 새로 크롤링한 가격은 없다.
- 헤랄보니: 발표 기사에 적힌 고정가(4,180엔·9,900엔)만 그대로.
- 이마트 세트: 공식 채널에 가격이 없어 '매장 확인'으로 남긴다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / "archive.json"

NEW_ITEMS = [
    {
        "id": "2026-12-18-heralbony-puroland",
        "date": "2026-12-18",
        "date_label": "2026.12.18",
        "category": "collab",
        "title": "키티가 입는 그림, 헤랄보니×헬로키티 12월 18일 퓨어로랜드",
        "summary": "산리오 퓨어로랜드에서 12월 18일 헬로키티×헤랄보니 티셔츠(4,180엔)와 긴팔 파커(9,900엔)가 나온다. 3층 엔트런스 왜건, 재고 소진 시 종료.",
        "place": "산리오 퓨어로랜드 3층 엔트런스 왜건 (일본 도쿄)",
        "image": "./assets/archive/2026-12-heralbony.jpg",
        "image_credit": "헤랄보니 / 산리오 (WEB DIGVII)",
        "docent": "헬로키티가 헤랄보니 계약 작가 쿠도 미도리의 작품 《무제(청)》와 만났습니다. 2026년 12월 18일부터 산리오 퓨어로랜드 3층 '엔트런스 왜건'에서 티셔츠와 긴팔 파커를 판매합니다. 티셔츠는 M·XL 두 사이즈로 각 4,180엔, 긴팔 파커는 L 사이즈 9,900엔이고 모두 세금 포함 가격입니다. 매장 재고가 소진되면 행사 기간과 상관없이 판매가 끝나고, 토트백은 2027년 2월에 이어서 나옵니다. 이번 콜라보는 장애가 있어도 자기 방식으로 파크를 즐길 수 있게 하려는 헤랄보니와 퓨어로랜드의 시도에서 시작됐습니다. 두 회사는 2026년 3월·9월·12월에 장애 참가자와 함께 퍼레이드와 어트랙션을 즐기는 시험 운영을 했고, 그때 만든 사전 안내와 수어·음성 가이드를 다음 운영에 반영해 왔습니다.",
        "facts": [
            ["발매", "2026.12.18(금) · 산리오 퓨어로랜드 3층 '엔트런스 왜건'"],
            ["구성", "티셔츠 M·XL 각 4,180엔 · 긴팔 파커 L 9,900엔 (세금 포함)"],
            ["주의", "매장 재고 소진 시 기간과 상관없이 판매 종료"],
            ["다음 상품", "토트백은 2027년 2월 발매 예정"],
            ["배경", "장애 유무와 상관없이 파크를 즐기려는 헤랄보니·퓨어로랜드 협업 (3월·9월·12월 시험 운영)"],
        ],
        "sources": [
            {"label": "발매 소개 (WEB DIGVII, 2026.12.17)", "url": "https://digvii.com/entertainment/hello-kitty-heralbony-puroland-goods-2026"},
        ],
        "related": [],
    },
    {
        "id": "2026-12-17-emart-gift",
        "date": "2026-12-17",
        "date_label": "2026.12.17",
        "category": "collab",
        "title": "이마트에만 1만 개, 키티 티슈 6통과 무릎담요 세트",
        "summary": "이마트가 헬로키티 스페셜 기프트 세트를 전점 1만 개 한정으로 판다. 산타 키티 미용티슈 60매 6통과 130×80cm 무릎담요 구성.",
        "place": "전국 이마트 매장 (편의점 emart24와 다른 매장)",
        "image": "./assets/archive/2026-12-emart-gift.jpg",
        "image_credit": "산리오코리아(@sanrio_kr) / K-TREND TIMES",
        "docent": "이마트가 크리스마스 시즌 한정으로 '헬로키티 스페셜 기프트 세트'를 내놓았습니다. 상자 안에는 산타 복을 입은 키티가 그려진 원통형 미용티슈가 60매씩 6통, 그리고 130×80cm 무릎담요가 1장 들어 있습니다. 티슈 6통은 빨강과 초록을 기본으로 한 디자인이 각각 달라서 하나씩 바꿔 놓는 재미가 있고, 담요는 흰 바탕에 산타 키티와 선물 상자, 트리가 흩어진 전체 무늬입니다. 상자에 손잡이가 달려 있어 포장지 없이 그대로 건넬 수 있습니다. 판매는 전국 이마트 매장에서 전점 합계 1만 개 한정이고, 각 매장에 1만 개가 들어오는 것은 아니라서 예정보다 빨리 동날 수 있습니다. 이름이 비슷한 편의점 emart24가 아니라 대형마트 이마트에서 찾아야 합니다.",
        "facts": [
            ["구성", "미용티슈 60매 × 6입 + 무릎담요 1장"],
            ["담요 크기", "1300 × 800mm"],
            ["판매처", "전국 이마트 매장 (편의점 emart24와 다름)"],
            ["수량", "전점 합계 1만 개 한정 · 조기 품절 가능"],
            ["가격", "공식 채널에 안내 없음 · 매장 확인"],
        ],
        "sources": [
            {"label": "산리오코리아 공식 게시물", "url": "https://www.instagram.com/p/DhCfE8sE_xL/"},
            {"label": "상품 소개 (K-TREND TIMES, 2026.12.17)", "url": "https://www.k-trendtimes.com/articles/261217-4h61"},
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
    data["updated"] = "2026-12-18"
    data["checkline"] = "2026.12.18 확인 기준"
    ARCHIVE.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("archive items", len(data["items"]))
    for it in NEW_ITEMS:
        print("  +", it["id"], "| docent", len(it["docent"]), "자")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
