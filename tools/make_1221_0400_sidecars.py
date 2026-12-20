#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-21 04:00 회차(확정 10종 테마 로테이션 · 3토픽 × 토픽별 2편 = 신작 릴스 6편) — 릴스 사이드카(캡션·meta) 생성.

`<id>.caption.txt` 와 `<id>.meta.json` 을 만든다(인스타 발행 대기실용).
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-21-0400.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-21"

PIECE_ITEMS = {
    "pack-1221-0400-lights": [
        ("cp-kitty-peekaboo-lamp", "헬로키티 빼꼼 탁상 무드등 · 쿠팡"),
        ("cp-kitty-moodlight-tv", "키티 TV 오브제 무드등 · 쿠팡"),
        ("ohou-kitty-keycap-lamp", "산리오 헬로키티 키캡 무드등 조명 · 오늘의집"),
    ],
    "pack-1221-0400-deco": [
        ("cp-kitty-flower-vase-figure", "티류으스 키티 화병 피규어 오브제 · 쿠팡"),
        ("cp-kitty-digital-clock", "산리오 디지털 탁상시계 (헬로키티) · 쿠팡"),
        ("cp-rokiki-kitty-rug", "Rokiki 키티 침대 카펫 · 쿠팡"),
    ],
    "pack-1221-0400-table": [
        ("ohou-kitty-coral-tri-plate", "코렐 헬로키티 애플가든 삼절접시 22cm · 오늘의집"),
        ("ohou-kitty-bread-plate-mug", "보프렌즈 헬로키티 식빵 플레이트 앤 머그세트 · 오늘의집"),
        ("cshop-mug-face-240-red", "헬로키티 얼굴머그컵 240ml (레드) · 크리에이터샵"),
    ],
    "pack-1221-0400-lunch": [
        ("cshop-lunchbox-kitty", "헬로키티 도시락통 · 크리에이터샵"),
        ("cshop-chopsticks-big-ribbon", "헬로키티 빅리본 젓가락세트 · 크리에이터샵"),
        ("ohou-kitty-cutlery-set", "보퀴진 산리오 헬로키티 수저세트+수저받침 · 오늘의집"),
    ],
    "pack-1221-0400-phonecase": [
        ("cshop-case-iphone16-pro-kitty", "아이폰16 프로 케이스 (헬로키티) · 크리에이터샵"),
        ("cshop-case-card-magsafe-kitty", "빼꼼 키티 맥세이프 카드지갑 케이스 · 크리에이터샵"),
        ("cp-tyreus-kitty-glass-film", "TYREUS 키티 잠금화면 강화유리 필름 · 쿠팡"),
    ],
    "pack-1221-0400-apple": [
        ("cp-kitty-watch-strap", "밴드톡 애플워치 키티 스트랩 세트 · 쿠팡"),
        ("cp-kitty-watch-dock", "키티 애플워치 충전 거치대 · 쿠팡"),
        ("cshop-case-airpods-kitty-keyring", "키티 에어팟 케이스 (프로3·전기종 키링 세트) · 크리에이터샵"),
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
    "pack-1221-0400-lights": {
        "design_theme": "dual_spread",
        "design_theme_label": "⑦ 2단 매거진 스프레드 (dual_spread)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 빼꼼 탁상 무드등 — 쿠팡파트너스 제휴 링크 · 상자에서 헬로키티가 빼꼼 나온 탁상 무드등 · 실리콘 터치·리모컨 · 12/18 회차 이후 재사용",
            "키티 TV 오브제 무드등 — 쿠팡파트너스 제휴 링크 · 레트로 TV 모양 안에 키티 방이 들어간 핑크 오브제 무드등 · 12/18 회차 이후 재사용",
            "산리오 헬로키티 키캡 무드등 조명 — 오늘의집 제휴 직링크 · 키보드 키캡 모양의 작은 무드등 · 12/19 회차 이후 재사용",
            "사진 3장 모두 헬로키티 단일 캐릭터 중심(쿠로미·마이멜로디 등 다른 산리오 캐릭터 없음)",
        ],
        "source": "쿠팡·오늘의집 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-21 04:00 확인",
        "revision_note": "2026-12-21 04:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑦ 2단 매거진 스프레드). 토픽 ① 겨울밤 방꾸밈 첫째 편 — '키티조명' 새 축(빼꼼 탁상 무드등·TV 오브제 무드등·키캡 무드등). 직전 01:00 회차(④ 아카이브 필름·⑥ 모노 블랙 럭셔리, 키티프리미엄·키티실용템)와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "2단 매거진 스프레드(⑦) — 상단 실사 55%(1080×1040) + 하단 화이트 텍스트 블록 45% · 왼쪽 큰 넘버 01~03과 오른쪽 명사형 설명 · 세리프 제목. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티조명] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1221-0400-deco": {
        "design_theme": "journal_press",
        "design_theme_label": "⑩ 저널 헤드라인 (journal_press)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "티류으스 키티 화병 피규어 오브제 — 쿠팡파트너스 제휴 링크 · 헬로키티가 꽃병을 든 피규어 오브제 · 12/20 13:00 이후 재사용",
            "산리오 디지털 탁상시계 (헬로키티) — 쿠팡파트너스 제휴 링크 · 무소음 디지털 탁상시계 · 빨간 아치형 헬로키티 · 12/18 회차 이후 재사용",
            "Rokiki 키티 침대 카펫 — 쿠팡파트너스 제휴 링크 · 헬로키티 얼굴 모양 플러시 매트 카펫 · 12/18 회차 이후 재사용",
            "사진 3장 모두 헬로키티 단일 캐릭터 중심(시계 옆 작은 곰은 헬로키티의 친구 타이니첨)",
        ],
        "source": "쿠팡 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-21 04:00 확인",
        "revision_note": "2026-12-21 04:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑩ 저널 헤드라인). 토픽 ① 겨울밤 방꾸밈 둘째 편 — '키티방꾸밈' 새 축(화병 피규어·디지털 탁상시계·침대 카펫). 같은 토픽 앞 편(키티조명)과 상품 겹침 없음. 직전 01:00 회차와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "저널 헤드라인(⑩) — 오프화이트(#FAF9F6) 바탕 · 굵은 상하 더블 라인 · 신문 헤드라인형 명사 제목 · 실사 컷. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티방꾸밈] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1221-0400-table": {
        "design_theme": "editorial_white",
        "design_theme_label": "① 매거진 에디토리얼 (editorial_white)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "코렐 헬로키티 애플가든 삼절접시 22cm — 오늘의집 제휴 직링크 · 헬로키티 얼굴이 들어간 코렐 22cm 삼절접시 · 첫 릴스 사용",
            "보프렌즈 헬로키티 식빵 플레이트 앤 머그세트 — 오늘의집 제휴 직링크 · 식빵 모양 접시와 머그컵 2피스 세트 · 오늘의집 단독 · 12/19 07:30 회차 이후 재사용",
            "헬로키티 얼굴머그컵 240ml (레드) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴 모양 머그컵 240ml · 레드 · 12/20 04:00 회차 이후 재사용",
            "사진 3장 모두 헬로키티 단일 캐릭터 중심(쿠로미·마이멜로디 등 다른 산리오 캐릭터 없음)",
        ],
        "source": "오늘의집·크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-21 04:00 확인",
        "revision_note": "2026-12-21 04:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ① 매거진 에디토리얼). 토픽 ② 겨울 식탁 첫째 편 — '키티한상' 새 축(코렐 애플가든 삼절접시·식빵 플레이트 앤 머그세트·얼굴머그컵). 직전 01:00 회차와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "매거진 에디토리얼(①) — 화이트(#FFFFFF) 바탕 · 얇은 헤어라인 · 세리프 대형 제목 · 큰 무테두리 실사. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' 목차 + 댓글 [키티한상] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1221-0400-lunch": {
        "design_theme": "split_collage",
        "design_theme_label": "③ 스플릿 3분할 콜라주 (split_collage)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 도시락통 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티 얼굴 모양 뚜껑의 360ml 1단 도시락통 · 12/18 07:30 회차 이후 재사용",
            "헬로키티 빅리본 젓가락세트 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 헬로키티와 빅리본이 들어간 케이스의 젓가락세트 · 12/19 04:00 회차 이후 재사용",
            "보퀴진 산리오 헬로키티 수저세트+수저받침 — 오늘의집 제휴 직링크 · 헬로키티 수저와 수저받침이 함께 들어 있는 세트 · 12/19 07:30 회차 이후 재사용",
            "사진 3장 모두 헬로키티 단일 캐릭터 중심(도시락 사진의 작은 픽은 산리오 캐릭터가 아닌 도시락 장식용 핀)",
        ],
        "source": "크리에이터샵·오늘의집 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-21 04:00 확인",
        "revision_note": "2026-12-21 04:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ③ 스플릿 3분할 콜라주). 토픽 ② 겨울 식탁 둘째 편 — '키티도시락' 새 축(도시락통·빅리본 젓가락세트·수저세트+수저받침). 같은 토픽 앞 편(키티한상)과 상품 겹침 없음. 직전 01:00 회차와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "스플릿 3분할 콜라주(③) — 직각 3컷 그리드(큰 칸 1 + 작은 칸 2) + 미니멀 직각 인덱스 태그 · 상품 컷 아래 썸네일 스트립. 5컷(표지 + 상품 3 + '한 번에 정리한 3종' 마무리 + 댓글 [키티도시락] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1221-0400-phonecase": {
        "design_theme": "catalog_index",
        "design_theme_label": "⑨ 카탈로그 인덱스 (catalog_index)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "아이폰16 프로 케이스 (헬로키티) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 투명 바탕에 헬로키티 일러스트가 들어간 아이폰16 프로 케이스 · 12/18 19:30 회차 이후 재사용",
            "빼꼼 키티 맥세이프 카드지갑 케이스 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 카드지갑이 붙은 맥세이프 케이스 · 아이폰 17·16·15 기종 선택 · 12/20 13:00 회차 이후 재사용",
            "TYREUS 키티 잠금화면 강화유리 필름 — 쿠팡파트너스 제휴 링크 · 잠금화면에 키티 라인이 새겨진 강화유리 필름 · 아이폰17 프로맥스 · 12/18 19:30 회차 이후 재사용",
            "사진 3장 모두 헬로키티 단일 캐릭터 중심(카드지갑 케이스 사진의 작은 곰은 헬로키티의 친구 타이니첨)",
        ],
        "source": "크리에이터샵·쿠팡 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-21 04:00 확인",
        "revision_note": "2026-12-21 04:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ⑨ 카탈로그 인덱스). 토픽 ③ 키티 폰·애플 꾸밈 첫째 편 — '키티폰케이스' 새 축(아이폰16 프로 케이스·맥세이프 카드지갑 케이스·잠금화면 강화유리 필름). 직전 01:00 회차와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "카탈로그 인덱스(⑨) — 상단 스펙 인덱스 라인(ITEM / STORE / KEYWORD) + 큰 제품 컷 + 하단 요약 · 5컷(표지 + 상품 3 + '저장용 목차' 표 + 댓글 [키티폰케이스] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
    },
    "pack-1221-0400-apple": {
        "design_theme": "fullbleed_lookbook",
        "design_theme_label": "② 풀블리드 룩북 (fullbleed_lookbook)",
        "verified_facts": [
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "밴드톡 애플워치 키티 스트랩 세트 — 쿠팡파트너스 제휴 링크 · 밴드와 TPU 케이스가 함께 오는 애플워치 스트랩 세트 · 12/18 01:00 회차 이후 재사용",
            "키티 애플워치 충전 거치대 — 쿠팡파트너스 제휴 링크 · 헬로키티가 앉아 있는 책상 위 애플워치 충전 스탠드 · 12/18 01:00 회차 이후 재사용",
            "키티 에어팟 케이스 (프로3·전기종 키링 세트) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 에어팟 케이스와 키링이 함께 오는 헬로키티 에어팟 케이스 · 12/18 19:30 회차 이후 재사용",
            "사진 3장 모두 헬로키티 단일 캐릭터 중심(쿠로미·마이멜로디 등 다른 산리오 캐릭터 없음)",
        ],
        "source": "쿠팡·크리에이터샵 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-21 04:00 확인",
        "revision_note": "2026-12-21 04:00 회차 신규 제작 · 확정 10종 테마 로테이션(테마 ② 풀블리드 룩북). 토픽 ③ 키티 폰·애플 꾸밈 둘째 편 — '키티애플' 새 축(애플워치 스트랩 세트·애플워치 충전 거치대·에어팟 케이스). 같은 토픽 앞 편(키티폰케이스)과 상품 겹침 없음. 직전 01:00 회차와 테마·상품·키워드가 겹치지 않는다.",
        "production_note": "풀블리드 룩북(②) — 화면을 100% 채운 실사 · 얇은 상하 스크림 · 화이트 산세리프 타이포 · 마무리 컷은 블러 배경. 5컷(표지 + 상품 3 + '저장해 두고 천천히 골라 봐' + 댓글 [키티애플] 유도). 둥근 알약 배지 0 · 그라데이션 박스 0 · 텍스트·로고 고정, 확대는 사진 레이어에만.",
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
