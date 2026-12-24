#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-25 01:00 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-25-0100.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-25"

PIECE_ITEMS = {
    "pack-1225-0100-table": [
        ("cshop-mug-square-dot-kitty", "헬로키티 사각 머그잔 (핑크·퍼플 도트) · 크리에이터샵"),
        ("ohou-kitty-cutlery-set", "보퀴진 산리오 헬로키티 수저세트+수저받침 · 오늘의집"),
        ("ohou-kitty-tissue-cover-red", "나라홈데코 산리오캐릭터즈 헬로키티 티슈커버 · 오늘의집"),
    ],
    "pack-1225-0100-winter": [
        ("cshop-blanket-flannel-nap-kitty", "헬로키티 플란넬 낮잠 담요 150×110cm (MTK402) · 크리에이터샵"),
        ("cshop-tumbler-one-touch-360", "헬로키티 원터치 텀블러 360ml · 크리에이터샵"),
        ("cshop-pouch-pvc-large-kitty", "헬로키티 PVC 대용량 파우치 · 크리에이터샵"),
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

# 크리에이터샵 경유(redirect) 링크 — 쇼핑커넥트 /affiliates/ 제휴가 아닌 링크는 정직하게 따로 표기
AFFILIATE_OVERRIDE = {}

META_EXTRA = {
    "pack-1225-0100-table": {
        "design_theme": "catalog_index",
        "design_theme_label": "⑨ 카탈로그 인덱스 (catalog_index)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 사각 머그잔 (핑크·퍼플 도트) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 핑크 얼굴에 퍼플 도트 장식, 블루 손잡이 사각 머그잔 · 실물 사진(1000×1000) · 12.21 등록",
            "보퀴진 산리오 헬로키티 수저세트+수저받침 — 오늘의집 제휴 링크 · 수저·젓가락·도자기 받침 3점 구성, 헬로키티 각인 수저 304스테인레스 · 실물 사진(1000×1000)",
            "나라홈데코 산리오캐릭터즈 헬로키티 티슈커버 — 오늘의집 제휴 링크 · 레드 리본을 단 헬로키티 얼굴 티슈커버 (레드클래식) · 실물 사진(800×800)",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 'HELLO KITTY'·'© 25 SANRIO'는 상품 자체 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
            "제외 후보 — 헬로키티 얼굴패치 파우치·헬로키티 실버 리본 퀼팅 파우치(사진 우상단 'Sanrio' 로고 오버레이) · 코렐 헬로키티 애플가든 삼절접시 22cm(오늘의집 403·판매정지)",
        ],
        "source": "네이버 크리에이터샵·오늘의집 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-25 01:00 확인",
        "revision_note": "2026-12-25 01:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑨ 카탈로그 인덱스). 크리에이터샵·오늘의집 헬로키티 식탁 소품 3종으로 '키티식탁소품' 새 축. 직전 22:00 회차 마지막 편 테마 ③ 스플릿 3분할 콜라주(split_collage) 연속 사용과 22:00의 ④ 아카이브 필름(archive_film)을 피했다. 12-24 사용 상품·키워드 16개(키티패션·키티사각파우치·키티문구선물·키티데스크소품·키티대용량파우치·키티이중파우치·키티블라인드·키티그립톡·키티폰소품·키티아침루틴·키티봉봉스티커·키티홈웨어·키티잡지부록·키티생활용품·키티보온병·키티여행파우치)와 겹치지 않는다.",
        "production_note": "카탈로그 인덱스(⑨) — 상단 스펙 인덱스 라인(ITEM/STORE/KEYWORD) · 큰 제품 컷 · 하단 요약(저장용 목차). 5컷(표지 + 상품 3 + 저장용 목차 + 댓글 [키티식탁소품] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1225-0100-winter": {
        "design_theme": "dual_spread",
        "design_theme_label": "⑦ 2단 매거진 스프레드 (dual_spread)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 플란넬 낮잠 담요 150×110cm (MTK402) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티가 집·자전거·스쿠터와 함께 그려진 플란넬 150×110cm 낮잠·무릎 담요 · 실물 사진(800×800) · 12.21 등록",
            "헬로키티 원터치 텀블러 360ml — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 한 손으로 여는 원터치 360ml 스텐 텀블러, 핑크·레드·화이트 3색 · 실물 사진(1000×1000) · 12.17 등록",
            "헬로키티 PVC 대용량 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴 패턴이 빼곡한 레드 PVC 대용량 화장품 파우치 · 실물 사진(800×800) · 12.15 등록",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터(텀블러 핑크의 작은 곰은 테디베어 일러스트) · 'Hello Kitty'·'HELLO KITTY'는 상품 자체 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
            "제외 후보 — 헬로키티 얼굴패치 파우치·헬로키티 실버 리본 퀼팅 파우치(사진 우상단 'Sanrio' 로고 오버레이) · 코렐 헬로키티 애플가든 삼절접시 22cm(오늘의집 403·판매정지)",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-25 01:00 확인",
        "revision_note": "2026-12-25 01:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑦ 2단 매거진 스프레드). 크리에이터샵 헬로키티 겨울 나들이 소품 3종으로 '키티겨울나들이' 새 축. 직전 22:00 회차 마지막 편 테마 ③ 스플릿 3분할 콜라주(split_collage) 연속 사용과 22:00의 ④ 아카이브 필름(archive_film)을 피했다. 12-24 사용 상품·키워드 16개와 겹치지 않는다.",
        "production_note": "2단 매거진 스프레드(⑦) — 상단 실사 55% + 하단 화이트 텍스트 블록(왼쪽 큰 넘버 + 오른쪽 설명). 5컷(표지 + 상품 3 + 저장용 목차 + 댓글 [키티겨울나들이] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
                "affiliate": AFFILIATE_OVERRIDE.get((pid, iid), CHANNEL[channel]),
            })

        extra = META_EXTRA[pid]
        cuts = 1 + len(prods) + 1
        durations = piece.get("reel_durations") or []
        video_desc = ("%s.mp4 · 1080x1920 · 30fps · 총 %.1f초(%.1f초 × %d컷) · H.264 + 무음 방지 앰비언트 오디오(--ambient 0.05) · 커버 %s-cover.jpg"
                      % (pid, sum(durations) if durations else 0.0,
                         (sum(durations) / len(durations)) if durations else 0.0, len(durations) or cuts, pid))
        meta = {
            "item_id": pid,
            "title": piece["title"],
            "author": "피어갓 · 갓소이",
            "recommended_slot": piece["recommended_slot"],
            "growth_score": piece["growth_score"],
            "growth_reason": piece["growth_reason"],
            "slides": cuts,
            "video": video_desc,
            "caption_file": pid + ".caption.txt",
            "dm_keyword": piece["dm_keyword"],
            "theme": piece["category"] + " (" + piece["subtitle"] + ")",
            "template": piece["reel_theme"],
            "reel_theme": piece["reel_theme"],
            "price_note": "2026-12-18 원칙에 따라 가격 미기재 — 판매처에서 확인",
            "products": prods,
            "verified_facts": extra["verified_facts"],
            "source": extra["source"],
            "revision_note": extra["revision_note"],
            "production_note": extra["production_note"],
            "design_theme": extra["design_theme"],
            "design_theme_label": extra["design_theme_label"],
        }
        (OUT / (pid + ".meta.json")).write_text(
            json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
        print("wrote", pid, "caption", len(piece["caption"]), "chars · products", len(prods))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
