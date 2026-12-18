#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-19 04:00 회차(하루 3토픽·토픽별 2편 = 6편) — 릴스 사이드카(캡션·meta) 생성.

렌더가 만든 mp4·cover·json 옆에 인스타 발행 대기실이 쓰는
`<id>.caption.txt` 와 `<id>.meta.json` 을 함께 만든다.
제휴 링크는 data.json 의 각 상품 레코드에서 그대로 읽는다(새로 만들지 않는다).
가격은 2026-12-18 원칙에 따라 기재하지 않는다 — meta 에도 금액을 넣지 않는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "insta-pack-2026-12-19-04.json"
DATA = ROOT / "data.json"
OUT = ROOT / "assets" / "reels" / "2026-12-19"

PIECE_ITEMS = {
    "pack-1219-04-diary": [
        ("cshop-2027-diary-kitty", "2027 키티 다이어리 (먼슬리) · 네이버(크리에이터샵)"),
        ("cp-motemote-sanrio-note-b5", "모트모트 B5 노트 · 40매 룰드 · 쿠팡"),
        ("seven-diary", "세븐일레븐 키티 다이어리 · 12.23 2차 재입고 · 쿠팡 대체 링크"),
    ],
    "pack-1219-04-tech": [
        ("cp-sanrio-palmrest-keyboard-mouse", "팜레스트 무선 콤보 (키보드+마우스) · 쿠팡"),
        ("cshop-griptok-bear-kitty-magsafe", "베어 키티 맥세이프 그립톡 · 네이버(크리에이터샵)"),
        ("cshop-griptok-bath-kitty-magsafe", "목욕 키티 맥세이프 그립톡 · 네이버(크리에이터샵)"),
    ],
    "pack-1219-04-pouch": [
        ("cshop-pouch-square-simple-2color", "심플 사각 파우치 2컬러 (레드·블랙) · 네이버(크리에이터샵)"),
        ("cshop-pouch-square-pattern-kitty", "패턴 사각 파우치 (레드·블랙) · 네이버(크리에이터샵)"),
        ("cp-sanrio-flat-pouch", "플랫 파우치 (체크) · 쿠팡"),
    ],
    "pack-1219-04-coin": [
        ("cshop-wallet-coin-silicone-kitty", "실리콘 동전지갑 (키티 얼굴·딸기) · 네이버(크리에이터샵)"),
        ("cshop-pouch-black-mesh-kitty", "블랙 메쉬 파우치 · 네이버(크리에이터샵)"),
        ("cshop-9090-kitty-can-badge", "9090girl 콜라보 캔뱃지 세트 · 네이버(크리에이터샵)"),
    ],
    "pack-1219-04-tumbler": [
        ("cp-sanrio-tumbler-700", "700ml 빨대 텀블러 (키티 토퍼) · 쿠팡"),
        ("cshop-tumbler-one-touch-360", "원터치 스텐 텀블러 360ml (핑크·레드·화이트) · 네이버(크리에이터샵)"),
        ("cshop-chopsticks-big-ribbon", "빅리본 젓가락세트 · 네이버(크리에이터샵)"),
    ],
    "pack-1219-04-home": [
        ("cshop-slipper-pwx-jenny-kitty", "제니 슬리퍼 (블랙·핑크·화이트) · 네이버(크리에이터샵)"),
        ("cp-kitty-body-pillow-blue", "블루 바디필로우 · 쿠팡"),
        ("cshop-cushion-face-red-classic", "얼굴쿠션 (레드클래식) · 네이버(크리에이터샵)"),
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
    "pack-1219-04-diary": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 제휴 직링크와 실물 사진을 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "2027년 키티 다이어리 (먼슬리) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 12.16 회차 이후 재사용",
            "모트모트 산리오캐릭터즈 노트 페이퍼 B5 — 쿠팡 제휴 링크 · 헬로키티 룰드 노트 40매·B5 표기 확인",
            "산리오캐릭터즈 헬로키티 다이어리 — 세븐일레븐 상품 · A5 192페이지 만년형 + 투명 PET 스티커 1장 · 쿠팡 대체 링크 · 1차 물량 6만 개 완판 후 12월 23일 2차 재입고 공지(2026-12-11)",
            "캡션에 먼슬리 여부와 주간 시작 요일 확인 안내 포함",
        ],
        "source": "크리에이터샵(오늘의키티)·쿠팡·세븐일레븐 상품 정보에서 확보한 제휴 링크와 실물 사진 · 2026-12-19 04:00 확인",
        "revision_note": "2026-12-19 04:00 회차 신규 제작. 전날 12/18 §26 6편·§27 6편·직전 01:00 회차와 겹치지 않는 '2027 새해' 축. 2027 키티 다이어리(12.16 회차 이후 재사용)·모트모트 B5 노트·세븐일레븐 키티 다이어리(12.23 2차 재입고).",
        "production_note": "classic — 표지(0초) 프레임을 먼저 완성하고 사진 레이어만 천천히 당김. 자막·로고·todaykitty.kr 배지는 고정(--static-overlays·--hub-badge). 첫 화면 '2027 새해'·'2차 12.23' 칩과 '쿠팡·네이버 판매 · 12.23 재입고' 밴드, 마지막 2.4초는 채널 홍보 + 댓글 [키티다이어리] 유도.",
    },
    "pack-1219-04-tech": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 제휴 직링크와 실물 사진을 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "디지털벤투스 산리오 팜레스트 무선 콤보 — 쿠팡 제휴 링크 · 키보드+마우스 세트·무선 표기, 사진에서 핑크 키보드·마우스·팜레스트 확인",
            "산리오 베어 키티 맥세이프 그립톡 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 베어 키티 아크릴 맥세이프 그립톡",
            "산리오 목욕 키티 맥세이프 그립톡 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 목욕 키티 아크릴 맥세이프 그립톡",
            "맥세이프 그립톡은 맥세이프 아이폰·케이스에서 자석이 붙는다는 안내를 캡션에 포함",
        ],
        "source": "크리에이터샵(오늘의키티)·쿠팡 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-19 04:00 확인",
        "revision_note": "2026-12-19 04:00 회차 신규 제작. '테크·폰꾸' 축 — 최근 릴스에 쓰지 않은 상품(팜레스트 무선 콤보·베어 그립톡·목욕 그립톡). 같은 토픽 앞 편(키티다이어리)과 상품 겹침 없음.",
        "production_note": "dynamic_zoom — 후킹 컷 사진 타일마다 줌인·줌아웃을 번갈아 주고 자막·로고·주소는 고정. 첫 화면 todaykitty.kr 배지 + '쿠팡·네이버 판매' 밴드, 마지막 컷 채널 홍보·댓글 [키티테크] 유도.",
    },
    "pack-1219-04-pouch": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 제휴 직링크와 실물 사진을 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "헬로키티 심플 사각 파우치 2컬러 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 레드·블랙 2컬러 · 손잡이 포함",
            "헬로키티 패턴 사각 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 레드·블랙",
            "산리오 헬로키티 플랫 파우치 — 쿠팡 제휴 링크 · 체크 무늬 플랫 파우치",
            "최근 2주 릴스에 쓰지 않은 상품만 배치 — 12/18 22:00 미니 파우치·카드지갑 편과 상품 겹침 없음",
        ],
        "source": "크리에이터샵(오늘의키티)·쿠팡 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-19 04:00 확인",
        "revision_note": "2026-12-19 04:00 회차 신규 제작. '가방 정리' 토픽 첫 편 — 사각 파우치 2종과 플랫 파우치. 같은 토픽 다음 편(키티동전지갑)과 상품 겹침 없음.",
        "production_note": "classic — 표지(0초) 프레임을 먼저 완성하고 사진 레이어만 천천히 당김. 자막·로고·todaykitty.kr 배지는 고정. 첫 화면 '사각 파우치' 칩과 '쿠팡·네이버 판매' 밴드, 마지막 2.4초는 채널 홍보 + 댓글 [키티사각파우치] 유도.",
    },
    "pack-1219-04-coin": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 제휴 직링크와 실물 사진을 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "산리오 실리콘 동전 지갑 (헬로키티) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 키티 얼굴 모양 실리콘 동전지갑",
            "산리오 키티 블랙 메쉬 파우치 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 블랙 메쉬 소재",
            "9090 HELLO KITTY 콜라보 캔뱃지 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 해외 구매대행 상품(배송 기간 안내 캡션 포함)",
            "캔뱃지 구성 핀 5종 모두 헬로키티·9090girl 콜라보 디자인 확인(다른 캐릭터 혼입 없음)",
            "최근 2주 릴스에 쓰지 않은 상품만 배치",
        ],
        "source": "크리에이터샵(오늘의키티) 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-19 04:00 확인",
        "revision_note": "2026-12-19 04:00 회차 신규 제작. '가방 정리' 토픽 둘째 편 — 실리콘 동전지갑·블랙 메쉬 파우치·9090girl 캔뱃지. 같은 토픽 앞 편(키티사각파우치)과 상품 겹침 없음.",
        "production_note": "dynamic_zoom — 후킹 컷 사진 타일마다 줌인·줌아웃을 번갈아 주고 자막·로고·주소는 고정. 첫 화면 todaykitty.kr 배지 + '네이버 크리에이터샵 판매' 밴드, 마지막 컷 채널 홍보·댓글 [키티동전지갑] 유도.",
    },
    "pack-1219-04-tumbler": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 제휴 직링크와 실물 사진을 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "산리오 헬로키티 텀블러 700ml — 쿠팡 제휴 링크 · 700ml 대용량·빨대·손잡이·키티 피규어 토퍼 사진 확인",
            "헬로키티 원터치 텀블러 360ml — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 원터치 360ml 스텐·보온보냉 표기 확인",
            "헬로키티 빅리본 젓가락세트 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 빅리본 케이스 포함",
            "최근 2주 릴스에 쓰지 않은 상품만 배치",
        ],
        "source": "크리에이터샵(오늘의키티)·쿠팡 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-19 04:00 확인",
        "revision_note": "2026-12-19 04:00 회차 신규 제작. '겨울 홈·온기' 토픽 첫 편 — 텀블러 2종과 젓가락세트. 같은 토픽 다음 편(키티슬리퍼)과 상품 겹침 없음.",
        "production_note": "classic — 표지(0초) 프레임을 먼저 완성하고 사진 레이어만 천천히 당김. 자막·로고·todaykitty.kr 배지는 고정. 첫 화면 '텀블러·주방' 칩과 '쿠팡·네이버 판매' 밴드, 마지막 2.4초는 채널 홍보 + 댓글 [키티텀블러] 유도.",
    },
    "pack-1219-04-home": {
        "verified_facts": [
            "세 상품 모두 이전 회차에서 확보해 둔 제휴 직링크와 실물 사진을 그대로 사용",
            "2026-12-18 원칙에 따라 실시간 가격 확인·가격 기입 없음",
            "PWX 헬로키티 제니 슬리퍼 — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 삼선 실내화·블랙·핑크·화이트",
            "여성 헬로키티 바디필로우 (블루) — 쿠팡 제휴 링크 · 키티 머리가 달린 긴 바디필로우",
            "헬로키티 얼굴쿠션 (레드클래식) — 네이버 쇼핑커넥트(크리에이터샵) 제휴 링크 · 12.17 회차 이후 재사용",
            "최근 2주 릴스에 쓰지 않은 상품(슬리퍼·블루 바디필로우) 중심으로 배치",
        ],
        "source": "크리에이터샵(오늘의키티)·쿠팡 상품 페이지에서 확보한 제휴 링크와 실물 사진 · 2026-12-19 04:00 확인",
        "revision_note": "2026-12-19 04:00 회차 신규 제작. '겨울 홈·온기' 토픽 둘째 편 — 제니 슬리퍼·블루 바디필로우(신규 후보)·얼굴쿠션(12.17 이후 재사용). 같은 토픽 앞 편(키티텀블러)과 상품 겹침 없음.",
        "production_note": "dynamic_zoom — 후킹 컷 사진 타일마다 줌인·줌아웃을 번갈아 주고 자막·로고·주소는 고정. 첫 화면 todaykitty.kr 배지 + '쿠팡·네이버 판매' 밴드, 마지막 컷 채널 홍보·댓글 [키티슬리퍼] 유도.",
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
