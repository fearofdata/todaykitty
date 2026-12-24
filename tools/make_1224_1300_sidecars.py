#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-24 13:00 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-24-1300.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-24"

PIECE_ITEMS = {
    "pack-1224-1300-sticker": [
        ("cshop-sticker-binder-candy-bongbong", "헬로키티 캔디 봉봉 스티커 바인더 · 크리에이터샵"),
        ("cshop-sticker-bongbong-drop", "키티 핑크 봉봉 드롭 스티커 · 크리에이터샵"),
        ("cshop-sticker-diary-kitty", "산리오 키티 다이어리 스티커 · 크리에이터샵"),
    ],
    "pack-1224-1300-homewear": [
        ("cshop-pajama-long-white-kitty", "화이트 헬로키티 긴팔 잠옷 세트 · 크리에이터샵"),
        ("cshop-socks-orange-kitty-riseall", "라이즈올5 헬로키티 여성 양말 (오렌지) · 크리에이터샵"),
        ("gmarket-kitty-clover-cushion-blanket", "헬로키티 캐릭터 네잎클로버 쿠션 담요 161564 · G마켓"),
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
    "pack-1224-1300-sticker": {
        "design_theme": "soft_ivory",
        "design_theme_label": "⑧ 소프트 아이보리 에디트 (soft_ivory)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 캔디 봉봉 스티커 바인더 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 캔디·봉봉 스티커를 모아 꾸미는 핑크 스티커 바인더 · 똑딱이 버튼 · 실물 사진(640×640) · 12.19 등록",
            "키티 핑크 봉봉 드롭 스티커 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴·리본·캔디 모양이 입체로 들어간 3D 드롭 스티커 · 실물 사진(800×800) · 12.12 등록",
            "산리오 키티 다이어리 스티커 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 방수 다꾸 스티커 60매+3매(포장 표기 '60枚+3枚') · 포장 표기 '防水/不留痕' · 실물 사진(800×800) · 12.12 등록",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 다이어리 스티커의 작은 곰돌이는 테디베어 일러스트 · 'CANDY BONBON'·'© 2025 SANRIO'는 상품 자체 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
            "제외 후보 — 산리오 캐릭터즈 다꾸 스티커·산리오 다꾸 스티커 세트·산리오 팝 스티커 20P·아원츄 탑꾸 스티커(다캐릭터) · 헬로키티 미니 원형 씰 스티커('Green' 표기·488×442) · 산리오 글리터 PVC 클리어 파우치(다캐릭터)",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-24 13:00 확인",
        "revision_note": "2026-12-24 13:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑧ 소프트 아이보리 에디트). 크리에이터샵 헬로키티 봉봉 스티커 3종으로 '키티봉봉스티커' 새 축. 직전 07:30 회차 마지막 편 테마 ⑨ 카탈로그 인덱스(catalog_index) 연속 사용과 07:30의 ④ 아카이브 필름(archive_film)을 피했다. 12-24 01:00·04:00·07:30 사용 상품·키워드(키티패션·키티사각파우치·키티문구선물·키티데스크소품·키티대용량파우치·키티이중파우치·키티블라인드·키티그립톡·키티폰소품·키티아침루틴)와 겹치지 않는다.",
        "production_note": "소프트 아이보리 에디트(⑧) — 연한 아이보리·블러쉬 단색(#FDF7F8) 바탕 · 버건디·차콜 타이포 · 직각 사진 컷. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티봉봉스티커] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1224-1300-homewear": {
        "design_theme": "editorial_white",
        "design_theme_label": "① 매거진 에디토리얼 (editorial_white)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "화이트 헬로키티 긴팔 잠옷 세트 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 화이트 바탕에 헬로키티 얼굴과 리본 패턴이 가득한 긴팔 잠옷 세트 · 실물 사진(600×600) · 12.21 등록",
            "라이즈올5 헬로키티 여성 양말 (오렌지) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 프린트가 들어간 오렌지 컬러 여성 양말 · 실물 사진(1000×1000) · 12.21 등록",
            "헬로키티 캐릭터 네잎클로버 쿠션 담요 161564 — G마켓 제휴 링크 · 네잎클로버 모양 쿠션 안에 담요를 접어 넣는 쿠션 겸 담요 · 초록 체크에 헬로키티 얼굴 · 실물 사진(600×600) · G마켓 판매처 글루미_캐릭터몰",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터(양말의 작은 곰돌이는 테디베어 일러스트) · '© 22 SANRIO'·'Hello Kitty'는 상품 자체 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
            "제외 후보 — 헬로키티 소프트 사각 화장품 파우치 블랙(사진 안쪽 'BRUNCH BROTHER' 패치·innisfree 병 노출) · 산리오 실리콘 동전 지갑(비닐 포장·배경 어두움) · 헬로키티 서머 데이즈 바스타올(좌상단 '바스 타올' 배지) · 헬로키티 미니 파우치 키링(600×600·배경 인형) · 씨플 헬로키티 욕실화·사무실 방석(쿠팡 저해상도)",
        ],
        "source": "네이버 크리에이터샵·G마켓 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-24 13:00 확인",
        "revision_note": "2026-12-24 13:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ① 매거진 에디토리얼). 헬로키티 홈웨어 3종(잠옷·양말·쿠션 담요)으로 '키티홈웨어' 새 축. 직전 07:30 회차 마지막 편 테마 ⑨ 카탈로그 인덱스(catalog_index) 연속 사용과 07:30의 ④ 아카이브 필름(archive_film)을 피했다. 12-24 01:00·04:00·07:30 사용 상품·키워드와 겹치지 않는다.",
        "production_note": "매거진 에디토리얼(①) — 화이트 바탕 · 얇은 헤어라인 · 세리프 제목 · 큰 무테두리 실사. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티홈웨어] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
