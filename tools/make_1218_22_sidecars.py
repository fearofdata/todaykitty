#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 22:00 회차 — 릴스 사이드카(캡션·meta) 생성.

렌더가 만든 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-18-22.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-18"

PIECE_ITEMS = {
    "pack-1218-22-cardwallet": [
        ("cshop-wallet-card-hipop-kitty", "히팝 키티 카드지갑 · 맥세이프 · 네이버(크리에이터샵)"),
        ("cshop-wallet-card-heartpop-kitty", "하트팝 키티 카드지갑 · 맥세이프 · 네이버(크리에이터샵)"),
        ("cshop-wallet-card-cutie-kitty", "큐티 키티 범퍼 카드지갑 케이스 · 맥세이프 · 네이버(크리에이터샵)"),
        ("cshop-wallet-card-attention-kitty", "어텐션 그립톡 카드지갑 · 4종 중 선택 · 네이버(크리에이터샵)"),
    ],
    "pack-1218-22-minipouch": [
        ("cshop-pouch-50th-80s-black", "50주년 플랫 파우치 (80s 블랙) · 네이버(크리에이터샵)"),
        ("cshop-pouch-gold-charm-kitty", "골드참 파우치 · 블랙·레드 · 네이버(크리에이터샵)"),
        ("cshop-pouch-leopard-pink-jp", "레오파드 플러시 파우치 · 네이버(크리에이터샵)"),
        ("cshop-wallet-card-glitter-pvc", "글리터 PVC 클리어 파우치 · 네이버(크리에이터샵)"),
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
    "pack-1218-22-cardwallet": {
        "verified_facts": [
            "네 상품 모두 이전 회차에 확보해 둔 네이버 쇼핑커넥트(크리에이터샵) 제휴 직링크와 실물 사진을 그대로 사용(2026-12-18 링크 유효성만 확인)",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "산리오 히팝 키티 카드지갑 — 핑크 범퍼 카드지갑 · 헤드폰을 쓴 히팝 키티 · HELLO KITTY 로고 · 맥세이프",
            "산리오 하트팝 키티 카드지갑 — 하늘색 바탕 · 큰 하트 위 키티 얼굴 · 맥세이프",
            "산리오 큐티 키티 범퍼 카드지갑 케이스 — 핑크 바탕에 키티 얼굴이 반복되는 범퍼형 · 맥세이프",
            "산리오 어텐션 키티 그립톡 카드지갑 — 아크릴 그립톡이 달린 카드지갑 · 대표 사진은 키티·마이멜로디·쿠로미·시나모롤 4종 · 옵션에서 캐릭터 선택",
        ],
        "source": "네이버 크리에이터샵(오늘의키티) 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-18 22:00 확인",
        "revision_note": "2026-12-18 22:00 회차 신규 제작. 같은 날 이전 회차(키티헤어·키티충전·키티키보드·키티데스크·키티이불·키티방석·키티리스·키티파티·키티타월·키티키즈·키티머그·키티부록·키티방꾸·키티케이스)와 최근 키워드(놀이·여행·키링·홈카페·파우치·뷰티·지갑·피규어·필로우·다꾸·문구·콜라보·식기·폰꾸·방한·욕실·수납·다이어리·텀블러·인형)와 겹치지 않는 '키티 맥세이프 카드지갑' 축. 최근 2주 릴스에 쓰지 않은 상품만 배치. 12/17 13:00 지갑 편(동전지갑·포켓지갑·룸투어·하트투게더)과 12/18 19:30 케이스 편(아이폰·에어팟)과는 상품이 다르다.",
    },
    "pack-1218-22-minipouch": {
        "verified_facts": [
            "네 상품 모두 이전 회차에 확보해 둔 네이버 쇼핑커넥트(크리에이터샵) 제휴 직링크와 실물 사진을 그대로 사용(2026-12-18 링크 유효성만 확인)",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 50주년 파우치 (80s 블랙) — 검정 플랫 지퍼 파우치 · 50주년 로고와 'Hi there! What's new with you?' 문구 · 키티 라인 아트",
            "헬로키티 골드참 파우치 — 손잡이형 미니 파우치 · 골드 참 장식 · HELLO KITTY 로고 · 블랙·레드",
            "일본식 레오파드핑크 파우치 — 레오파드 무늬 플러시 파우치 · 앞면에 키티 얼굴과 리본",
            "산리오 글리터 PVC 클리어 파우치 — 반짝이는 글리터 PVC 지퍼 파우치 · 키티를 비롯한 산리오 캐릭터 프린트",
        ],
        "source": "네이버 크리에이터샵(오늘의키티) 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-18 22:00 확인",
        "revision_note": "2026-12-18 22:00 회차 신규 제작. 같은 날 이전 회차 및 최근 키워드와 겹치지 않는 '키티 미니 파우치' 축. 최근 2주 릴스에 쓰지 않은 상품만 배치. 12/17 07:00 파우치 편(메쉬 미니·PVC 대용량·별패턴·폼 핸들)과는 상품이 다르다.",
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
        meta = {
            "item_id": pid,
            "title": piece["title"],
            "author": "피어갓 · 갓소이",
            "recommended_slot": piece["recommended_slot"],
            "growth_score": piece["growth_score"],
            "growth_reason": piece["growth_reason"],
            "slides": 6,
            "video": "%s.mp4 · 1080x1920 · 30fps · 14.4초(2.4초 × 6컷) · H.264 + "
                     "무음 방지 앰비언트 오디오(--ambient 0.05) · 커버 %s-cover.jpg"
                     % (pid, pid),
            "caption_file": pid + ".caption.txt",
            "dm_keyword": piece["dm_keyword"],
            "theme": piece["category"] + " (" + piece["subtitle"] + ")",
            "template": piece["reel_template"],
            "price_note": "2026-12-18 원칙에 따라 가격 미기재 — 판매처에서 확인",
            "products": prods,
            "verified_facts": extra["verified_facts"],
            "source": extra["source"],
            "revision_note": extra["revision_note"],
        }
        (OUT / (pid + ".meta.json")).write_text(
            json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
        print("wrote", pid, "caption", len(piece["caption"]), "chars · products", len(prods))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
