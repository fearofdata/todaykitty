#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-19 19:30 회차(릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

렌더가 만든 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-19-1930.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-19"

PIECE_ITEMS = {
    "pack-1219-1930-santa": [
        ("seven-keyring-set", "산타·눈사람 헬로키티 봉제인형 키링 2종 · 세븐일레븐 전국 매장 · 12.09 출시 · 쿠팡 제휴 대체 링크"),
        ("cshop-keyring-bee-costume-kitty", "국내 라이선스 8cm 미니 꿀벌 가방고리 · 12.17 확인"),
        ("cshop-figure-rainbowcandy-blindbox", "탑토이 레인보우캔디 시리즈 블라인드 랜덤박스 1개 · 12.19 크리에이터샵 신규 등록"),
    ],
    "pack-1219-1930-bag": [
        ("cp-kitty-canvas-tote", "헬로키티 프린트 대용량 캔버스 토트백 · 숄더백 겸용"),
        ("cshop-9090-kitty-tote-bag", "9090girl 콜라보 헬로키티 토트 백 · 해외 구매대행"),
        ("cshop-pouch-baggu-lunchbag-kitty", "BAGGU 바쿠 보냉 런치백 · 패딩 도시락 가방"),
    ],
}

CHANNEL = {
    "coupang": "쿠팡파트너스",
    "ohou": "오늘의집 제휴 직링크",
    "naver": "네이버 쇼핑커넥트(크리에이터샵)",
    "kyobo": "교보문고 제휴 링크",
    "gmarket": "G마켓 제휴 링크",
    "klook": "클룩 제휴 링크",
}

META_EXTRA = {
    "pack-1219-1930-santa": {
        "verified_facts": [
            "세 상품 모두 확보해 둔 제휴 직링크(쿠팡파트너스·네이버 쇼핑커넥트)와 실물 사진을 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 산타·눈사람 봉제인형 키링 — 산타 복장·눈사람 헬로키티 봉제인형 키링 2종, 스낵 포함 세븐일레븐 기획 상품 · 12/09 출시 · 전국 매장 · 점포별 재고 상이(세븐일레븐 앱 재고찾기)",
            "헬로키티 벌꿀 코스튬 키링 — 국내 라이선스 8cm 미니 꿀벌 가방고리 · 크리에이터샵 등록 상품",
            "탑토이 헬로키티 레인보우캔디 블라인드 랜덤박스 — 탑토이 산리오 헬로키티 피규어 레인보우캔디 시리즈 블라인드 랜덤박스 1개 · 12/19 크리에이터샵 신규 등록",
            "사진 3장 모두 헬로키티 단일 캐릭터 확인(쿠로미 등 다른 산리오 캐릭터 혼입 없음)",
            "크리스마스 D-6(2026.12.19 기준, 12.25까지 6일)",
        ],
        "source": "네이버 크리에이터샵(오늘의키티)·세븐일레븐 상품 정보와 확보한 제휴 링크 · 2026-12-19 19:30 확인",
        "revision_note": "2026-12-19 19:30 회차 신규 제작. 오늘 12편(키티인형키링·키티정리함·키티다이어리·키티테크·키티사각파우치·키티동전지갑·키티텀블러·키티슬리퍼·키티주방·키티겨울·키티복주머니·키티화장품)과 전날 키워드 어느 것과도 겹치지 않는 '크리스마스 선물' 축 · 새 키워드 키티산타.",
        "production_note": "dynamic_zoom — 표지(0초) 프레임을 먼저 완성하고 사진 레이어마다 줌인·줌아웃을 번갈아 적용. 자막·로고·todaykitty.kr 배지는 고정(--static-overlays·--hub-badge). 첫 화면 '크리스마스 D-6' 칩과 '쿠팡·네이버 판매' 밴드, 마지막 2.4초는 채널 홍보 + 댓글 [키티산타] 유도.",
    },
    "pack-1219-1930-bag": {
        "verified_facts": [
            "세 상품 모두 확보해 둔 제휴 직링크(쿠팡파트너스·네이버 쇼핑커넥트)와 실물 사진을 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 캔버스 토트백 — 헬로키티 프린트 대용량 캔버스 토트백 · 숄더백 겸용 · 쿠팡 판매",
            "9090 헬로키티 토트 백 — 9090girl 콜라보(윙크하는 헬로키티 그림) 블랙 토트 백 · 해외 구매대행 상품",
            "BAGGU 바쿠 런치백 산리오 헬로키티 — 패딩 소재 보냉 런치백 · 도시락 가방",
            "사진 3장 모두 헬로키티 단일 캐릭터 확인(쿠로미 등 다른 산리오 캐릭터 혼입 없음)",
        ],
        "source": "쿠팡파트너스·네이버 크리에이터샵(오늘의키티) 상품 정보와 확보한 제휴 링크 · 2026-12-19 19:30 확인",
        "revision_note": "2026-12-19 19:30 회차 신규 제작. 오늘 12편과 전날 키워드에 없는 새 키워드 키티가방으로 '가방·토트백' 축을 첫 정리. 캔버스 토트백·9090girl 콜라보 토트 백·BAGGU 보냉 런치백 3종.",
        "production_note": "classic — 표지(0초) 프레임을 먼저 완성하고 사진 레이어만 천천히 당김. 자막·로고·todaykitty.kr 배지는 고정(--static-overlays·--hub-badge). 첫 화면 '가방·토트백' 칩과 '쿠팡·네이버 판매' 밴드, 마지막 2.4초는 채널 홍보 + 댓글 [키티가방] 유도.",
    },
}


