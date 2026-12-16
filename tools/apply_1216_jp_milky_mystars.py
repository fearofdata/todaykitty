#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-16 노션 🎀 오늘의키티 §23 요청 — 일본 현지 판매 9종을 data.json에 넣고,
중복 등록된 크리에이터샵 키링 1건을 지운다.

무엇을 넣나
- 시마무라 milky × 산리오캐릭터즈 7종 (12/16 매장 발매 · 시마무라 파크 온라인 같은 날 15:00~)
- 산리오하우스 My Stars 2종 (12/17 발매 · 매장 오픈 시각~ · 공식 온라인숍 12:00~)

무엇을 지우나
- cshop-9090-gal-kitty-keychain (73,610원 · 쇼핑커넥트 상품 1027380874236515)
  같은 상품이 cshop-9090gal-kitty-keychain (76,230원 · 상품 1027380874236514)로 이미 있고,
  두 건이 나란히 노출되고 있어 73,610원 쪽만 지운다. 76,230원 쪽은 손대지 않는다.

값의 출처 (2026-12-16 10:20~10:40 직접 확인)
- 시마무라 공식 온라인숍(시마무라 파크) 검색 'milkyサンリオ' 결과 23건
  https://www.shop-shimamura.com/disp/itemlist/?b=shimamura&q=milky%E3%82%B5%E3%83%B3%E3%83%AA%E3%82%AA
  · 마ルチポーチ 1,490엔+세금 / キラキラクリアポーチ 1,290엔+세금 / アクリルキーホルダー 690엔+세금
  · レディース プルオーバー 1,490엔+세금·1,990엔(相良刺繍) / レディース リラクシングパンツ 1,490엔+세금
  상품 사진은 위 상품 카드의 상품 컷(740×740)을 내려받아 800×800으로 맞췄다.
- 보도 にじめん(2026-12-15) https://nijimen.kusuguru.co.jp/topics/686270
  가격표(모두 세금 포함): 포치 1,639 / 클리어포치 1,419 / 키홀더 759 / 스티커 429 /
  풀오버 1,639 / 사가라자수 풀오버 2,189 / 릴랙싱팬츠 1,639. 판매 개요: 12/16 발매,
  시마무라 파크 15:00 시작, 후쿠오카 텐진점 일부 미입고.
- 보도 Go For Japan(2026-12-15) https://goforjapan.com/shimamura-milky-sanrio-peko-2026/
  사이즈 표기: 풀오버·릴랙싱팬츠 M–L, 사가라 자수 풀오버 M–L·3L–4L.
- 산리오하우스 보도자료(PR TIMES 2026-12-14) https://prtimes.jp/main/html/rd/p/000004678.000018505.html
  My Stars 액세서리 포치 전 12색 각 5,390엔 / 핸드타월 전 12색 각 1,540엔 (세금 포함).
  매장: 루미네 신주쿠2·시부야 PARCO 11:00, 나고야 PARCO 10:00, 루쿠아 오사카 10:30.
  공식 온라인숍 12:00. 매장 입장은 정리권 배포제.
- 산리오하우스 공식 온라인숍 상품 목록(2026-12-16 확인)
  https://mashstylelab.jp/sanriohouse/Form/Product/ProductList.aspx?shop=0&pgi=SRH261214constellation&plan=SRH261214constellation
  · My Stars アクセサリーポーチ 75WGB264246 ¥5,390 · My Stars ハンドタオル 75WGG264637 ¥1,540
  · 12색 캐릭터: 헬로키티·포챠코·리틀트윈스타즈·코기뮨·폼폼푸린·마론크림·마이멜로디·
    쿠로미·차미키티·슈가바니즈·시나모롤·마이스위트피아노. 12/16 현재 'COMING SOON'(판매 전).

표시 원칙
- 9종 모두 일본 현지 판매라 국내 제휴 링크가 없다. affiliate_links 는 비우고
  specs 에 '일본 현지 판매 정보 · 국내 제휴 링크 없음'을 적었다.
