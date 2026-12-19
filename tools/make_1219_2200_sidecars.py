#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-19 22:00 회차(릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

렌더가 만든 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-19-2200.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-19"

PIECE_ITEMS = {
    "pack-1219-2200-doll": [
        ("cshop-doll-princess-keyring", "DIY 드레스 헬로키티 프린세스 인형 키링 · 화이트·블랙 · 크리에이터샵 등록 (12.17 확인)"),
        ("cshop-keyring-wood-tanning-kitty", "우드 소재 태닝키티 인형 키링 · 열쇠고리·백참 (12.17 확인)"),
        ("cp-kitty-mandu-cushion", "티류으스 키티 만두쿠션 캐릭터 베개 · 침대·소파 등쿠션"),
    ],
    "pack-1219-2200-keycap": [
        ("cshop-keyring-keycap-3d-clicker", "헬로키티 피규어 키캡 키링 3D 클리커 딸깍이 2구 · 12.19 크리에이터샵 신규 등록"),
        ("ohou-kitty-keycap-lamp", "키캡 모양 무드등 조명 단품 · 로이체 정품 · 오늘의집 판매"),
        ("cp-kitty-pixel-deskmat", "산리오 캐릭터즈 픽셀 데스크 장패드 헬로키티 1개 · 쿠팡 판매"),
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
    "pack-1219-2200-doll": {
        "verified_facts": [
            "세 상품 모두 확보해 둔 제휴 직링크(쿠팡파트너스·네이버 쇼핑커넥트)와 실물 사진을 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 프린세스 인형 키링 — DIY 드레스 헬로키티 프린세스 인형 키링 · 화이트·블랙 · 크리에이터샵 등록 상품",
            "우드 태닝키티 인형 키링 — 우드 소재 태닝키티 인형 키링 · 열쇠고리·백참(원문: 키티 인형 키링 우드 태닝키티 열쇠고리 묵주 키홀더 백참)",
            "키티 만두 쿠션 베개 — 티류으스 키티 만두쿠션 캐릭터 베개 · 침대·소파 등쿠션 · 쿠팡 판매",
            "사진 3장 모두 헬로키티 단일 캐릭터 확인(쿠로미 등 다른 산리오 캐릭터 혼입 없음)",
        ],
        "source": "네이버 크리에이터샵(오늘의키티)·쿠팡 상품 정보와 확보한 제휴 링크 · 2026-12-19 22:00 확인",
        "revision_note": "2026-12-19 22:00 회차 신규 제작. 오늘 14편(키티인형키링·키티정리함·키티다이어리·키티테크·키티사각파우치·키티동전지갑·키티텀블러·키티슬리퍼·키티주방·키티겨울·키티복주머니·키티화장품·키티산타·키티가방)과 전날 키워드 어느 것과도 겹치지 않는 '인형·쿠션' 축 · 새 키워드 키티인형.",
        "production_note": "dynamic_zoom — 표지(0초) 프레임을 먼저 완성하고 사진 레이어마다 줌인·줌아웃을 번갈아 적용. 자막·로고·todaykitty.kr 배지는 고정(--static-overlays·--hub-badge). 첫 화면 '인형·쿠션' 칩과 '쿠팡·네이버 판매' 밴드, 마지막 2.4초는 채널 홍보 + 댓글 [키티인형] 유도.",
    },
    "pack-1219-2200-keycap": {
        "verified_facts": [
            "세 상품 모두 확보해 둔 제휴 직링크(쿠팡파트너스·오늘의집·네이버 쇼핑커넥트)와 실물 사진을 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "산리오 헬로키티 피규어 키캡 키링 3D 클리커 2구 — 헬로키티 피규어 키캡 키링 3D 클리커 딸깍이 2구 · 12.19 크리에이터샵 신규 등록",
            "산리오 헬로키티 키캡 무드등 조명 — 키캡 모양 무드등 단품 · 로이체 정품 · 오늘의집·로이체 판매",
            "산리오 픽셀 데스크 장패드 (헬로키티) — 산리오 캐릭터즈 픽셀 데스크 장패드 헬로키티 1개 · 쿠팡 판매",
            "사진 3장 모두 헬로키티가 주인공인 구성 확인(쿠로미·마이멜로디 등 다른 산리오 캐릭터 혼입 없음 · 픽셀 장패드에는 헬로키티 옆에 작은 곰 그림이 함께 있음)",
        ],
        "source": "네이버 크리에이터샵(오늘의키티)·오늘의집·쿠팡 상품 정보와 확보한 제휴 링크 · 2026-12-19 22:00 확인",
        "revision_note": "2026-12-19 22:00 회차 신규 제작. 오늘 14편과 전날 키워드에 없는 새 키워드 키티키캡으로 '키캡·데스크' 축을 첫 정리. 12/19 신규 등록 피규어 키캡 키링 3D 클리커 2구·헬로키티 키캡 무드등·픽셀 데스크 장패드 3종.",
        "production_note": "classic — 표지(0초) 프레임을 먼저 완성하고 사진 레이어만 천천히 당김. 자막·로고·todaykitty.kr 배지는 고정(--static-overlays·--hub-badge). 첫 화면 '키캡·데스크' 칩과 '쿠팡·오늘의집·네이버 판매' 밴드, 마지막 2.4초는 채널 홍보 + 댓글 [키티키캡] 유도.",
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