def main() -> int:
    pack = json.loads(PACK.read_text(encoding="utf-8"))
    items = {i["id"]: i for i in json.loads(DATA.read_text(encoding="utf-8"))["items"]}
    OUT.mkdir(parents=True, exist_ok=True)

    for piece in pack["pieces"]:
        pid = piece["id"]
        (OUT / (pid + ".caption.txt")).write_text(
            piece["caption"] + "\n\n" + piece["caption_hashtags"] + "\n", encoding="utf-8")

        prods = []
        for iid, note in PIECE_ITEMS[pid]:
            rec = items[iid]
            aff = rec.get("affiliate_links") or {}
            channel = next(iter(aff), None)
            if not channel:
                raise SystemExit("[x] 제휴 링크 없는 상품: %s" % iid)
            prods.append({
                "name": rec["title"],
                "note": note,
                "store": rec["store"],
                "link": aff[channel],
                "affiliate": CHANNEL[channel],
            })

        extra = META_EXTRA[pid]
        cuts = 1 + len(prods) + 1
        meta = {
            "item_id": pid,
            "title": piece["title"],
            "author": "피어갓 · 갓소이",
            "recommended_slot": piece["recommended_slot"],
            "growth_score": piece["growth_score"],
            "growth_reason": piece["growth_reason"],
            "slides": cuts,
            "video": "%s.mp4 · 1080x1920 · 30fps · 12.0초(2.4초 × %d컷) · H.264 + "
                     "무음 방지 앰비언트 오디오(--ambient 0.05) · 커버 %s-cover.jpg"
                     % (pid, cuts, pid),
            "caption_file": pid + ".caption.txt",
            "dm_keyword": piece["dm_keyword"],
            "theme": piece["category"] + " (" + piece["subtitle"] + ")",
            "template": piece["reel_template"],
            "price_note": "2026-12-18 원칙에 따라 가격 미기재 — 판매처에서 확인",
            "products": prods,
            "verified_facts": extra["verified_facts"],
            "source": extra["source"],
            "revision_note": extra["revision_note"],
            "production_note": extra["production_note"],
        }
        (OUT / (pid + ".meta.json")).write_text(
            json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
        print("wrote", pid, "caption", len(piece["caption"]), "chars · products", len(prods))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