- 스티커는 공식 온라인숍 상품명이 'PEKO×산리오캐릭터즈 ステッカー'로 올라와 있으나
  상품 사진에 milky 로고가 있고 가격·발매일이 milky 라인과 같아, 그 사실을 specs 에 함께 적었다.
- 산리오하우스 두 건은 같은 My Stars 시리즈 아이섀도우(2,200엔)가 이미
  jp-sanrio-house-mystars 로 등록돼 있어, 그 항목과 겹치지 않도록 '잡화'로 따로 세웠다.

    python3 tools/apply_1216_jp_milky_mystars.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data.json"

DEL_ID = "cshop-9090-gal-kitty-keychain"
KEEP_ID = "cshop-9090gal-kitty-keychain"

SHIMAMURA_STORE = (
    "https://www.shop-shimamura.com/disp/itemlist/"
    "?b=shimamura&q=milky%E3%82%B5%E3%83%B3%E3%83%AA%E3%82%AA"
)
NIJIMEN = "https://nijimen.kusuguru.co.jp/topics/686270"
GOFORJAPAN = "https://goforjapan.com/shimamura-milky-sanrio-peko-2026/"
SANRIO_X = "https://x.com/shimamura_gr/status/2132687094388564045"

SANRIOHOUSE_LIST = (
    "https://mashstylelab.jp/sanriohouse/Form/Product/ProductList.aspx"
    "?shop=0&pgi=SRH261214constellation&plan=SRH261214constellation"
)
PRTIMES = "https://prtimes.jp/main/html/rd/p/000004678.000018505.html"
WWDJAPAN = "https://www.wwdjapan.com/articles/2575189"

V = "?v=2026121601"


def sm_item(slug, title, subtitle, price, body_price, icon, tags, size_line, kind_line, guide_tip):
    """시마무라 milky 7종 공통 틀."""
    return {
        "id": "jp-shimamura-milky-%s" % slug,
        "date": "2026-12-16",
        "date_label": "12.16 매장 · 온라인 15:00",
        "badge": "일본 현지",
        "category": "글로벌",
        "title": title,
        "subtitle": subtitle,
        "image": "./assets/items/jp-shimamura-milky-%s.jpg%s" % (slug, V),
        "imageCredit": "시마무라 / 후지야",
        "store": "시마무라 (전국 매장 · 시마무라 파크)",
        "price": price,
        "icon": icon,
        "link": SHIMAMURA_STORE,
        "link_label": "시마무라 공식 온라인숍 (밀키×산리오)",
        "affiliate_links": {},
        "tags": ["일본", "시마무라", "milky", "산리오"] + tags,
        "sale_method": "온·오프라인",
        "sale_note": "2026-12-16 확인 · 매장 12/16~, 시마무라 파크 온라인 12/16 15:00~ · 후쿠오카 텐진점은 일부 미입고",
        "channel_type": "both",
        "dday": {"type": "ongoing", "from": "2026-12-16"},
        "price_table": [
            {"name": title.replace("시마무라 milky × 산리오캐릭터즈 ", ""), "released": "12.16",
             "price": price, "channel": "시마무라"}
        ],
        "channels": [
            {"label": "시마무라 공식 온라인숍 (밀키×산리오 검색)", "url": SHIMAMURA_STORE},
            {"label": "시마무라 공식 X 게시물", "url": SANRIO_X},
            {"label": "보도 (にじめん)", "url": NIJIMEN},
        ],
        "stock_guide": {
            "app": "시마무라 파크",
            "steps": [
                "12/16부터 전국 시마무라 매장에서 판매",
                "온라인은 같은 날 15:00부터 시마무라 파크에서 판매",
                "밀키 라인은 키티·쿠로미 두 캐릭터로 나옴 (캐릭터별 색상 차이)",
                "후쿠오카 텐진점은 입고되지 않은 상품이 있음",
            ],
            "tip": guide_tip,
        },
        "specs": [
            ["가격", "%s (본체 %s + 세금)" % (price, body_price)],
            ["발매", "2026.12.16 매장 · 시마무라 파크 온라인 15:00"],
            ["구성", kind_line],
            ["사이즈", size_line],
            ["판매처", "전국 시마무라 매장, 시마무라 파크(온라인)"],
            ["구분", "일본 현지 판매 정보 · 국내 제휴 링크 없음"],
        ],
        "content_type": "global",
        "note": "시마무라 공식 온라인숍과 보도(にじめん 2026.12.15)에서 확인했습니다. 가격은 세금 포함 엔화입니다.",
    }


