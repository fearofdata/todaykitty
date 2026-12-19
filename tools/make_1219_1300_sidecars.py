#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-19 13:00 회차(릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

렌더가 만든 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-19-1300.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-19"

PIECE_ITEMS = {
    "pack-1219-1300-bokjori": [
        ("cshop-pouch-bokjori-mini-red", "복조리 패턴 스트링 미니파우치 3종세트 (레드) · 12.19 크리에이터샵 신규 등록"),
        ("cshop-2027-calendar-desk-kitty", "2027년 1~12월 스프링 탁상 달력 · 12.19 크리에이터샵 신규 등록"),
        ("cshop-sticker-binder-candy-bongbong", "캔디·봉봉 스티커를 모아 꾸미는 스티커 바인더 · 12.19 크리에이터샵 신규 등록"),
    ],
    "pack-1219-1300-cosmetic": [
        ("cshop-pouch-silver-ribbon-quilting", "실버 리본 포인트 퀼팅 화장품·여행용 파우치 · 12.19 크리에이터샵 신규 등록"),
        ("cshop-pouch-face-patch-kitty", "키티 얼굴 패치가 달린 데일리 화장품·보조 파우치 · 12.19 크리에이터샵 신규 등록"),
        ("cshop-pouch-cosmetic-kitty", "헬로키티 패턴 화장품 파우치 S·M · 12.12 크리에이터샵 등록(이번 회차 첫 사용)"),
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
    "pack-1219-1300-bokjori": {
        "verified_facts": [
            "세 상품 모두 네이버 크리에이터샵(오늘의키티) 공개 페이지에서 확인한 실물 사진과 확보해 둔 쇼핑커넥트 제휴 링크를 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 복조리 복주머니 미니파우치 3종세트 — 복조리 패턴 스트링 미니파우치 3종세트(레드) · 12/19 크리에이터샵 신규 등록",
            "헬로키티 2027년 탁상 달력 — 2027년 1~12월 스프링 탁상 달력 · 12/19 크리에이터샵 신규 등록",
            "헬로키티 캔디 봉봉 스티커 바인더 — 캔디·봉봉 스티커를 모아 꾸미는 스티커 바인더 · 12/19 크리에이터샵 신규 등록",
            "사진 3장 모두 헬로키티 중심 캐릭터 확인(쿠로미 등 다른 산리오 캐릭터 혼입 없음)",
        ],
        "source": "네이버 크리에이터샵(오늘의키티) 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-19 13:00 확인",
        "revision_note": "2026-12-19 13:00 회차 신규 제작. 오늘 01:00(키티인형키링·키티정리함)·04:00 6편(키티다이어리·키티테크·키티사각파우치·키티동전지갑·키티텀블러·키티슬리퍼)·07:30 2편(키티주방·키티겨울)과 겹치지 않는 '복주머니·복조리' 축. 12/19 11:20 크리에이터샵 신규 등록 3종으로 구성.",
        "production_note": "classic — 표지(0초) 프레임을 먼저 완성하고 사진 레이어만 천천히 당김. 자막·로고·todaykitty.kr 배지는 고정(--static-overlays·--hub-badge). 첫 화면 '복주머니·복조리' 칩과 '네이버 크리에이터샵 판매' 밴드, 마지막 2.4초는 채널 홍보 + 댓글 [키티복주머니] 유도.",
    },
    "pack-1219-1300-cosmetic": {
        "verified_facts": [
            "세 상품 모두 네이버 크리에이터샵(오늘의키티) 공개 페이지에서 확인한 실물 사진과 확보해 둔 쇼핑커넥트 제휴 링크를 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 실버 리본 퀼팅 파우치 — 실버 리본 포인트의 퀼팅 화장품·여행용 파우치 · 12/19 크리에이터샵 신규 등록",
            "헬로키티 얼굴패치 파우치 — 키티 얼굴 패치가 달린 데일리 화장품·보조 파우치 · 12/19 크리에이터샵 신규 등록",
            "헬로키티 화장품 파우치 S·M — 헬로키티 패턴 화장품 파우치 S·M 사이즈 · 12/12 크리에이터샵 등록, 이번 회차 첫 사용",
            "사진 3장 모두 헬로키티 단일 캐릭터 확인(쿠로미 등 다른 산리오 캐릭터 혼입 없음)",
        ],
        "source": "네이버 크리에이터샵(오늘의키티) 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-19 13:00 확인",
        "revision_note": "2026-12-19 13:00 회차 신규 제작. 12/19 11:20 크리에이터샵 신규 등록 2종(실버 리본 퀼팅·얼굴패치) + 미사용 1종(화장품 파우치 S·M). 오늘 04:00 키티사각파우치·키티동전지갑, 01:00 키티정리함 편과 '화장품 파우치' 축으로 상품·키워드를 나눔.",
        "production_note": "dynamic_zoom — 후킹 컷 사진 타일마다 줌인·줌아웃을 번갈아 주고 자막·로고·주소는 고정. 첫 화면 todaykitty.kr 배지 + '네이버 크리에이터샵 판매' 밴드, 마지막 컷 채널 홍보·댓글 [키티화장품] 유도.",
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
