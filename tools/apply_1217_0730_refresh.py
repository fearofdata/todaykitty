#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 07:30 회차 — 크리에이터샵 81종 · 오늘의집 9종 12.17 재확인.

무엇을 하나 (2026-12-17 07:40~08:05 cshop.naver.com/todaykitty · store.ohou.se 직접 열람)
- 크리에이터샵: 목록 81개 상품을 모두 읽어 data.json 과 대조.
  · 가격 그대로 78종 → 확인일만 12.17 로 올림(date_date_label)
  · 가격 변동 3종 → 값·할인·배지·specs·price_table 갱신
      - 헬로키티 통통바디필로우 (레드): 32,000원 → 27,800원 (13% 할인, 무료배송)
      - 헬로키티 어린이 투명 우산: 18,900원 → 15,900원 (배송비 3,000원)
      - 헬로키티 얼굴쿠션 (레드클래식): 25,000원 → 19,800원 (20% 할인, 배송비 3,000원)
  · cshop-9090-kitty-can-badge 는 목록·검색에 미노출 → 확인일 갱신 없이 sale_note 만 기록
- 오늘의집: 9종 모두 상품 페이지 직접 열람. 가격 변동 없음(쿠폰가·배송 문구만 일부 변동).
  · 코렐 삼절접시는 12.17에도 '일시판매정지' 상태.

    python3 tools/apply_1217_0730_refresh.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"
LIST = ROOT / "tools" / "_collect_1217_0730_cshop.txt"

DATE = "2026-12-17"
LABEL = "상시 판매 · 12.17 확인"

# 채널상품번호가 바뀐 5종(크리에이터샵이 새 제휴 링크를 발급) — 목록 줄 번호로 연결
BY_NO = {
    "66": "cshop-9090gal-kitty-keychain",
    "65": "cshop-9090-kitty-tote-bag",
    "3": "cshop-keyring-bee-costume-kitty",
    "2": "cshop-pouch-black-mesh-kitty",
    "83": "cshop-pouch-baggu-lunchbag-kitty",
    "82": "cshop-pouch-cosmetic-large-purple",
    "81": "cshop-pouch-multi-daithouse-kitty",
    "80": "cshop-pouch-square-simple-2color",
    "79": "cshop-pouch-mesh-mini-kitty",
}

# 가격이 바뀐 3종 — 12.17 목록에서 직접 확인한 값
PRICE_CHANGES = {
    "cshop-pillow-body-redclassic-kitty": {
        "price": "27,800원",
        "badge": "13% 할인",
        "subtitle": "정가 32,000원 → 27,800원 (13% 할인) · 무료배송",
        "spec_price": "27,800원 (정가 32,000원, 13% 할인)",
        "released": "12.17 확인",
    },
    "cshop-umbrella-clear-kids-kitty": {
        "price": "15,900원",
        "badge": "크리에이터샵",
        "subtitle": "15,900원 · 배송비 3,000원",
        "spec_price": "15,900원",
        "released": "12.17 확인",
    },
    "cshop-cushion-face-red-classic": {
        "price": "19,800원",
        "badge": "20% 할인",
        "subtitle": "정가 25,000원 → 19,800원 (20% 할인) · 배송비 3,000원",
        "spec_price": "19,800원 (정가 25,000원, 20% 할인)",
        "released": "12.17 확인",
    },
}

OHOU_IDS = [
    "ohou-kitty-bread-plate-mug", "ohou-kitty-blanket-ribbon", "ohou-kitty-coral-tri-plate",
    "ohou-kitty-keycap-lamp", "ohou-kitty-pedal-bin", "ohou-kitty-cutlery-set",
    "ohou-kitty-vintage-brunch-set", "ohou-kitty-blue-duvet-cover", "ohou-kitty-tissue-cover-red",
]


def parse_rows():
    tok = re.compile(r"\d[\d,]*원|\d+%|무료배송")
    rows = {}
    for line in LIST.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        no, title, pricepart, cpno = line.split("~")
        toks = tok.findall(pricepart)
        amts = [t for t in toks if t.endswith("원")]
        pct = [t for t in toks if t.endswith("%")]
        final = amts[1] if pct else amts[0]
        rows[no] = {"no": no, "title": title, "final": final, "pct": pct[0] if pct else "",
                    "cpno": cpno}
    return rows


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    by_id = {i["id"]: i for i in d["items"]}
    cshop = [i for i in d["items"] if i["id"].startswith("cshop")]
    by_cpno = {}
    for it in cshop:
        m = re.search(r"channelProductNo=(\d+)", (it.get("affiliate_links") or {}).get("naver", ""))
        if m:
            by_cpno[m.group(1)] = it["id"]

    rows = parse_rows()
    matched = {}
    for no, r in rows.items():
        iid = by_cpno.get(r["cpno"]) if r["cpno"] else None
        if not iid:
            iid = BY_NO.get(no)
        if iid:
            matched[iid] = r
    missing = [i["id"] for i in cshop if i["id"] not in matched and i["id"] != "cshop-9090-kitty-can-badge"]
    if missing:
        raise SystemExit("[x] 목록과 연결하지 못한 크리에이터샵 상품: %s" % ", ".join(missing))

    changed = 0
    for iid, r in matched.items():
        rec = by_id[iid]
        rec["date"] = DATE
        rec["date_label"] = LABEL
        if iid in PRICE_CHANGES:
            ch = PRICE_CHANGES[iid]
            for k in ("price", "badge", "subtitle"):
                rec[k] = ch[k]
            for row in rec.get("specs") or []:
                if row and row[0] == "가격":
                    row[1] = ch["spec_price"]
            for pt in rec.get("price_table") or []:
                if isinstance(pt, dict) and "price" in pt:
                    pt["price"] = ch["price"]
                    pt["released"] = ch["released"]
            rec["sale_note"] = "2026-12-17 크리에이터샵 확인 (%s)" % ch["spec_price"]
            changed += 1

    # 9090 캔뱃지: 12.17 목록·검색 미노출 — 확인일은 올리지 않고 메모만
    badge = by_id.get("cshop-9090-kitty-can-badge")
    if badge:
        badge["sale_note"] = ("2026-12-17 크리에이터샵 상품 목록·검색에서 미노출 "
                              "(12.15 확인 당시 목록에 있었음 · 판매 상태 미확인)")

    # 오늘의집 9종
    ohou_n = 0
    for iid in OHOU_IDS:
        rec = by_id[iid]
        rec["date"] = DATE
        rec["date_label"] = LABEL
        if iid == "ohou-kitty-coral-tri-plate":
            rec["badge"] = "일시 판매정지 (12.17 확인)"
            rec["sale_note"] = ("2026-12-17 오늘의집 확인 기준 일시 판매정지 상태 · "
                                "재개 여부는 상품 페이지 확인 필요")
        else:
            rec["sale_note"] = re.sub(r"^2026-12-1[0-9]", "2026-12-17", rec.get("sale_note", ""))
        ohou_n += 1

    d["updated"] = DATE
    DATA.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("크리에이터샵 확인", len(matched), "· 가격 변동", changed, "· 오늘의집 확인", ohou_n,
          "· 전체", len(d["items"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