SHIMAMURA = [
    sm_item(
        "candy-pouch",
        "시마무라 milky × 산리오캐릭터즈 캔디형 포치 (키티·쿠로미)",
        "1,639엔 · 사탕 모양 멀티 포치 · 12.16 매장·15시 온라인",
        "1,639엔", "1,490엔", "🍬", ["파우치"],
        "가로 약 20cm (사탕 양끝 리본 포함) · 공식 온라인숍 표기 'F'",
        "사탕 포장지 모양 포치 1종 · 키티·쿠로미 2캐릭터 (공식 온라인숍 상품명은 'マルチポーチ')",
        "가방 안 소품 정리용으로 나온 사탕 모양 포치입니다. 공식 온라인숍에서는 '멀티 포치'로 올라와 있습니다.",
    ),
    sm_item(
        "clear-pouch",
        "시마무라 milky × 산리오캐릭터즈 키라키라 클리어 포치",
        "1,419엔 · 반짝이는 투명 포치 · 12.16 매장·15시 온라인",
        "1,419엔", "1,290엔", "✨", ["파우치"],
        "공식 온라인숍 표기 'F'",
        "키라키라 클리어 포치 1종 · 키티·쿠로미 2캐릭터",
        "투명 포치라 안이 보입니다. 밀키 포장지에 든 키티·쿠로미가 인쇄돼 있습니다.",
    ),
    sm_item(
        "keyholder",
        "시마무라 milky × 산리오캐릭터즈 아크릴 키홀더",
        "759엔 · 캐릭터 윤곽 그대로 자른 아크릴 · 12.16",
        "759엔", "690엔", "🗝️", ["키홀더"],
        "캐릭터 실루엣 다이컷 · 공식 온라인숍 표기 'F'",
        "아크릴 키홀더 1종 · 키티·쿠로미·폼폼푸린·시나모롤 4캐릭터",
        "캐릭터 윤곽을 그대로 딴 아크릴 키홀더입니다. 라인업 중 가장 저렴한 700엔대입니다.",
    ),
    sm_item(
        "sticker",
        "시마무라 milky × 산리오캐릭터즈 스티커",
        "429엔 · milky 라인 최저가 · 12.16 매장·15시 온라인",
        "429엔", "390엔", "🌈", ["스티커"],
        "캐릭터 윤곽 다이컷 · 공식 온라인숍 표기 'F'",
        "스티커 1종 · 키티·쿠로미 2캐릭터",
        "다이어리·노트에 붙이는 다이컷 스티커입니다. 밀키 라인에서 가장 저렴합니다.",
    ),
    sm_item(
        "pullover",
        "시마무라 milky × 산리오캐릭터즈 레이디스 풀오버",
        "1,639엔 · 가슴 한 점 자수 · 12.16 매장·15시 온라인",
        "1,639엔", "1,490엔", "👕", ["풀오버", "어패럴"],
        "M·L (보도 기준) · 공식 온라인숍에는 큰 사이즈(3L·4L) 상품도 따로 올라와 있음",
        "레이디스 풀오버 1종 · 화이트·그레이 계열 바탕에 작은 원포인트",
        "캐릭터를 크게 넣지 않고 가슴 한 점으로만 넣은 무난한 풀오버입니다. 사이즈 표기가 보도마다 달라 매장에서 확인하는 편이 안전합니다.",
    ),
    sm_item(
        "sagara-pullover",
        "시마무라 milky × 산리오캐릭터즈 사가라 자수 풀오버",
        "2,189엔 · 등판까지 자수 디자인 · 12.16",
        "2,189엔", "1,990엔", "🧵", ["풀오버", "어패럴"],
        "M·L·3L·4L (보도 기준)",
        "사가라 자수(相良刺繍) 풀오버 1종 · 앞면에 밀키 키티 프린트, 등판에도 디자인",
        "밀키 라인에서 가장 비싼 2,000엔대 풀오버입니다. 등판에도 디자인이 들어갑니다.",
    ),
    sm_item(
        "relaxing-pants",
        "시마무라 milky × 산리오캐릭터즈 레이디스 릴랙싱 팬츠",
        "1,639엔 · 전면 총무늬 · 12.16 매장·15시 온라인",
        "1,639엔", "1,490엔", "👖", ["팬츠", "룸웨어"],
        "M·L (보도 기준) · 공식 온라인숍에는 큰 사이즈 상품도 따로 올라와 있음",
        "레이디스 릴랙싱 팬츠 1종 · 전체에 밀키 키티 패턴",
        "전체에 패턴이 들어간 편한 팬츠입니다. 풀오버와 세트로 입을 수 있습니다.",
    ),
]

