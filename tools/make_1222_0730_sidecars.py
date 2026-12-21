#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-22 07:30 회차(확정 10종 테마 로테이션 · 신작 릴스 2편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-22-0730.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-22"

PIECE_ITEMS = {
    "pack-1222-0730-table": [
        ("cshop-chopsticks-bamboo-mashugumi-kitty", "헬로키티 마슈구미 젓가락 3P · 크리에이터샵"),
        ("cshop-chopsticks-big-ribbon", "헬로키티 빅리본 젓가락세트 · 크리에이터샵"),
        ("ohou-kitty-cutlery-set", "보퀴진 산리오 헬로키티 수저세트+수저받침 · 오늘의집"),
    ],
    "pack-1222-0730-golf": [
        ("cshop-cap-baseball-kitty", "헬로키티 여성 야구모자 (넓은챙 캐주얼 캡) · 크리에이터샵"),
        ("cshop-golf-tee-hello-kitty", "헬로키티 에어로 스파크티 3개 · 크리에이터샵"),
        ("cp-kitty-straw-tumbler-500", "산리오 빨대 보온보냉 텀블러 500ml (헬로키티) · 쿠팡"),
    ],
}

CHANNEL = {
    "coupang": "쿠팡파트너스",
    "ohou": "오늘의집 제휴 직링크",
    "naver": "네이버 쇼핑커넥트(크리에이터샵)",
}

META_EXTRA = {
    "pack-1222-0730-table": {
        "design_theme": "journal_press",
        "design_theme_label": "⑩ 저널 헤드라인 (journal_press)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 마슈구미 젓가락 3P — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴이 들어간 대나무젓가락 3P 세트 · 실물 사진(600×600) · 상품명 원문 '헬로키티 마슈구미 대나무젓가락 16cm 3p세트' · 12/16 22:00 회차 이후 재사용",
            "헬로키티 빅리본 젓가락세트 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 핑크 체크 케이스에 빅리본 헬로키티가 들어간 슬라이드 젓가락세트 · 실물 사진(600×600) · 12/19 04:00·12/21 04:00 회차 이후 재사용",
            "보퀴진 산리오 헬로키티 수저세트+수저받침 — 오늘의집 제휴 직링크 · 수저+젓가락+도자기 수저받침 구성(수저 304스테인레스) · 실물 사진(1000×1000) · 12/16 22:00·12/19 07:30·12/21 04:00 회차 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 빅리본 젓가락세트 케이스의 작은 곰은 헬로키티의 친구 타이니첨 · 수저 사진의 '© 25 SANRIO'·'HELLO KITTY' 문구는 상품에 인쇄된 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "크리에이터샵·오늘의집 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-22 07:30 확인",
        "revision_note": "2026-12-22 07:30 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑩ 저널 헤드라인). '키티수저' 새 축 — 마슈구미 젓가락 3P·빅리본 젓가락세트·수저세트+수저받침. 직전 04:00 회차(키티헤어케어·키티세안·키티책상·키티데스크셋업·키티보온·키티화장품파우치)와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "저널 헤드라인(⑩) — 오프화이트(#FAF9F6) 지면 · 굵은 상하 더블 라인 · 신문 헤드라인형 명사 제목 · 실사 컷. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티수저] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1222-0730-golf": {
        "design_theme": "fullbleed_lookbook",
        "design_theme_label": "② 풀블리드 룩북 (fullbleed_lookbook)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 여성 야구모자 (넓은챙 캐주얼 캡) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 화이트 크라운·레드 챙에 헬로키티 자수가 들어간 넓은챙 야구모자 · 실물 사진(1440×1920) · 12/21 19:30 회차 이후 재사용",
            "헬로키티 에어로 스파크티 3개 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 다이야골프 헬로키티 에어로 스파크티(기능성 세미롱) 3개 세트 · 실물 사진(800×843) · 첫 릴스 사용 · 상품명 원문 '(다이야골프) 헬로키티 에어로 스파크티 기능성 세미롱 일본골프티꽂이 79mm 3개'",
            "산리오 빨대 보온보냉 텀블러 500ml (헬로키티) — 쿠팡파트너스 제휴 링크 · 헬로키티 일러스트가 들어간 500ml 빨대형 보온보냉 텀블러 · 실물 사진(492×492) · 12/15 19:00·12/20 07:30 회차 이후 재사용",
            "사진 캐릭터 확인 — 세 상품 모두 헬로키티 단일 캐릭터 · 야구모자 자수·스파크티 패키지의 헬로키티(골프 바이저 차림)·텀블러 일러스트 모두 헬로키티 · 스파크티 사진의 'AERO SPARK'·'DAIYA GOLF' 로고는 상품 패키지·브랜드 표기 · 텀블러 사진의 '© 2025 SANRIO CO., LTD.' 문구는 상품 사진 표기 · 쿠로미·마이멜로디 등 다른 산리오 캐릭터·판매처 워터마크 없음",
        ],
        "source": "크리에이터샵·쿠팡 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-22 07:30 확인",
        "revision_note": "2026-12-22 07:30 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ② 풀블리드 룩북). '키티골프' 새 축 — 야구모자·에어로 스파크티 3개·빨대 보온보냉 텀블러 500ml. 에어로 스파크티는 첫 릴스 사용. 직전 04:00 회차와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "풀블리드 룩북(②) — 화면을 100% 채운 실사 · 얇은 상하 스크림 · 화이트 산세리프 타이포. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티골프] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
