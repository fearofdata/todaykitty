#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-16 19:30 회차 — 오늘의집 2건 당일(12/16) 재확인 반영.

무엇을 고치나 (2026-12-16 19:40~19:45 직접 열람, 오늘의집 상품 페이지)
- ohou-kitty-pedal-bin  https://store.ohou.se/goods/4290699
  러블랭 헬로키티 페달 휴지통 · 정가 22,000원 → 15,600원(29%) · 쿠폰가 14,664원 ·
  배송비 3,000원 선결제(도서산간 10,000원) · 오늘출발(지금 주문 시 내일 출발) ·
  12/18(금) 이내 도착 예정 · 리뷰 0 · 스크랩 19
- ohou-kitty-tissue-cover-red  https://store.ohou.se/goods/4325227
  나라홈데코 산리오캐릭터즈 헬로키티 티슈커버 레드클래식 · 19,000원 · 무료배송(제주 3,300원,
  도서산간 배송 불가) · 오늘출발(내일 출발) · 12/18(금) 이내 도착 예정 · 리뷰 0 · 스크랩 86
  ※ 12/15에 적어 둔 '쿠폰가 17,860원'은 오늘 페이지에 쿠폰 표시가 없어 뺀다.

신규 상품 추가는 없다 — 오늘 오프라인·일본 한정 소재(산리오 윈터엔젤 12/17, 돈키호테
고양이귀 메이드バスボール)는 국내 제휴 직링크가 없고, 하루 유입 베이트 상한(1~2건)을
13:00 회차가 이미 쓴 상태다.

    python3 tools/apply_1216_19_items.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"

REFRESH = {
    "ohou-kitty-pedal-bin": {
        "badge": "29% 할인 (쿠폰가 14,664원)",
        "subtitle": "정가 22,000원 → 15,600원 (29% 할인) · 12/18 도착 예정",
        "specs_repl": [
            ["가격", "15,600원 (정가 22,000원, 29% 할인)"],
            ["판매가", "15,600원 · 쿠폰가 14,664원 (2026.12.16 확인)"],
            ["판매처", "오늘의집 · 러블랭"],
            ["배송", "배송비 3,000원 선결제 · 오늘출발(지금 주문 시 내일 출발) · 12/18 도착 예정"],
            ["특징", "페달형 휴지통 · 제조국 중국 · 제주/도서산간 10,000원"],
            ["리뷰", "0개 · 스크랩 19 (2026.12.16 확인)"],
            ["비고", "제휴 링크로 연결"],
        ],
    },
    "ohou-kitty-tissue-cover-red": {
        "badge": "무료배송 · 12/18 도착",
        "subtitle": "19,000원 · 무료배송 · 12/18 도착 예정",
        "specs_repl": [
            ["가격", "19,000원"],
            ["판매가", "19,000원 (2026.12.16 확인)"],
            ["판매처", "오늘의집 · 나라홈데코"],
            ["배송", "무료배송 · 오늘출발(지금 주문 시 내일 출발) · 12/18 도착 예정"],
            ["특징", "레드클래식 티슈커버 · 제주 3,300원 · 도서산간 배송 불가"],
            ["리뷰", "0개 · 스크랩 86 (2026.12.16 확인)"],
            ["비고", "제휴 링크로 연결"],
        ],
    },
}


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    items = d["items"]
    before = len(items)

    for iid, patch in REFRESH.items():
        hit = [i for i in items if i["id"] == iid]
        if len(hit) != 1:
            raise SystemExit("[x] 갱신 대상이 1건이 아닙니다: %s (%d)" % (iid, len(hit)))
        it = hit[0]
        it["date"] = "2026-12-16"
        it["date_label"] = "상시 판매 · 12.16 확인"
        it["badge"] = patch["badge"]
        it["subtitle"] = patch["subtitle"]
        it["sale_note"] = "2026-12-16 오늘의집 확인 기준, 옵션·재고·배송 조건은 수시로 바뀜"
        it["specs"] = patch["specs_repl"]
        it["image"] = it["image"].split("?")[0] + "?v=2026121602"

    d["items"] = items
    d["updated"] = "2026-12-16"
    d["notice"] = ("가격·재고·행사 기간은 2026-12-16 확인 기준이며, "
                   "판매처 사정에 따라 달라질 수 있습니다.")
    DATA.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("refreshed %d %s · total %d → %d"
          % (len(REFRESH), list(REFRESH), before, len(items)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
