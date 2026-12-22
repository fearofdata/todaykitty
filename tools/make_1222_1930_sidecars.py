#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-22 19:30 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-22-1930.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-22"

PIECE_ITEMS = {
    "pack-1222-1930-sticker": [
        ("cshop-sticker-diary-deco-kitty", "헬로키티 다이어리 꾸미기 스티커 · 크리에이터샵"),
        ("cshop-sticker-deco-riseall", "라이즈올5 헬로키티 데코 스티커 · 크리에이터샵"),
        ("cshop-sticker-diary-kitty", "산리오 키티 다이어리 스티커 · 크리에이터샵"),
    ],
    "pack-1222-1930-toy": [
        ("cshop-keyring-keycap-3d-clicker", "산리오 헬로키티 피규어 키캡 키링 3D 클리커 2구 · 크리에이터샵"),
        ("cshop-figure-monitor-flokey", "산리오 모니터 플로키 미니 피규어 · 크리에이터샵"),
        ("cshop-figure-rainbowcandy-blindbox", "탑토이 헬로키티 레인보우캔디 블라인드 랜덤박스 · 크리에이터샵"),
    ],
}

CHANNEL = {
    "coupang": "쿠팡파트너스",
    "ohou": "오늘의집 제휴 직링크",
    "naver": "네이버 쇼핑커넥트(크리에이터샵)",
}

META_EXTRA = {
    "pack-1222-1930-sticker": {
        "design_theme": "archive_film",
        "design_theme_label": "④ 아카이브 필름 (archive_film)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 다이어리 꾸미기 스티커 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 핑크 체크 시트 2종에 헬로키티 캐릭터가 가득한 공식굿즈 학용품 다꾸 스티커(일본 정품 문구) · 실물 사진(1000×1000) · 2026-12-22 10:20 크리에이터샵 신규 등록 · 첫 릴스 사용",
            "라이즈올5 헬로키티 데코 스티커 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 다이어리·폰·키캡에 붙이는 데코 스티커(아이스티커) · 실물 사진(1000×1000) · 12-20 19:30 회차(키티신년) 이후 재사용",
            "산리오 키티 다이어리 스티커 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 방수 재질에 헬로키티와 타이니참이 담긴 다꾸 스티커 · 실물 사진(800×800) · 12-20 19:30 회차(키티신년) 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터(함께 그려진 곰은 헬로키티의 친구 타이니참) · 스티커 시트의 'HELLO KITTY' 문구는 상품 인쇄 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-22 19:30 확인",
        "revision_note": "2026-12-22 19:30 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ④ 아카이브 필름). '키티스티커' 새 축 — 헬로키티 다이어리 꾸미기 스티커(12.22 크리에이터샵 신규 1종)·라이즈올5 헬로키티 데코 스티커·산리오 키티 다이어리 스티커. 직전 13:00 회차(키티양치·키티가방고리)와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "아카이브 필름(④) — 크림 종이(#F4F1EA) · 화이트 인화 사진 프레임 · 감성 세리프 + 모노 캡션. 5컷(표지 + 상품 3 + 'END OF ROLL — SAVE IT' 목차 + 댓글 [키티스티커] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1222-1930-toy": {
        "design_theme": "mono_black",
        "design_theme_label": "⑥ 모노 블랙 럭셔리 (mono_black)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "산리오 헬로키티 피규어 키캡 키링 3D 클리커 2구 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 누르면 딸깍 소리가 나는 헬로키티 3D 클리커 피규어 키캡 키링 2구 · 실물 사진(1000×1000) · 12-19 22:00 회차(키티키캡) 이후 재사용",
            "산리오 모니터 플로키 미니 피규어 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 모니터에 기대 앉은 교복 헬로키티 미니 피규어 · 실물 사진(800×800) · 12-20 01:00 회차(키티장난감) 이후 재사용",
            "탑토이 헬로키티 레인보우캔디 블라인드 랜덤박스 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 탑토이 레인보우캔디 시리즈 블라인드 랜덤박스 1개 · 실물 사진(1000×1000) · 12-19 19:30 회차(키티인형) 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 키보드 키캡 사진의 영문 키캡 각인은 키보드 자체 표기 · 블라인드박스 사진의 'TOP TOY'·'HELLO KITTY'는 상품 브랜드 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "네이버 크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-22 19:30 확인",
        "revision_note": "2026-12-22 19:30 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑥ 모노 블랙 럭셔리). '키티토이' 새 축 — 헬로키티 피규어 키캡 키링 3D 클리커 2구·모니터 플로키 미니 피규어·탑토이 레인보우캔디 블라인드 랜덤박스. 직전 13:00 회차(키티양치·키티가방고리)와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "모노 블랙 럭셔리(⑥) — 매트 블랙(#111111) · 얇은 실버/화이트 라인 · 갤러리 컷 실사. 5컷(표지 + 상품 3 + 'GALLERY — INDEX' 목차 + 댓글 [키티토이] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
