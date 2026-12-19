#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-20 07:30 회차(릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

렌더가 만든 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-20-0730.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-20"

PIECE_ITEMS = {
    "pack-1220-0730-water": [
        ("cp-kitty-straw-tumbler-500", "빨대 보온보냉 텀블러 500ml (헬로키티) · 쿠팡"),
        ("cshop-tumbler-steel-350-kitty", "이중 스텐 텀블러 350ml (헬로키티 얼굴 뚜껑) · 네이버(크리에이터샵)"),
        ("cshop-cup-straw-kitty-250", "컵앤스트로 250ml (뚜껑·손잡이·빨대) · 네이버(크리에이터샵)"),
    ],
    "pack-1220-0730-vanity": [
        ("cp-sanrio-diary-mirror-comb", "다이어리 거울 빗 세트 (헬로키티 세트) · 쿠팡"),
        ("cp-sanrio-hair-brush", "헬로키티 입체 헤어브러쉬 · 쿠팡"),
        ("cp-kitty-ribbon-hairpin", "헬로키티 리본 머리핀 (사이드 헤어클립) · 쿠팡"),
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
    "pack-1220-0730-water": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 제휴 직링크와 실물 사진을 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "산리오 빨대 보온보냉 텀블러 500ml (헬로키티) — 쿠팡파트너스 제휴 링크 · 500ml 빨대형 보온보냉 텀블러 · 12/15 회차 이후 재사용",
            "헬로키티 이중 스텐 텀블러 350ml — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴 뚜껑 · 12/17 회차 이후 재사용",
            "헬로키티 컵앤스트로 250ml — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 뚜껑·손잡이·빨대가 함께 있는 250ml 빨대컵 · 12/17 회차 이후 재사용",
            "사진 3장 모두 헬로키티 단일 캐릭터 확인(쿠로미·마이멜로디 등 다른 산리오 캐릭터 혼입 없음)",
        ],
        "source": "쿠팡·크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-20 07:30 확인",
        "revision_note": "2026-12-20 07:30 회차 신규 제작. '키티물통' 새 축 — 빨대 텀블러 500ml(12/15 이후 재사용)·이중 스텐 텀블러 350ml(12/17 이후 재사용)·컵앤스트로 250ml(12/17 이후 재사용). 12/20 01:00(키티인테리어·키티장난감)·04:00 6편(키티선물·키티집들이·키티독서·키티공부방·키티외출·키티보습) 및 12/19 키티텀블러·키티홈카페 편과 키워드·구성이 겹치지 않는다. 후보였던 헬로키티 원터치 어깨끈 물통 480ml은 사진에 마이멜로디·쿠로미가 함께 담겨 있어 제외했다.",
        "production_note": "classic — 표지(0초) 프레임을 먼저 완성하고 사진 레이어만 천천히 당김. 자막·로고·todaykitty.kr 배지는 고정(--static-overlays·--hub-badge). 첫 화면 '겨울 물통' 칩과 '쿠팡·네이버 판매' 밴드, 마지막 2.4초는 채널 홍보 + 댓글 [키티물통] 유도.",
    },
    "pack-1220-0730-vanity": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 제휴 직링크와 실물 사진을 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "산리오 다이어리 거울 빗 세트 — 쿠팡파트너스 제휴 링크 · 헬로키티 얼굴 손거울·빗 세트 · 12/16 회차 이후 재사용",
            "산리오 헬로키티 입체 헤어브러쉬 — 쿠팡파트너스 제휴 링크 · 헬로키티 얼굴 입체 장식 헤어브러쉬 · 12/18 회차 이후 재사용",
            "헬로키티 리본 머리핀 — 쿠팡파트너스 제휴 링크 · 헬로키티 얼굴과 리본 장식 사이드 헤어클립 · 12/18 회차 이후 재사용",
            "사진 3장 모두 헬로키티 단일 캐릭터 확인(쿠로미·마이멜로디 등 다른 산리오 캐릭터 혼입 없음)",
        ],
        "source": "쿠팡 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-20 07:30 확인",
        "revision_note": "2026-12-20 07:30 회차 신규 제작. '키티화장대' 새 축 — 거울 빗 세트(12/16 이후 재사용)·입체 헤어브러쉬(12/18 이후 재사용)·리본 머리핀(12/18 이후 재사용). 12/18 키티헤어 편(헤어브러쉬·리본머리핀·접이식거울빗)과 상품 2종이 겹치지만 '화장대' 테마·키워드·훅과 3종 구성(다이어리 거울 빗 세트·헤어브러쉬·리본 머리핀)은 새롭다. 후보였던 키티 머리끈 수납함 2개 세트는 사진 속 머리끈에 쿠로미가 보여 제외했다.",
        "production_note": "dynamic_zoom — 후킹 컷 사진 타일마다 줌인·줌아웃을 번갈아 주고 자막·로고·주소는 고정. 첫 화면 '화장대 소품' 칩과 '쿠팡 판매' 밴드, 마지막 컷 채널 홍보·댓글 [키티화장대] 유도.",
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
