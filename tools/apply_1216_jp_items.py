#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-16 노션 🎀 오늘의키티 §22 요청 — 일본 현지 판매 상품 19종을 data.json에 추가한다.

무엇을 넣나
- 시마무라 해피백 3종 (12/16 매장 발매 · 키티/쿠로미 어패럴 세트는 온라인 15:00~)
- 키디랜드 × 에투알 에 그리오트 × 헬로키티 16종 (온라인 선행예약 12/14~ · 매장 12/18~)

값의 출처 (2026-12-16 08:00~08:40 직접 확인)
- 시마무라 공식 HAPPY BAG 상품 페이지
  · 키티 6점 https://www.shimamura.gr.jp/shimamura/2026_27year/happybag/item/?no=4
  · 쿠로미 6점 https://www.shimamura.gr.jp/shimamura/2026_27year/happybag/item/?no=5
  · 양말 6족(레이디스 23-25cm) https://www.shimamura.gr.jp/shimamura/2026_27year/happybag/item/?no=17
  가격은 모두 '본체 3,000엔(세금 포함 3,300엔)' / '본체 1,000엔(세금 포함 1,100엔)' 표기 그대로.
  이미지는 같은 페이지의 상품 컷(800×800)을 내려받아 800×800으로 맞췄다.
- 산리오 공식 발표
  · 키티·쿠로미 6점 세트 https://www.sanrio.co.jp/news/goods/kt-ku-shimamura-20261214/ (2026-12-14)
  · 키디랜드 16종 https://www.sanrio.co.jp/news/goods/kt-etoile-et-griotte-20261125/ (2026-11-25)
- 키디랜드 행사 안내 https://www.kiddyland.co.jp/event/kitty_etoile/
- 하라주쿠 키디랜드 온라인(야후) 상품 페이지 16건 — 상품명·가격·JAN·사이즈·구매 제한을
  한 건씩 열어 확인했다(2026-12-16 08:20). 12/16 08:20 기준 온라인 품절은
  '봉제인형 페어 마스코트'(4580873032316)와 '클리어 멀티 스티커'(4580873032354) 두 건.

표시 원칙
- 두 주제 모두 일본 현지 판매라 국내 제휴 링크가 없다. affiliate_links 는 비우고
  specs 에 '일본 현지 판매 정보'를 적어 제휴 상품으로 읽히지 않게 했다.
- 쿠로미는 헬로키티 상품이 아니므로 별개 항목으로 두고 specs 첫 줄에 캐릭터를 명시했다.
- 시마무라 어패럴 사이즈는 공식 상품 페이지(M·L·LL·3L·4L)와 전단 품번표(5L까지)가
  달라 단정하지 않고 specs 에 두 표기를 함께 적었다.

    python3 tools/apply_1216_jp_items.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"

SANRIO_SM_KT = "https://www.sanrio.co.jp/news/goods/kt-ku-shimamura-20261214/"
SANRIO_KK = "https://www.sanrio.co.jp/news/goods/kt-etoile-et-griotte-20261125/"
SHIMAMURA_HB = "https://www.shimamura.gr.jp/shimamura/2026_27year/happybag/"
KIDDYLAND_EVENT = "https://www.kiddyland.co.jp/event/kitty_etoile/"

# ---------------------------------------------------------------- 시마무라 3종