# --------------------------------------------------------- 산리오하우스 2종

SANRIOHOUSE_CHARS = (
    "헬로키티, 포챠코, 리틀트윈스타즈, 코기뮨, 폼폼푸린, 마론크림, "
    "마이멜로디, 쿠로미, 차미키티, 슈가바니즈, 시나모롤, 마이스위트피아노"
)


def sh_item(slug, title, subtitle, price, icon, tags, kind_line, guide_tip):
    return {
        "id": "jp-sanrio-house-mystars-%s" % slug,
        "date": "2026-12-17",
        "date_label": "12.17 발매 · 온라인 12:00",
        "badge": "일본 현지",
        "category": "글로벌",
        "title": title,
        "subtitle": subtitle,
        "image": "./assets/items/jp-sanrio-house-mystars-%s.jpg%s" % (slug, V),
        "imageCredit": "sanrio house / 마쉬스타일라보",
        "store": "산리오하우스 (매장 4곳 · 공식 온라인숍)",
        "price": price,
        "icon": icon,
        "link": SANRIOHOUSE_LIST,
        "link_label": "산리오하우스 공식 온라인숍 상품 목록",
        "affiliate_links": {},
        "tags": ["일본", "산리오하우스", "My Stars", "산리오", "발매"],
        "sale_method": "온·오프라인",
        "sale_note": "2026-12-16 확인 · 매장 12/17 오픈 시각~ (정리권 배포) · 공식 온라인숍 12/17 12:00~",
        "channel_type": "both",
        "dday": {"type": "upcoming", "from": "2026-12-17", "label": "매장 판매"},
        "price_table": [
            {"name": title.replace("산리오하우스 My Stars ", ""), "released": "12.17",
             "price": price, "channel": "매장·온라인"}
        ],
        "channels": [
            {"label": "산리오하우스 공식 온라인숍 상품 목록", "url": SANRIOHOUSE_LIST},
            {"label": "보도자료 (PR TIMES 2026.12.14)", "url": PRTIMES},
            {"label": "보도 (WWDJAPAN)", "url": WWDJAPAN},
        ],
        "stock_guide": {
            "app": "산리오하우스 온라인",
            "steps": [
                "12/17 매장 오픈 시각부터 판매 (루미네 신주쿠2·시부야 PARCO 11:00, 나고야 PARCO 10:00, 루쿠아 오사카 10:30)",
                "공식 온라인숍은 12/17 12:00부터",
                "매장은 혼잡 완화를 위해 정리권을 배포 (자세한 안내는 공식 SNS)",
                "12색이라 캐릭터·별자리별로 고를 수 있음",
            ],
            "tip": guide_tip,
        },
        "specs": [
            ["가격", "%s (세금 포함)" % price],
            ["발매", "2026.12.17(목) 매장 오픈 시각 · 공식 온라인숍 12:00"],
            ["구성", kind_line],
            ["사이즈", "F (12색 공통)"],
            ["캐릭터", SANRIOHOUSE_CHARS],
            ["판매처", "산리오하우스 루미네 신주쿠2·시부야 PARCO·나고야 PARCO·루쿠아 오사카, 공식 온라인숍"],
            ["구분", "일본 현지 판매 정보 · 국내 제휴 링크 없음"],
        ],
        "content_type": "global",
        "note": "산리오하우스 보도자료(2026.12.14)와 공식 온라인숍 상품 목록(2026.12.16 확인)에서 확인했습니다. 가격은 세금 포함 엔화입니다. 같은 My Stars 시리즈 아이섀도우(2,200엔)는 별도 항목(jp-sanrio-house-mystars)으로 등록돼 있습니다.",
    }


