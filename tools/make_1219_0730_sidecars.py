#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-19 07:30 회차(릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

렌더가 만든 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-19-0730.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-19"

PIECE_ITEMS = {
    "pack-1219-0730-kitchen": [
        ("ohou-kitty-bread-plate-mug", "식빵 플레이트&머그세트 · 접시 160×195mm·머그 270ml · 오늘의집 단독"),
        ("ohou-kitty-cutlery-set", "수저세트+수저받침 · 헬로키티 · 오늘의집"),
        ("cp-dainiz-cereal-bowl", "시리얼볼 (헬로키티) · 캐릭터 옵션 · 쿠팡"),
    ],
    "pack-1219-0730-winter": [
        ("cp-kitty-wool-muffler", "울 양모 목도리 · 헬로키티 자수 · 베이지·브라운·크림 · 쿠팡"),
        ("cp-atess-hand-cream-3", "핸드크림 3개 (체리블러쉬향 50ml) · 선물 박스 · 쿠팡"),
        ("cp-atess-sanrio-lipcare", "립케어 헬로키티 (4.5g × 2개) · 쿠팡"),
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
    "pack-1219-0730-kitchen": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 제휴 직링크와 실물 사진을 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "[오늘의집 단독] 보프렌즈 헬로키티 식기 식빵 플레이트 앤 머그세트 — 오늘의집 제휴 직링크 · 접시 160×195×22mm + 머그 270ml 2피스 · 식기세척기·전자레인지·오븐 사용 가능 · 12/16 회차 이후 재사용",
            "보퀴진 산리오 헬로키티 수저세트+수저받침 — 오늘의집 제휴 직링크 · 12/16 회차 이후 재사용",
            "데이니즈 산리오캐릭터즈 시리얼볼 — 쿠팡 제휴 직링크 · 헬로키티 옵션 · 12/16 회차 이후 재사용",
            "사진 3장 모두 헬로키티 단일 캐릭터 확인(다른 산리오 캐릭터·쿠로미 혼입 없음)",
        ],
        "source": "오늘의집·쿠팡 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-19 07:30 확인",
        "revision_note": "2026-12-19 07:30 회차 신규 제작. 직전 04:00 6편(키티다이어리·키티테크·키티사각파우치·키티동전지갑·키티텀블러·키티슬리퍼)·01:00 2편(키티인형키링·키티정리함)·전날 키워드와 겹치지 않는 '키티주방' 축. 오늘의집 단독 식빵 플레이트&머그세트·수저세트(12.16 이후 재사용) + 시리얼볼(12.16 이후 재사용).",
        "production_note": "classic — 표지(0초) 프레임을 먼저 완성하고 사진 레이어만 천천히 당김. 자막·로고·todaykitty.kr 배지는 고정(--static-overlays·--hub-badge). 첫 화면 '주방·아침 식탁' 칩과 '오늘의집·쿠팡 판매' 밴드, 마지막 2.4초는 채널 홍보 + 댓글 [키티주방] 유도.",
    },
    "pack-1219-0730-winter": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 제휴 직링크와 실물 사진을 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 울 양모 목도리 — 쿠팡 제휴 직링크 · 헬로키티 자수가 들어간 베이지·브라운·크림 목도리 · 12/16 회차 이후 재사용",
            "아텍스 헬로키티 핸드크림 3개 — 쿠팡 제휴 직링크 · 체리블러쉬향 50ml × 3개 + 선물 박스 · 12/17 회차 이후 재사용",
            "아텍스 산리오캐릭터즈 립케어 헬로키티 — 쿠팡 제휴 직링크 · 4.5g × 2개 · 12/17 회차 이후 재사용",
            "사진 3장 모두 헬로키티 단일 캐릭터 확인(다른 산리오 캐릭터·쿠로미 혼입 없음)",
        ],
        "source": "쿠팡 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-19 07:30 확인",
        "revision_note": "2026-12-19 07:30 회차 신규 제작. '키티겨울' 축 — 겨울 방한·보습 3종(울 양모 목도리·핸드크림 3개·립케어). 최근 04:00·01:00 회차와 상품·키워드 겹침 없음.",
        "production_note": "dynamic_zoom — 후킹 컷 사진 타일마다 줌인·줌아웃을 번갈아 주고 자막·로고·주소는 고정. 첫 화면 todaykitty.kr 배지 + '쿠팡 판매' 밴드, 마지막 컷 채널 홍보·댓글 [키티겨울] 유도.",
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
