#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-20 01:00 회차(릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

렌더가 만든 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-20-0100.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-20"

PIECE_ITEMS = {
    "pack-1220-01-interior": [
        ("ohou-kitty-tissue-cover-red", "나라홈데코 헬로키티 티슈커버 (레드) · 오늘의집 판매"),
        ("cp-acm-kitty-rug", "에이씨엠 헬로키티 푹신한 러그 매트 · 미끄럼방지 · 쿠팡 판매"),
        ("cshop-pillow-body-redclassic-kitty", "헬로키티 통통바디필로우 (레드클래식) · 네이버(크리에이터샵)"),
        ("cp-sanrio-mini-2drawer", "산리오 미니 2단 서랍 수납함 · 데스크 정리 · 쿠팡 판매"),
    ],
    "pack-1220-01-toy": [
        ("cp-kitty-squishy", "핑크 키티 말랑이 스퀴시 빅사이즈 스트레스볼 · 쿠팡 판매"),
        ("cp-otamatone-kitty", "오타마톤 멜로디 산리오 키링 장난감 · 헬로키티 옵션 · 쿠팡 판매"),
        ("cshop-figure-monitor-flokey", "산리오 모니터 플로키 미니 피규어 · 교복 헬로키티 · 네이버(크리에이터샵)"),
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
    "pack-1220-01-interior": {
        "verified_facts": [
            "네 상품 모두 이전 회차에 확보해 둔 제휴 직링크와 실물 사진을 그대로 사용(링크 유효성만 확인)",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "나라홈데코 산리오캐릭터즈 헬로키티 티슈커버 — 오늘의집 제휴 직링크 · 레드클래식",
            "에이씨엠 헬로키티 푹신한 러그 매트 — 쿠팡파트너스 제휴 직링크 · 미끄럼방지 발매트 겸용",
            "헬로키티 통통바디필로우 (레드클래식) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 직링크",
            "산리오 미니 2단 서랍 수납함 — 쿠팡파트너스 제휴 직링크 · 2단 서랍·데스크 정리",
            "사진 4장 모두 헬로키티가 주인공인 구성 확인(서랍함의 작은 곰 그림은 헬로키티 프렌드 캐릭터)",
        ],
        "source": "오늘의집·쿠팡·네이버 크리에이터샵(오늘의키티) 상품 정보와 확보한 제휴 링크 · 2026-12-20 01:00 확인",
        "revision_note": "2026-12-20 01:00 회차 신규 제작. 오늘 2편(키티인테리어·키티장난감)과 전날 12/19 키워드 16종 어느 것과도 겹치지 않는 '방꾸·인테리어' 축. 최근 2주 릴스에 쓰지 않은 상품 4종.",
        "production_note": "dynamic_zoom — 표지(0초) 프레임을 먼저 완성하고 사진 레이어마다 줌인·줌아웃을 번갈아 적용. 자막·로고·todaykitty.kr 배지는 고정(--static-overlays·--hub-badge). 첫 화면 '방꾸·인테리어' 칩과 '오늘의집·쿠팡·네이버 판매' 밴드, 마지막 2.4초는 채널 홍보 + 댓글 [키티인테리어] 유도.",
    },
    "pack-1220-01-toy": {
        "verified_facts": [
            "세 상품 모두 이전 회차에 확보해 둔 제휴 직링크와 실물 사진을 그대로 사용(링크 유효성만 확인)",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "핑크 키티 말랑이 스퀴시 — 쿠팡파트너스 제휴 직링크 · 빅사이즈 스트레스볼",
            "오타마톤 멜로디 산리오 키링 장난감 — 쿠팡파트너스 제휴 직링크 · 헬로키티(1691) 옵션",
            "산리오 모니터 플로키 미니 피규어 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 직링크 · 교복 입은 헬로키티",
            "사진 3장 모두 헬로키티 단일 캐릭터 확인(쿠로미·마이멜로디 등 다른 산리오 캐릭터 혼입 없음)",
        ],
        "source": "쿠팡·네이버 크리에이터샵(오늘의키티) 상품 정보와 확보한 제휴 링크 · 2026-12-20 01:00 확인",
        "revision_note": "2026-12-20 01:00 회차 신규 제작. 오늘 2편과 전날 12/19 키워드 16종에 없는 새 키워드 키티장난감으로 '말랑이·장난감' 축을 첫 정리. 최근 2주 릴스에 쓰지 않은 상품 3종.",
        "production_note": "classic — 표지(0초) 프레임을 먼저 완성하고 사진 레이어만 천천히 당김. 자막·로고·todaykitty.kr 배지는 고정(--static-overlays·--hub-badge). 첫 화면 '말랑이·장난감' 칩과 '쿠팡·네이버 판매' 밴드, 마지막 2.4초는 채널 홍보 + 댓글 [키티장난감] 유도.",
    },
}


def main() -> int:
    pack = json.loads(PACK.read_text(encoding="utf-8"))
    items = {i["id"]: i for i in json.loads(DATA.read_text(encoding="utf-8"))["items"]}
    OUT.mkdir(parents=True, exist_ok=True)

    for piece in pack["pieces"]:
        pid = piece["id"]
        (OUT / (pid + ".caption.txt")).write_text(piece["caption"], encoding="utf-8")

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
        dur = "%.1f초" % (cuts * 2.4)
        meta = {
            "item_id": pid,
            "title": piece["title"],
            "author": "피어갓 · 갓소이",
            "recommended_slot": piece["recommended_slot"],
            "growth_score": piece["growth_score"],
            "growth_reason": piece["growth_reason"],
            "slides": cuts,
            "video": "%s.mp4 · 1080x1920 · 30fps · %s(2.4초 × %d컷) · H.264 + "
                     "무음 방지 앰비언트 오디오(--ambient 0.05) · 커버 %s-cover.jpg"
                     % (pid, dur, cuts, pid),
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