SHIMAMURA = [
    {
        "id": "jp-shimamura-happybag-kitty-6set",
        "date": "2026-12-16",
        "date_label": "12.16 매장 · 온라인 15:00",
        "badge": "일본 현지",
        "category": "글로벌",
        "title": "시마무라 헬로키티 레이디스 6점 세트 해피백",
        "subtitle": "3,300엔 · 매장 12.16~ / 온라인 15:00~",
        "image": "./assets/items/jp-shimamura-happybag-kitty-6set.jpg?v=2026121601",
        "imageCredit": "시마무라",
        "store": "시마무라 (전국 매장 · 시마무라 파크)",
        "price": "3,300엔",
        "icon": "🎀",
        "link": "https://www.shimamura.gr.jp/shimamura/2026_27year/happybag/item/?no=4",
        "link_label": "시마무라 공식 상품 페이지",
        "affiliate_links": {},
        "tags": ["일본", "시마무라", "해피백", "산리오", "어패럴"],
        "sale_method": "온·오프라인",
        "sale_note": "2026-12-16 확인 · 매장 12/16~, 시마무라 파크 온라인 12/16 15:00~ · 점수 제한 있음",
        "channel_type": "both",
        "dday": {"type": "ongoing", "from": "2026-12-16"},
        "price_table": [
            {"name": "헬로키티 레이디스 6점 세트", "released": "12.16", "price": "3,300엔", "channel": "시마무라"}
        ],
        "channels": [
            {"label": "시마무라 공식 상품 페이지", "url": "https://www.shimamura.gr.jp/shimamura/2026_27year/happybag/item/?no=4"},
            {"label": "시마무라 해피백 안내", "url": SHIMAMURA_HB},
            {"label": "산리오 공식 발표", "url": SANRIO_SM_KT},
        ],
        "stock_guide": {
            "app": "시마무라 파크",
            "steps": [
                "12/16부터 전국 시마무라 매장에서 판매",
                "온라인은 같은 날 15:00부터 시마무라 파크에서 판매",
                "점수 제한이 있어 12/16 전단의 매장별 안내를 확인",
                "후쿠오카 텐진점은 입고되지 않은 상품이 있음",
            ],
            "tip": "사이즈는 공식 상품 페이지가 M·L·LL·3L·4L, 전단 품번표가 5L까지라 매장에서 재확인하는 편이 안전합니다.",
        },
        "specs": [
            ["가격", "3,300엔 (본체 3,000엔 + 세금)"],
            ["발매", "2026.12.16 매장 · 온라인 15:00"],
            ["구성", "토트백, 트레이너 2종(아이보리 총무늬·핑크), 반팔 티셔츠, 네이비 팬츠, 슈슈 — 6점"],
            ["사이즈", "M·L·LL·3L·4L (공식 상품 페이지) · 전단 품번표에는 5L도 있음"],
            ["판매처", "전국 시마무라 매장, 시마무라 파크(온라인)"],
            ["구분", "일본 현지 판매 정보 · 국내 제휴 링크 없음"],
        ],
        "content_type": "global",
        "note": "시마무라 공식 해피백 상품 페이지와 산리오 공식 발표(2026.12.14)에서 확인했습니다. 가격은 세금 포함 엔화입니다.",
    },
    {
        "id": "jp-shimamura-happybag-kuromi-6set",
        "date": "2026-12-16",
        "date_label": "12.16 매장 · 온라인 15:00",
        "badge": "일본 현지",
        "category": "글로벌",
        "title": "시마무라 쿠로미 레이디스 6점 세트 해피백",
        "subtitle": "3,300엔 · 키티 세트와 별개 캐릭터",
        "image": "./assets/items/jp-shimamura-happybag-kuromi-6set.jpg?v=2026121601",
        "imageCredit": "시마무라",
        "store": "시마무라 (전국 매장 · 시마무라 파크)",
        "price": "3,300엔",
        "icon": "🖤",
        "link": "https://www.shimamura.gr.jp/shimamura/2026_27year/happybag/item/?no=5",
        "link_label": "시마무라 공식 상품 페이지",
        "affiliate_links": {},
        "tags": ["일본", "시마무라", "해피백", "쿠로미", "어패럴"],
        "sale_method": "온·오프라인",
        "sale_note": "2026-12-16 확인 · 매장 12/16~, 시마무라 파크 온라인 12/16 15:00~ · 점수 제한 있음",
        "channel_type": "both",
        "dday": {"type": "ongoing", "from": "2026-12-16"},
        "price_table": [
            {"name": "쿠로미 레이디스 6점 세트", "released": "12.16", "price": "3,300엔", "channel": "시마무라"}
        ],
        "channels": [
            {"label": "시마무라 공식 상품 페이지", "url": "https://www.shimamura.gr.jp/shimamura/2026_27year/happybag/item/?no=5"},
            {"label": "시마무라 해피백 안내", "url": SHIMAMURA_HB},
            {"label": "산리오 공식 발표", "url": SANRIO_SM_KT},
        ],
        "stock_guide": {
            "app": "시마무라 파크",
            "steps": [
                "12/16부터 전국 시마무라 매장에서 판매",
                "온라인은 같은 날 15:00부터 시마무라 파크에서 판매",
                "점수 제한이 있어 12/16 전단의 매장별 안내를 확인",
                "후쿠오카 텐진점은 입고되지 않은 상품이 있음",
            ],
            "tip": "헬로키티와 같은 가격·같은 구성 수의 별개 세트입니다. 캐릭터가 쿠로미이므로 키티 상품으로 표기하지 않습니다.",
        },
        "specs": [
            ["캐릭터", "쿠로미 (헬로키티 상품 아님)"],
            ["가격", "3,300엔 (본체 3,000엔 + 세금)"],
            ["발매", "2026.12.16 매장 · 온라인 15:00"],
            ["구성", "토트백, 집업 파카, 긴팔 티셔츠, 반팔 티셔츠, 쇼트팬츠, 슈슈 — 6점"],
            ["사이즈", "M·L·LL·3L·4L (공식 상품 페이지) · 전단 품번표에는 5L도 있음"],
            ["판매처", "전국 시마무라 매장, 시마무라 파크(온라인)"],
            ["구분", "일본 현지 판매 정보 · 국내 제휴 링크 없음"],
        ],
        "content_type": "global",
        "note": "시마무라 공식 해피백 상품 페이지와 산리오 공식 발표(2026.12.14)에서 확인했습니다. 가격은 세금 포함 엔화입니다.",
    },
    {
        "id": "jp-shimamura-socks6-sanrio",
        "date": "2026-12-16",
        "date_label": "12.16 매장 한정",
        "badge": "일본 현지",
        "category": "글로벌",
        "title": "시마무라 산리오 캐릭터즈 양말 6족 세트 (긴차쿠 파우치 포함)",
        "subtitle": "1,100엔 · 매장만 · 레이디스 23~25cm",
        "image": "./assets/items/jp-shimamura-socks6-sanrio.jpg?v=2026121601",
        "imageCredit": "시마무라",
        "store": "시마무라 매장",
        "price": "1,100엔",
        "icon": "🧦",
        "link": "https://www.shimamura.gr.jp/shimamura/2026_27year/happybag/item/?no=17",
        "link_label": "시마무라 공식 상품 페이지",
        "affiliate_links": {},
        "tags": ["일본", "시마무라", "해피백", "양말", "산리오"],
        "sale_method": "현장 판매",
        "sale_note": "2026-12-16 확인 · 전국 시마무라 매장만 (공식 안내에 온라인 판매 없음)",
        "channel_type": "offline",
        "dday": {"type": "ongoing", "from": "2026-12-16"},
        "price_table": [
            {"name": "산리오 캐릭터즈 양말 6족 (레이디스)", "released": "12.16", "price": "1,100엔", "channel": "시마무라 매장"}
        ],
        "channels": [
            {"label": "시마무라 공식 상품 페이지", "url": "https://www.shimamura.gr.jp/shimamura/2026_27year/happybag/item/?no=17"},
            {"label": "시마무라 해피백 안내", "url": SHIMAMURA_HB},
        ],
        "stock_guide": {
            "app": "현장 방문",
            "steps": [
                "12/16부터 전국 시마무라 매장에서 판매",
                "양말 6족과 긴차쿠 파우치가 한 세트",
                "매장별 입고 수량이 달라 오전에 도는 편이 안전",
                "후쿠오카 텐진점은 입고되지 않은 상품이 있음",
            ],
            "tip": "헬로키티·쿠로미 어패럴 세트와 달리 온라인 판매 안내가 없습니다. 매장에서만 확인된 상품입니다.",
        },
        "specs": [
            ["가격", "1,100엔 (본체 1,000엔 + 세금)"],
            ["발매", "2026.12.16"],
            ["구성", "양말 6족 + 긴차쿠(조임주머니) 파우치"],
            ["사이즈", "레이디스 23~25cm · 키즈 15~20cm / 19~24cm"],
            ["캐릭터", "레이디스 10종 (헬로키티, 쿠로미, 행귀동, 포챠코, 슈가바니즈, 폼폼푸린, 시나모롤, 마론크림, 패티&지미, 마이멜로디)"],
            ["판매처", "전국 시마무라 매장 (온라인 판매 안내 없음)"],
            ["구분", "일본 현지 판매 정보 · 국내 제휴 링크 없음"],
        ],
        "content_type": "global",
        "note": "시마무라 공식 해피백 상품 페이지(2026.12.16 확인) 기준입니다. 가격은 세금 포함 엔화입니다.",
    },
]

