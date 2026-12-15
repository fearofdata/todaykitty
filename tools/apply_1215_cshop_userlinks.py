#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-15 추가한 크리에이터샵 파우치 10종에 사용자가 직접 전달한 쇼핑커넥트 제휴 직링크를 적용하고,
상품 페이지에서 확인한 판매처·배송 조건을 반영한다.

배경
- 처음에는 공개 스토어(cshop.naver.com/todaykitty) 카드가 제공하는 제휴 링크로 등록했는데,
  사용자가 대시보드에서 직접 만든 제휴 직링크 10개를 보내 왔다(2026-12-15). 최신 지시를 따른다.
- 두 링크는 같은 상품으로 도착한다(브라우저로 확인): 예) 사용자 링크 12075211247 → funkeyboy/products/12651422370,
  스토어 카드 링크 12651422370 → 같은 상품. 상품 페이지 도착지가 같아 데이터의 상품 정보는 그대로 둔다.
- 상품 페이지에서 확인한 값(2026-12-15):
  · BAGGU(53,200원·3,000원) — 스마트스토어 N펀키보이
  · 대용량 퍼플(17,000원·3,000원) — 다잇하우스
  · 멀티 파우치(18,500원·3,000원, 3만원 이상 무료) — 다잇하우스, 색상 레드·블랙
  · 심플 사각(17,000→15,000원, 3,000원·3만원 이상 무료) — 다잇하우스, 색상 블랙·레드
  · 패턴 사각·PVC·별패턴·폼 핸들 — 다잇하우스 스토어 상품 링크로 판매처 확인
  · 실물 이미지는 이미 받아 둔 파일이 상품 페이지 대표 이미지와 같은 그림(해시 비교 동일)이어서 그대로 쓴다.

    python3 tools/apply_1215_cshop_userlinks.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"

LINKS = {
    "cshop-pouch-baggu-lunchbag-kitty": "https://brandconnect.naver.com/affiliates/1028073012114473?channelProductNo=12075211247&ac=crtshp&cid=1027120044737248&t=AWsgjFMAA6YpBWiC4AAAAAMOaK6sYwTq7f1QzY",
    "cshop-pouch-cosmetic-large-purple": "https://brandconnect.naver.com/affiliates/1028073012114472?channelProductNo=12583041035&ac=crtshp&cid=1027120044737248&t=AWsgjFMAA6YpBWiC4AAAAAMOe4b4e6d5bU0W6I",
    "cshop-pouch-multi-daithouse-kitty": "https://brandconnect.naver.com/affiliates/1028073012114471?channelProductNo=12583201830&ac=crtshp&cid=1027120044737248&t=AWsgjFMAA6YpBWiC4AAAAAMTnnJcCw6b8e8aY0",
    "cshop-pouch-square-simple-2color": "https://brandconnect.naver.com/affiliates/1028073012114470?channelProductNo=12669181960&ac=crtshp&cid=1027120044737248&t=AWsgjFMAA6YpBWiC4AAAAAMShY5b9r1qGk6g_4",
    "cshop-pouch-mesh-mini-kitty": "https://brandconnect.naver.com/affiliates/1028073012114469?channelProductNo=12668750013&ac=crtshp&cid=1027120044737248&t=AWsgjFMAA6YpBWiC4AAAAAMO0E3qZtG2fV1wDg",
    "cshop-pouch-square-pattern-kitty": "https://brandconnect.naver.com/affiliates/1028073012114468?channelProductNo=12669471913&ac=crtshp&cid=1027120044737248&t=AWsgjFMAA6YpBWiC4AAAAALzKMypckURlV1sEBc",
    "cshop-pouch-pvc-large-kitty": "https://brandconnect.naver.com/affiliates/1028073012114467?channelProductNo=12611833180&ac=crtshp&cid=1027120044737248&t=AWsgjFMAA6YpBWiC4AAAAALvuU1cuow35JKye1M",
    "cshop-pouch-star-pattern-kitty": "https://brandconnect.naver.com/affiliates/1028073012114466?channelProductNo=13166159380&ac=crtshp&cid=1027120044737248&t=AWsgjFMAA6YpBWiC4AAAAAMQw6YUdfi3OzL_tMw",
    "cshop-pouch-foam-handle-kitty": "https://brandconnect.naver.com/affiliates/1028073012114465?channelProductNo=13165433559&ac=crtshp&cid=1027120044737248&t=AWsgjFMAA6YpBWiC4AAAAAMQuJLXp7KWn2NG8Dk",
    "cshop-pouch-leopard-pink-jp": "https://brandconnect.naver.com/affiliates/1028073012114464?channelProductNo=13292118148&ac=crtshp&cid=1027120044737248&t=AWsgjFMAA6YpBWiC4AAAAAMYRaCEGl-__CexBWg",
}

# 상품 페이지에서 확인한 판매처·옵션·배송 조건
DETAIL = {
    "cshop-pouch-baggu-lunchbag-kitty": dict(seller="스마트스토어 N펀키보이", shipping="3,000원", options=""),
    "cshop-pouch-cosmetic-large-purple": dict(seller="스마트스토어 다잇하우스", shipping="3,000원", options=""),
    "cshop-pouch-multi-daithouse-kitty": dict(seller="스마트스토어 다잇하우스", shipping="3,000원 (3만 원 이상 무료배송)", options="레드·블랙"),
    "cshop-pouch-square-simple-2color": dict(seller="스마트스토어 다잇하우스", shipping="3,000원 (3만 원 이상 무료배송)", options="블랙·레드"),
    "cshop-pouch-square-pattern-kitty": dict(seller="스마트스토어 다잇하우스", shipping="3,000원", options=""),
    "cshop-pouch-pvc-large-kitty": dict(seller="스마트스토어 다잇하우스", shipping="3,000원", options=""),
    "cshop-pouch-star-pattern-kitty": dict(seller="스마트스토어 다잇하우스", shipping="3,000원", options=""),
    "cshop-pouch-foam-handle-kitty": dict(seller="스마트스토어 다잇하우스", shipping="3,000원", options=""),
}


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    changed = 0
    for it in d["items"]:
        pid = it.get("id")
        if pid not in LINKS:
            continue
        it["affiliate_links"] = {"naver": LINKS[pid]}
        det = DETAIL.get(pid)
        if det:
            rows = []
            for row in it.get("specs", []):
                if row[0] == "판매처":
                    rows.append(["판매처", f"네이버 크리에이터샵 (오늘의키티) · {det['seller']}"])
                elif row[0] == "배송비":
                    rows.append(["배송비", det["shipping"]])
                else:
                    rows.append(row)
            if det["options"] and not any(r[0] == "색상" for r in rows):
                rows.insert(3, ["색상", det["options"]])
            it["specs"] = rows
            # 상세 페이지 표에서 '판매처' 칸은 store 값으로 채워지므로, 실제 판매 스토어는 sale_note 에 남긴다
            it["sale_note"] = f"2026-12-15 크리에이터샵 신규 등록 · 쇼핑 커넥트 제휴 링크 · 판매 {det['seller']}"
            if (det["shipping"] != "3,000원" and "무료배송" not in it["subtitle"]
                    and "(3만 원 이상 무료)" not in it["subtitle"]):
                it["subtitle"] = it["subtitle"].replace("배송비 3,000원", "배송비 3,000원 (3만 원 이상 무료)")
        changed += 1
    DATA.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("updated affiliate links:", changed)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