SANRIOHOUSE = [
    sh_item(
        "accessory-pouch",
        "산리오하우스 My Stars 액세서리 포치 (전 12색)",
        "5,390엔 · 12별자리 캐릭터 자수 · 12.17 매장·12시 온라인",
        "5,390엔", "👝", ["파우치", "액세서리"],
        "액세서리 포치 전 12색 · 캐릭터 자수, 색마다 속지 색이 다름",
        "목걸이·귀걸이·링을 모아 넣는 크기의 포치입니다. 별자리·캐릭터별로 12색입니다.",
    ),
    sh_item(
        "hand-towel",
        "산리오하우스 My Stars 핸드타월 (전 12색)",
        "1,540엔 · 네이비 바탕 별무늬 자수 · 12.17 매장·12시 온라인",
        "1,540엔", "🧺", ["타월", "리빙"],
        "핸드타월 전 12색 · 네이비 바탕에 별무늬와 캐릭터 자수",
        "같은 시리즈에서 가장 저렴한 1,500엔대 아이템입니다. 선물용으로 한 장만 사기 좋습니다.",
    ),
]

ITEMS = SHIMAMURA + SANRIOHOUSE


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    items = d["items"]

    # ---- 삭제 1건: 73,610원 키링 (76,230원 키링은 그대로 둔다) ----
    total_before = len(items)
    target = [i for i in items if i["id"] == DEL_ID]
    if len(target) != 1:
        raise SystemExit("[x] 삭제 대상이 정확히 1건이 아닙니다: %d" % len(target))
    t = target[0]
    if t.get("price") != "73,610원":
        raise SystemExit("[x] 삭제 대상 가격이 예상과 다릅니다: %s" % t.get("price"))
    if "1027380874236515" not in json.dumps(t, ensure_ascii=False):
        raise SystemExit("[x] 삭제 대상 제휴 상품 번호가 예상과 다릅니다")
    keep = [i for i in items if i["id"] == KEEP_ID]
    if len(keep) != 1 or keep[0].get("price") != "76,230원":
        raise SystemExit("[x] 유지해야 할 76,230원 키링 상태가 예상과 다릅니다")
    items = [i for i in items if i["id"] != DEL_ID]

    # ---- 신규 9건 ----
    have = {i["id"] for i in items}
    links = {i.get("link") for i in items}
    added = []
    for it in ITEMS:
        if it["id"] in have:
            print("already present:", it["id"])
            continue
        if it["link"] in links:
            print("note: 같은 링크 상품이 이미 있음", it["id"])
        items.append(it)
        added.append(it["id"])

    d["items"] = items
    d["updated"] = "2026-12-16"
    d["notice"] = ("가격·재고·행사 기간은 2026-12-16 확인 기준이며, "
                   "판매처 사정에 따라 달라질 수 있습니다.")
    DATA.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("deleted 1 · added %d · total %d → %d" % (len(added), total_before, len(items)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