# ------------------------------------------------------------- 키디랜드 16종

KK_COMMON_SPECS_TAIL = ["구분", "일본 현지 판매 정보 · 국내 제휴 링크 없음"]


def kk_item(slug, title, subtitle, price, icon, tags, size, limit, jan, soldout_note=False):
    url = "https://store.shopping.yahoo.co.jp/harajuku-kiddyland/%s.html" % jan
    specs = [
        ["가격", "%s (세금 포함)" % price],
        ["발매", "2026.12.18 매장 · 온라인 선행예약 12.14 12:00~"],
        ["판매처", "키디랜드 24개 매장, 하라주쿠 키디랜드 온라인"],
    ]
    if size:
        specs.append(["사이즈", size])
    specs.append(["구매 제한", limit])
    specs += [
        ["특전", "2,500엔 이상 구매 시 홀로그램 스티커 1장 (4종 랜덤, 1회 최대 4장)"],
        KK_COMMON_SPECS_TAIL,
    ]
    sale_note = "2026-12-16 확인 · 온라인 12/14 12:00 선행예약(발송 12/18 이후 순차) · 매장 12/18~"
    if soldout_note:
        sale_note += " · 온라인은 12/16 08:20 기준 품절"
    return {
        "id": "jp-kiddyland-etoile-%s" % slug,
        "date": "2026-12-18",
        "date_label": "12.14 예약 · 12.18 매장",
        "badge": "일본 현지",
        "category": "글로벌",
        "title": title,
        "subtitle": subtitle,
        "image": "./assets/items/jp-kiddyland-etoile-%s.jpg?v=2026121601" % slug,
        "imageCredit": "키디랜드 / 산리오",
        "store": "키디랜드 24개 매장 · 하라주쿠 키디랜드 온라인",
        "price": price,
        "icon": icon,
        "link": url,
        "link_label": "하라주쿠 키디랜드 상품 페이지",
        "affiliate_links": {},
        "tags": ["일본", "키디랜드", "에투알 에 그리오트", "산리오"] + tags,
        "sale_method": "온·오프라인",
        "sale_note": sale_note,
        "channel_type": "both",
        "dday": {"type": "upcoming", "from": "2026-12-18", "label": "매장 판매"},
        "price_table": [
            {"name": title.replace("헬로키티 × 에투알 에 그리오트 ", ""), "released": "12.18", "price": price, "channel": "키디랜드"}
        ],
        "channels": [
            {"label": "하라주쿠 키디랜드 온라인 상품 페이지", "url": url},
            {"label": "키디랜드 행사 안내", "url": KIDDYLAND_EVENT},
            {"label": "산리오 공식 발표", "url": SANRIO_KK},
        ],
        "stock_guide": {
            "app": "키디랜드",
            "steps": [
                "하라주쿠 키디랜드 온라인에서 선행예약 (12/14 12:00~)",
                "매장은 12/18부터 키디랜드 24개 매장에서 판매",
                "2,500엔 이상 구매하면 홀로그램 스티커 1장 (4종 랜덤)",
                "매장별로 취급하지 않는 상품이 있음",
            ],
            "tip": "트레이딩 상품은 블라인드 포장이라 그림을 고를 수 없습니다. 온라인 발송은 12/18 이후 순차입니다.",
        },
        "specs": specs,
        "content_type": "global",
        "note": "산리오 공식 발표(2026.11.25)와 하라주쿠 키디랜드 온라인 상품 페이지(2026.12.16 확인)에서 확인했습니다. 가격은 세금 포함 엔화입니다.",
    }


KIDDYLAND = [
    kk_item("plush-s", "헬로키티 × 에투알 에 그리오트 봉제인형 S (체리)",
            "3,960엔 · 파티 데코레이팅 16종 중 최고가", "3,960엔", "🧸",
            ["봉제인형"], "약 H170mm", "1회 결제 1점", "4580873032309"),
    kk_item("pair-mascot", "헬로키티 × 에투알 에 그리오트 봉제인형 페어 마스코트 (체리)",
            "3,630엔 · 2개 1조 마스코트", "3,630엔", "🍒",
            ["봉제인형", "마스코트"], "약 H170mm", "1회 결제 1점", "4580873032316", soldout_note=True),
    kk_item("heart-canbadge", "헬로키티 × 에투알 에 그리오트 트레이딩 하트 캔배지 (5종 랜덤)",
            "660엔 · 블라인드 5종", "660엔", "📛",
            ["트레이딩", "캔배지"], "", "1회 결제 5점(1세트)", "4580873032323"),
    kk_item("marker-charm", "헬로키티 × 에투알 에 그리오트 트레이딩 아크릴 마커 참 (4종 랜덤)",
            "990엔 · 블라인드 4종", "990엔", "🔖",
            ["트레이딩", "참"], "W37~50mm × H40~50mm", "1회 결제 4점(1세트)", "4580873032330"),
    kk_item("carabiner", "헬로키티 × 에투알 에 그리오트 트레이딩 아크릴 카라비너 (4종 랜덤)",
            "1,320엔 · 블라인드 4종", "1,320엔", "🔗",
            ["트레이딩", "카라비너"], "W42~60mm × H57~60mm", "1회 결제 4점(1세트)", "4580873032347"),
    kk_item("clear-multi-sticker", "헬로키티 × 에투알 에 그리오트 클리어 멀티 스티커",
            "770엔 · 파티 데코레이팅 최저가", "770엔", "🌈",
            ["스티커"], "", "1회 결제 1점", "4580873032354", soldout_note=True),
    kk_item("pair-keyholder", "헬로키티 × 에투알 에 그리오트 페어 아크릴 키홀더 (2개 세트)",
            "1,650엔 · 2개 1세트", "1,650엔", "🗝️",
            ["키홀더"], "W35mm × H65mm (1개)", "1회 결제 1점", "4580873032361"),
    kk_item("beads-charm", "헬로키티 × 에투알 에 그리오트 비즈 참",
            "2,750엔 · 체인 참 장식", "2,750엔", "📿",
            ["참"], "", "1회 결제 1점", "4580873032378"),
    kk_item("clear-pouch", "헬로키티 × 에투알 에 그리오트 클리어 파우치",
            "3,080엔 · 투명 파우치", "3,080엔", "👝",
            ["파우치"], "W70mm × H115mm", "1회 결제 1점", "4580873032385"),
    kk_item("mini-pouch", "헬로키티 × 에투알 에 그리오트 스냅 버튼 미니 파우치",
            "2,420엔 · 스냅 버튼 여밈", "2,420엔", "👛",
            ["파우치"], "W110mm × H90mm × D20mm", "1회 결제 1점", "4580873032392"),
    kk_item("kinchaku-tote", "헬로키티 × 에투알 에 그리오트 긴차쿠 토트",
            "3,850엔 · 조임주머니형 토트", "3,850엔", "👜",
            ["가방", "토트"], "W410mm × H380mm", "1회 결제 1점", "4580873032408"),
    kk_item("cutlery", "헬로키티 × 에투알 에 그리오트 커트러리 세트 (포크·스푼)",
            "1,870엔 · 포크와 스푼 2개", "1,870엔", "🍴",
            ["커트러리", "주방"], "포크 W21×H100mm · 스푼 W17×H102mm", "1회 결제 1점", "4580873032415"),
    kk_item("plate", "헬로키티 × 에투알 에 그리오트 플레이트",
            "3,630엔 · 지름 165mm", "3,630엔", "🍽️",
            ["플레이트", "주방"], "지름 165mm × H17mm", "1회 결제 1점", "4580873032422"),
    kk_item("postcard", "헬로키티 × 에투알 에 그리오트 포스트카드 세트 (4장)",
            "660엔 · 4장 1세트", "660엔", "✉️",
            ["문구", "엽서"], "", "1회 결제 1점", "4580873032439"),
    kk_item("eco-bag", "헬로키티 × 에투알 에 그리오트 에코백",
            "2,750엔 · W390×H300×D130mm", "2,750엔", "🛍️",
            ["가방", "에코백"], "W390mm × H300mm × D130mm", "1회 결제 1점", "4580873032446"),
    kk_item("thermo-bottle", "헬로키티 × 에투알 에 그리오트 서모 보틀",
            "3,520엔 · 보온 병", "3,520엔", "🥤",
            ["보틀", "리빙"], "", "1회 결제 1점", "4580873032453"),
]

ITEMS = SHIMAMURA + KIDDYLAND


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    items = d["items"]
    have = {i["id"] for i in items}
    added = []
    for it in ITEMS:
        if it["id"] in have:
            print("already present:", it["id"])
            continue
        # 같은 상품이 다른 id로 들어와 있지 않은지 확인
        same = [i["id"] for i in items if i.get("link") == it["link"]]
        if same:
            print("note: 같은 링크 상품 있음", it["id"], same)
        items.append(it)
        added.append(it["id"])
    d["updated"] = "2026-12-16"
    d["notice"] = "가격·재고·행사 기간은 2026-12-16 확인 기준이며, 판매처 사정에 따라 달라질 수 있습니다."
    DATA.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("added %d · total %d" % (len(added), len(items)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
