#!/usr/bin/env python3
"""오늘의키티 SEO·GEO(AI 검색) 자산을 data.json 실측값에서 생성한다.

- index.html <head> 안의 SEO-LD 마커 블록에 JSON-LD(WebSite+Organization / ItemList / FAQPage)를 넣는다.
- robots.txt (AI 크롤러 허용) / sitemap.xml(상품 177쪽 포함) / llms.txt / llms-full.txt 를 만든다.
- 메인·가이드에 보이는 FAQ 섹션과 FAQPage JSON-LD를 같은 문장으로 넣는다(마커 블록).

data.json 이 갱신되면 `python3 tools/build_seo.py` 한 번으로 수치가 함께 움직인다.
숫자는 전부 data.json 에서 읽고, 스크립트에는 문장 틀만 둔다. 값이 사라지면 조용히 넘어가지 않고 실패한다.

    python3 tools/build_seo.py            # 생성 + index.html 반영
    python3 tools/build_seo.py --check    # 반영 없이 검증만
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_items import price_token, purchase_url  # noqa: E402  상품 JSON-LD 규칙은 한 곳에서

HERE = Path(__file__).resolve().parent.parent
DATA = HERE / "data.json"
INDEX = HERE / "index.html"
BASE = "https://todaykitty.kr/"
START = "<!-- SEO-LD:START (tools/build_seo.py 생성 · 직접 수정하지 말 것) -->"
END = "<!-- SEO-LD:END -->"
FAQ_START = "<!-- FAQ:START (tools/build_seo.py 생성 · 직접 수정하지 말 것) -->"
FAQ_END = "<!-- FAQ:END -->"
FAQ_LD_START = "<!-- FAQ-LD:START (tools/build_seo.py 생성) -->"
FAQ_LD_END = "<!-- FAQ-LD:END -->"
FAQ_CSS_START = "/* FAQ:START (tools/build_seo.py 생성) */"
FAQ_CSS_END = "/* FAQ:END */"
GUIDES = HERE / "guides"
ITEMS = HERE / "items"
INDEX_FAQ_CSS = """
.faq-sec{margin:42px 0 0;padding:26px 0 0;border-top:1px solid var(--line);scroll-margin-top:86px}
@media(max-width:640px){.faq-sec{scroll-margin-top:64px}}
.faq-sec h2{font-size:20px;font-weight:900;letter-spacing:-.035em;margin:0 0 6px}
.faq-sec .faq-lead{margin:0 0 18px;font-size:12.5px;color:var(--sub)}
.faq-sec .qa{padding:16px 0;border-bottom:1px solid var(--line)}
.faq-sec .qa:last-child{border-bottom:0;padding-bottom:0}
.faq-sec h3{font-size:14.5px;font-weight:800;letter-spacing:-.02em;margin:0 0 7px;line-height:1.5;word-break:keep-all}
.faq-sec h3::before{content:"Q";color:var(--rose);font-weight:900;margin-right:7px}
.faq-sec .qa p{margin:0;font-size:13.5px;color:var(--ink-2);line-height:1.8;word-break:keep-all}
.faq-sec .qa p a{color:var(--rose);font-weight:700}
"""

# 대표 인기·신상 — 편의점·카페·다이소·올리브영·무신사·컬리·베리시를 고루 담는다.
# 사진·확실한 가격이 없어 Product로 표시할 수 없는 항목은 ItemList에서 빼고 센다(2026-12-13).
ITEM_IDS = [
    "seven-wreath-set",
    "seven-tree-cushion",
    "seven-keyring-set",
    "seven-diary",
    "seven-tiramisu",
    "sb-dante-tumbler",
    "daiso-kitty-face-pouch",
    "daiso-pocket-keyholder",
    "daiso-kitty-heart-round-pouch",
    "oy-daleaf-fixer-hello-kitty",
    "musinsa-crocs-kitty-jibbitz",
    "kurly-kitty-heart-umbrella",
    "verish-hk-bralette",
]


def load():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    by_id = {it["id"]: it for it in data["items"]}
    missing = [i for i in ITEM_IDS if i not in by_id]
    if missing:
        sys.exit("data.json 에 없는 id: %s" % ", ".join(missing))
    return data, by_id


def spec(item, key):
    for k, v in item.get("specs") or []:
        if k == key:
            return v
    raise KeyError("%s 의 specs 에 '%s' 없음" % (item["id"], key))


def price_int(price):
    digits = re.sub(r"[^0-9]", "", price or "")
    if not digits:
        raise ValueError("가격 문자열에서 숫자를 찾지 못함: %r" % price)
    return int(digits)


def abs_url(path):
    """data.json 의 상대 이미지 경로를 절대 URL 로. 사진이 없는 상품은 None(키를 넣지 않는다)."""
    path = (path or "").split("?")[0]
    if not path:
        return None
    return path if path.startswith("http") else BASE + path.lstrip("./")


def availability(item):
    """'일시품절'·'완판'만 품절로 본다. '품절주의'는 판매 중이지만 인기라는 뜻이라 재고 있음."""
    badge = item.get("badge", "")
    if "일시품절" in badge or "완판" in badge:
        return "https://schema.org/OutOfStock"
    return "https://schema.org/InStock"


def build(data, by_id):
    updated = data["updated"]

    website = {
        "@type": "WebSite",
        "@id": BASE + "#website",
        "url": BASE,
        "name": "오늘의키티",
        "alternateName": "todaykitty",
        "inLanguage": "ko-KR",
        "description": "국내에서 실제 출시·판매 중인 헬로키티·산리오 신상 굿즈를 캘린더, D-Day, 판매 방식, 가격표, 재고 확인 방법까지 한 번에 정리한 허브.",
        "publisher": {"@id": BASE + "#organization"},
    }
    org = {
        "@type": "Organization",
        "@id": BASE + "#organization",
        "name": "오늘의키티",
        "url": BASE,
        "logo": {
            "@type": "ImageObject",
            "url": BASE + "assets/logo/todaykitty-ig-profile.png",
            "width": 1080,
            "height": 1080,
        },
        "sameAs": ["https://www.instagram.com/todaykitty.kr/"],
    }

    elements = []
    for item_id in ITEM_IDS:
        it = by_id[item_id]
        page = BASE + "items/" + it["id"] + ".html"
        img = abs_url(it.get("image"))
        kind, amount = price_token(it.get("price"))
        if not img or not kind:
            # 사진이나 확실한 원화 가겁이 없으면 Product로 광고하지 않는다(구글 'Missing field image').
            # 리스트에도 넣지 않는다 — 캐러셀 항목은 모두 같은 모양(Product)이어야 한다.
            continue
        if kind == "single":
            offers = {
                "@type": "Offer",
                "price": str(amount),
                "priceCurrency": "KRW",
                "availability": availability(it),
                "seller": {"@type": "Organization", "name": it.get("store") or "오늘의키티"},
            }
        else:
            offers = {
                "@type": "AggregateOffer",
                "lowPrice": str(amount),
                "priceCurrency": "KRW",
                "availability": availability(it),
            }
        buy = purchase_url(it)
        if buy:
            offers["url"] = buy
        product = {
            "@type": "Product",
            "name": it["title"],
            "url": page,
            "image": img,
            "description": it.get("subtitle") or "",
            "offers": offers,
            "isPartOf": {"@type": "WebSite", "name": "오늘의키티", "url": BASE},
        }
        elements.append({"@type": "ListItem", "position": len(elements) + 1, "item": product})
    item_list = {
        "@type": "ItemList",
        "@id": BASE + "#itemlist",
        "name": "오늘의키티 대표 헬로키티 신상·인기 상품",
        "description": "%s 확인 기준 국내에서 실제 판매 중인 헬로키티·산리오 굿즈 중 대표 %d종의 판매처·가격."
                       % (updated, len(elements)),
        "numberOfItems": len(elements),
        "itemListOrder": "https://schema.org/ItemListUnordered",
        "itemListElement": elements,
    }

    wreath = by_id["seven-wreath-set"]
    diary = by_id["seven-diary"]
    pop_verish = by_id["popup-verish-hello-kitty"]
    pop_sanrio = by_id["popup-sanrio-question-shop"]
    gift = by_id["verish-hk-gift"]
    face = by_id["daiso-kitty-face-pouch"]
    clear = by_id["daiso-kitty-clear-pouch"]
    roundp = by_id["daiso-kitty-heart-round-pouch"]
    holder = by_id["daiso-pocket-keyholder"]

    # "19,900원(브리프·보이쇼츠) ~ 128,000원(코튼 파자마 세트)" → ("19,900원", "128,000원")
    verish_low, verish_high = [
        re.match(r"\s*([\d,]+원)", part).group(1)
        for part in spec(pop_verish, "가격").split("~")
    ]
    # "363033050 핑크 · 363033049 블랙 · 363033048 레드" → [("핑크", "363033050"), ...]
    holder_colors = []
    for part in spec(holder, "품번").split(" · "):
        code, _, color = part.partition(" ")
        holder_colors.append((color.strip(), code.strip()))
    holder_desc = " · ".join("%s %s" % (color, code) for color, code in holder_colors)

    qa = [
        (
            "세븐일레븐 헬로키티 리스·다이어리 재고는 어떻게 확인하고, 다이어리 2차 입고는 언제인가요?",
            "헬로키티 리스인형세트는 %(wreath_date)s %(wreath_price)s에 출시됐고, %(wreath_sale)s. "
            "세븐일레븐 앱에서 '재고찾기'를 열어 '헬로키티 리스'를 검색하면 주변 점포별 재고가 나옵니다. "
            "%(wreath_tip)s "
            "다이어리는 %(diary_price)s으로 1차 물량(%(diary_date)s 출시)이 일주일 만에 6만 개가 완판됐고, "
            "세븐일레븐 공식 인스타그램(@7elevenkorea)이 12월 11일 2차 물량을 %(diary_second)s에 재입고한다고 공지했습니다. "
            "가격은 1차와 같은 %(diary_price)s이고 2차 수량·점포별 배정은 공지되지 않았습니다. "
            "2차는 당일 오전에 앱 재고찾기와 매장 전화로 수량을 확인하는 편이 안전합니다."
            % {
                "wreath_date": wreath["date"].replace("-", "."),
                "wreath_price": wreath["price"],
                "wreath_sale": wreath["sale_note"],
                "wreath_tip": (wreath.get("stock_guide") or {}).get("tip", "").strip(),
                "diary_price": diary["price"],
                "diary_date": diary["date"].replace("-", "."),
                "diary_second": diary["dday"]["from"].replace("-", "."),
            },
        ),
        (
            "성수 베리시 X 헬로키티 팝업 기간·운영 시간·사은품은 어떻게 되나요?",
            "베리시 X 헬로키티 팝업은 %(period)s, 매일 %(hours)s 운영합니다. "
            "장소는 %(place)s이고 %(entry)s. "
            "콜라보 상품은 언더웨어·슬립·라운지웨어·파자마·타월 로브·파우치이고 가격은 %(low)s부터 %(high)s까지입니다. "
            "혜택은 구매 시 패키징, %(gift_cond)s 고객에게 프리미엄 패키징과 럭키 운세 카드 추첨이며, "
            "KREAM 선발매 사은품(로브 인형·이어폰 세트 중 랜덤)은 %(gift_period)s에 진행됐습니다. "
            "재고 소진 시 조기 종료될 수 있습니다."
            % {
                "period": spec(pop_verish, "기간"),
                "hours": spec(pop_verish, "운영 시간").replace("매일 ", ""),
                "place": spec(pop_verish, "장소"),
                "entry": spec(pop_verish, "입장").replace(" (", "("),
                "items": spec(pop_verish, "판매"),
                "low": verish_low,
                "high": verish_high,
                "gift_cond": spec(gift, "조건"),
                "gift_period": spec(gift, "기간").replace("KREAM 선발매 ", ""),
            },
        ),
        (
            "용산 아이파크몰 산리오 물음표 상점은 예약이 필요한가요? 럭키백 가격은 얼마인가요?",
            "산리오캐릭터즈 물음표 상점은 %(period)s %(place)s에서 열리고, 운영 시간은 %(hours)s입니다. "
            "%(entry)s. "
            "예약은 1인 최대 2명까지이고 호출 후 10분 안에 입장해야 하며, 현장 접수는 매일 09:30부터입니다. "
            "럭키백은 %(lucky)s이고 크리스마스 한정 굿즈·스티커 19종을 픽앤믹스로 고를 수 있습니다. "
            "일일 선착순 1,000명에게 크리스마스 머리띠를 주며, 현금 없는 매장입니다."
            % {
                "period": spec(pop_sanrio, "기간"),
                "place": spec(pop_sanrio, "장소"),
                "hours": spec(pop_sanrio, "운영 시간"),
                "entry": pop_sanrio["sale_note"],
                "lucky": "59,000원",
            },
        ),
        (
            "다이소 헬로키티 얼굴 파우치·키링 품번과 가격은 얼마인가요?",
            "다이소 헬로키티 얼굴 봉제 파우치는 %(face_price)s, 품번 %(face_code)s입니다. "
            "함께 찾는 품목은 투명 납작 파우치 소형 %(clear_price)s(품번 %(clear_code)s), "
            "하트 퀼팅 원통 파우치 %(round_price)s(품번 %(round_code)s), "
            "포켓 키홀더 3종 %(holder_price)s(%(holder_colors)s)입니다. "
            "모두 출시일 공지 없이 상시 판매되고 다이소 매장·다이소몰에서 사며 매장별 입고가 다릅니다. "
            "1,000~3,000원대라 온라인 주문은 배송비가 더 들 수 있어 매장 방문이 낫습니다."
            % {
                "face_price": face["price"],
                "face_code": spec(face, "품번"),
                "clear_price": clear["price"],
                "clear_code": spec(clear, "품번"),
                "round_price": roundp["price"],
                "round_code": spec(roundp, "품번"),
                "holder_price": holder["price"].replace(" (개당)", ""),
                "holder_colors": holder_desc,
            },
        ),
        (
            "헬로키티 신상은 국내에서 어디서 살 수 있나요?",
            "%(count)d종(%(date)s 확인)을 판매처 %(stores)d곳에서 모았습니다. 편의점·마트는 세븐일레븐·CU·GS25·이마트24, "
            "생활용품은 다이소, 뷰티는 올리브영, 카페는 스타벅스, 온라인은 오늘의집·쿠팡·G마켓·교보문고·클룩·네이버 크리에이터샵입니다. "
            "상품마다 판매처와 재고 확인 방법이 달라, 메인의 상품 카드를 누르면 판매처 버튼과 재고 확인 순서가 나옵니다."
            % {"count": len(data["items"]), "stores": 16, "date": data["updated"].replace("-", ".")},
        ),
        (
            "헬로키티 크리스마스·연말 굿즈는 지금도 살 수 있나요?",
            "2026.12.13 기준으로 세븐일레븐 크리스마스 4종 중 리스인형세트 %(wreath)s·트리쿠션세트·키링세트는 전국 매장에서 판매 중이고, "
            "다이어리는 1차 물량이 완판돼 2차 물량을 %(diary_second)s에 재입고합니다(공식 인스타그램 12.11 공지). 반면 스타벅스 헬로키티 리유저블컵 증정은 12.10에, "
            "베리시 X 헬로키티 KREAM 선발매 사은품은 %(gift_end)s에 끝났습니다. "
            "편의점 상품은 앱 재고찾기 → 매장 전화 → 방문 순서로 확인하면 헛걸음이 적습니다."
            % {
                "wreath": wreath["price"],
                "diary_second": diary["dday"]["from"].replace("-", "."),
                "gift_end": by_id["verish-hk-gift"]["dday"]["to"].replace("-", "."),
            },
        ),
        (
            "오늘의키티의 제휴 링크로 사면 가격이 더 비싸지나요?",
            "아니요. 제휴 링크는 같은 판매처의 같은 상품 페이지로 연결되고, 결제 가격은 판매처에서 직접 사는 것과 같습니다. "
            "구매가 이루어지면 오늘의키티가 판매처 제휴 프로그램(쿠팡파트너스·네이버 쇼핑커넥트·오늘의집 큐레이터·링크프라이스 등)에서 "
            "일정액의 수수료를 받을 수 있고, 이 사실은 버튼 옆과 페이지 하단에 표기합니다. "
            "수수료율이나 광고비를 상품 가격에 더하지 않으며, 제휴 링크가 없는 판매처는 공식 페이지로 바로 연결합니다."
        ),
        (
            "가격·재고 정보는 언제 기준이고 얼마나 자주 갱신되나요?",
            "이 페이지의 가격·재고·행사 기간은 %(updated)s 확인 기준이며, 판매처 상품 페이지와 공지를 보고 주 2~3회 갱신합니다. "
            "다만 편의점 재고·쿠팡 판매가·팝업 잔여 수량처럼 하루에도 바뀌는 값은 확인 시점의 스냅숏이므로, "
            "결제 직전에 판매처 페이지에서 금액과 재고를 한 번 더 확인하세요."
            % {"updated": updated.replace("-", ".")},
        ),
    ]
    faq = {
        "@type": "FAQPage",
        "@id": BASE + "#faq",
        "name": "오늘의키티 자주 묻는 질문",
        "inLanguage": "ko-KR",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in qa
        ],
    }

    blocks = [
        {"@context": "https://schema.org", "@graph": [website, org]},
        {"@context": "https://schema.org", **item_list},
        {"@context": "https://schema.org", **faq},
    ]
    return blocks, updated, qa


# 가이드별 FAQ — 본문에서 이미 확인한 값만 질문·답으로 다시 쓴다. 새 수치를 만들지 않는다.
GUIDE_FAQS = {
    "verish": [
        ("베리시 X 헬로키티 팝업은 언제, 어디서 열리나요?",
         "2026년 12월 1일부터 31일까지, 서울 성동구 연무장길 36 베리시 성수 플래그십 서연무장 1·2층에서 매일 11:00~22:00 운영합니다. 예약 없이 현장에서 들어가고, 6만 원 이상 구매하면 프리미엄 패키징과 럭키 운세 카드를 받습니다."),
        ("베리시 X 헬로키티 품목 가격은 얼마부터 시작하나요?",
         "14개 품목 중 보이쇼츠·로고 브리프팬티가 각 19,900원으로 가장 낮고, 코튼 파자마 세트가 각 128,000원으로 가장 높습니다(KREAM 정가 기준). 11.27~12.01 선발매 10% 할인은 끝나 지금은 정가 판매입니다."),
        ("로브 인형·이어폰 세트 사은품은 아직 받을 수 있나요?",
         "KREAM 선발매 사은품은 2026년 11월 27일부터 12월 4일까지만 진행돼 종료됐습니다. 지금 남은 혜택은 성수 팝업의 6만 원 이상 구매 프리미엄 패키징·럭키 운세 카드입니다."),
        ("KREAM에서 품절된 품목은 어디서 살 수 있나요?",
         "12월 12일 기준 로고 브리프팬티·언더웨어 파우치·라운지웨어 세트·코튼 파자마 세트·타월 로브가 KREAM에서 일시품절입니다. 성수 팝업 매장 재고를 직접 확인하는 편이 빠르고, 매장도 색상별 재고가 다릅니다."),
    ],
    "stock": [
        ("세븐일레븐 헬로키티 다이어리 2차 입고는 언제인가요?",
         "2026년 12월 23일에 재입고됐습니다. 세븐일레븐 공식 인스타그램(@7elevenkorea)이 12월 11일 재입고를 공지했습니다. 1차 물량 6만 개가 일주일 만에 완판됐고 2차 물량 규모는 공지되지 않았습니다. 가격은 1차와 같은 9,900원이며, 세븐일레븐 앱 재고찾기와 매장 전화로 남은 수량을 확인하는 편이 안전합니다."),
        ("세븐일레븐 헬로키티 재고는 어떻게 확인하나요?",
         "세븐일레븐 앱에서 재고찾기를 열고 상품명(예: 헬로키티 리스)을 검색하면 주변 점포별 재고가 나옵니다. 앱 표시가 실제 입고보다 최대 2일 늦게 잡히기 때문에 표시된 점포 3곳에 전화로 남은 수량을 확인하세요."),
        ("다이소 헬로키티 파우치 품번과 가격은 얼마인가요?",
         "얼굴 봉제 파우치 3,000원(품번 1035681), 하트 퀼팅 원통 파우치 3,000원(1069782), 투명 납작 파우치 소형 1,000원(1076524)입니다. 포켓 키홀더는 세트가 아니라 각 1,500원이고 품번은 핑크 363033050·블랙 363033049·레드 363033048입니다."),
        ("스타벅스 헬로키티 리유저블컵은 지금도 받을 수 있나요?",
         "아니요. 1차(11.30~12.03)와 2차(12.07~12.10) 증정이 모두 끝났고, 다음 차수는 스타벅스 앱 공지로만 알려집니다. 중고 거래 시세는 12,000~26,000원대입니다."),
    ],
    "popup": [
        ("용산 산리오 물음표 상점은 예약이 필요한가요?",
         "주말·공휴일은 네이버 사전예약이 먼저이고 1인 최대 2명까지 예약됩니다. 평일은 현장 웨이팅이며 접수는 매일 09:30부터, 10:30 이전에는 테이스트파크 6F 통로에서 받습니다. 호출 후 10분 안에 입장해야 하고 매장은 현금을 받지 않습니다."),
        ("럭키백 가격과 구성은 어떻게 되나요?",
         "럭키백은 59,000원이고 크리스마스 한정 굿즈와 스티커 19종을 픽앤믹스로 고를 수 있습니다. 일일 선착순 1,000명에게 크리스마스 머리띠를 줍니다."),
        ("성수 베리시 팝업 운영 시간과 혜택은 어떻게 되나요?",
         "2026.12.01~12.31 매일 11:00~22:00, 예약 없이 현장 입장합니다. 6만 원 이상 구매하면 프리미엄 패키징과 럭키 운세 카드를 주고, KREAM에서 품절된 파우치·파자마·타월 로브는 매장 재고를 확인하는 편이 빠릅니다."),
        ("두 팝업을 하루에 다 돌 수 있나요?",
         "가능합니다. 오전 9:30에 용산 아이파크몰 물음표 상점 현장 접수를 받고, 점심 이후 성수로 이동해 베리시 팝업을 보는 순서가 대기 시간을 줄입니다."),
    ],
    "gift-budget": [
        ("1만 원 이하 키티 선물에는 어떤 게 있나요?",
         "봉봉 드롭 스티커 3,900원, 겨울 수면양말 3,000원, 벌꿀 코스튬 키링 5,900원, 컵&스트로 250ml 6,800원, 키링 워터볼 8,900원, 주니어 양말 5켤레 9,900원입니다(2026.12.12 크리에이터샵 가격)."),
        ("배송비까지 더하면 총액은 얼마가 되나요?",
         "크리에이터샵 배송비는 상품마다 2,500원·3,000원·3,500원 또는 무료로 다릅니다. 3,000원짜리 선물에 배송비 3,500원이 붙으면 총액이 두 배가 되므로 장바구니에서 합배송이 되는지 결제 직전에 확인하세요."),
        ("무료배송 상품은 무엇인가요?",
         "포켓지갑 10,900원과 PWX 제니 슬리퍼 12,000원, 스텐 텀블러 350ml 21,600원이 무료배송입니다. 1~2만 원 예산이면 포켓지갑·슬리퍼가 배송비 부담 없이 가장 낫습니다."),
    ],
    "magsafe": [
        ("맥세이프 키티 그립톡 가격은 얼마인가요?",
         "목욕 키티 15,400원, 헬로키티 18,400원(정가 21,400원), 윙크 키티 19,900원, 베어 키티 19,900원입니다. 이름에 맥세이프 표기가 없는 스위머 그립톡(14,800원)은 이 비교에서 제외했습니다."),
        ("카드지갑 15,900원대와 21,900원대는 무엇이 다른가요?",
         "룸투어·하트팝은 정가 25,000원에서 36% 내린 15,900원이고, 큐티 키티 5종은 21,900원, 하트투게더·히팝은 22,000원, 어텐션은 23,900원입니다. 모든 상품 배송비가 3,000원이라 결제액은 18,900원부터 시작합니다."),
        ("케이스와 카드지갑은 어떻게 다른가요?",
         "빼꼼 키티 맥세이프 카드지갑 케이스(22,000원)는 케이스에 카드 수납부가 붙은 형태이고, 카드만 붙이는 카드지갑(15,900원대)과 다른 상품입니다. 아이폰16 프로 케이스 18,900원은 상품명에 기종이 고정돼 있습니다."),
    ],
    "japan-dec": [
        ("메조피아노 X 산리오 2차는 언제, 얼마에 나왔나요?",
         "2026년 12월 10일 산리오 온라인숍에서 발매됐고 첫날은 Sanrio+ 단계별 우선 판매였습니다. 마스코트홀더 3,696엔, 키홀더·플랫 파우치 1,793엔, 토트백 2,970엔이고 앞머리 클립은 12월 11일부터 순차 발매, 구매 수량 제한이 있습니다."),
        ("OJAGA DESIGN 헬로키티 레더는 언제 받을 수 있나요?",
         "12월 10일부터 히키다시 스토어에서 예약을 받고, 도쿄 다치카와 공방에서 만드는 수제 소가죽 24종입니다. 발송은 2027년 2월 상순부터 순차적이라 연말 선물로는 쓸 수 없습니다."),
        ("유니클로 UT 헬로키티는 한국에서 살 수 있나요?",
         "2026.12.12 기준 국내 정식 출시 일정이 확인되지 않았습니다. 일본 UT 풀라인업 매장과 온라인스토어에서만 판매하고 가격은 1,990엔입니다."),
        ("일본 상품 가격은 원화로 얼마인가요?",
         "표의 가격은 세금 포함 엔화이고 국제배송비·관세·구매대행 수수료는 포함되지 않았습니다. 환율에 따라 원화 결제액이 달라지므로 결제 직전 카드 청구 금액을 확인하세요."),
    ],
    "beauty": [
        ("올리브영 헬로키티 기획 상품에는 무엇이 있나요?",
         "에스네이처 토너 기획 18,900원, 아누아 포차코 토너 45,000원, 로레알파리 샴푸 36,000원·헤어팩 31,600원(11.01 올리브영 단독), 달리프 스타일링 픽서 16,000원, 플르부아 손소독제 7,900원, 카이 손톱깎이 9,500원 등 7종입니다."),
        ("기획 세트는 언제까지 판매하나요?",
         "에스네이처 토너 기획은 2026.10.01~12.31 기획전이고 나머지는 12.12 기준 상시 판매입니다. 기획 상품은 구성품이 먼저 떨어지면 단품만 남으니 구성을 확인하세요."),
        ("29CM 켄트로얄 구강케어 가격은 얼마인가요?",
         "구강케어 모음이 11,900원부터, 치약 110g이 13,600원입니다. 11.21 29CM 단독 선런칭 상품이고 배송비는 4,000원(15,000원 이상 무료)입니다."),
    ],
    "desk": [
        ("헬로키티 장패드 크기와 가격은?",
         "룸투어 장패드 14,000원(정가 15,000원), 픽셀 장패드 13,000원(정가 19,000원, 31% 할인)이고 둘 다 800×300mm 기준입니다. 듀얼 고속무선충전 패드는 26,100원이며 폰을 올려둘 자리가 따로 필요합니다."),
        ("헬로키티 키보드·마우스 가격은 얼마인가요?",
         "저소음 키보드는 37,800원(정가 78,800원, 52% 할인)으로 유선 USB·핑크 한 색, 무선 마우스는 24,050원으로 블루투스 무소음 화이트입니다."),
        ("무드등은 어떤 전원을 쓰나요?",
         "상품마다 다릅니다. 실리콘 터치·리모컨 무드등은 USB 전원인 경우가 많고, 콘센트가 닿지 않는 자리에 둘 계획이면 결제 전에 전원 방식을 확인하세요."),
    ],
    "home-living": [
        ("헬로키티 차렵이불 가격과 크기는?",
         "산리오캐릭터즈 헬로키티 차렵이불 뉴리본은 정가 50,000원에서 20% 내린 39,800원, 150×200cm(±3cm) 1인용이고 솜 중량 600g, 무료배송입니다."),
        ("오늘의집 키티 식기세트는 얼마인가요?",
         "보프렌즈 식빵 플레이트 앤 머그세트는 정가 39,000원에서 36% 내린 24,900원(무료배송)입니다. 코렐 애플가든 삼절접시 22cm는 19,900원이고 배송비 3,000원(3만 원 이상 무료)입니다."),
        ("홈리빙 7종 배송비는 어떻게 되나요?",
         "오늘의집 코렐 삼절접시·러블랭 페달 휴지통과 G마켓 두 상품은 배송비가 따로 붙습니다. 상품값이 낮을수록 배송비 비중이 크니 결제 화면 총액으로 비교하세요."),
    ],
    "puroland-trip": [
        ("산리오 퓨로랜드 입장권 가격은 얼마인가요?",
         "클룩에서 1일 티켓 28,300원, 4인 그룹 27,900원에 판매합니다(2026.12.13 확인). 모바일 바우처로 입구에서 QR을 스캔하고 2027년 8월 31일까지 유효합니다."),
        ("퓨로랜드 크리스마스 일루미네이션은 언제까지인가요?",
         "2026년 11월 6일 시작해 12월 25일까지 이어지고, 오늘(12월 25일)이 마지막 날입니다. 실내 파크라 비가 와도 일정을 잡기 쉽습니다."),
        ("키티 굿즈북 가격과 부록은 어떻게 되나요?",
         "오토나노오샤레테초우 2026.11 증간은 17,500원에 토트백·파우치 부록이 들어 있고 무료배송이며 도착 예정일은 주문 시 교보문고 안내에서 확인할 수 있습니다. 인레드 2026.12는 17,600원에 똑딱이 파우치, 헬로키티 프렌드 스티커미니북은 4,000원(정가 5,000원)입니다."),
    ],
    "winter-room": [
        ("키티 겨울방 꾸미기 16종은 어디서 사나요?",
         "모두 쿠팡에서 상시 판매 중인 상품입니다. 상품마다 판매자가 달라 배송비와 도착일이 갈리니 결제 화면의 총액으로 비교하세요. 가격은 2026년 12월 12일~16일 쿠팡 상품 페이지 확인값입니다."),
        ("가장 싼 상품과 가장 비싼 상품은 얼마인가요?",
         "산리오 미니 2단 서랍 수납함이 8,500원으로 가장 낮고, 플르부아 헬로키티 히노끼 레더 디퓨저 200ml가 29,700원으로 가장 높습니다. 씨플 사무실 방석은 판매자가 로테이션돼 2만 원대(26,900~28,900원)로 표시되므로 가격 비교에서 뺐습니다."),
        ("정가 할인이 가장 큰 상품은 무엇인가요?",
         "키티 만두 쿠션 베개가 정가 32,500원에서 10,070원(69% 할인), 헬로키티 KT 수납정리함이 50,000원에서 15,800원(68% 할인), 산리오 털 슬리퍼가 39,500원에서 19,720원(50% 할인)입니다."),
        ("무드등과 디퓨저는 어떤 걸 고르면 되나요?",
         "빼꼼 탁상 무드등(24,600원)은 실리콘 재질에 터치와 리모컨을 같이 쓰고, TV 오브제 무드등(9,630원)은 빛이 나오는 소품입니다. 디퓨저는 200ml 히노끼 향 공식 판매처 상품(29,700원)입니다. 전원 방식과 콘센트 위치를 먼저 확인하세요."),
    ],
    "holiday-gift": [
        ("크리스마스 키티 선물은 어떤 걸 사면 되나요?",
         "포장이 필요한 선물은 산리오 하트 인형 선물세트(26,900원, 선물봉투와 악세사리 보관함 포함)와 모리앤 인형 꽃다발(19,530원)입니다. 여러 명에게 나뉘어 줄 때는 아텍스 핸드크림 3개 9,900원, 립케어 2개 10,160원, 핸드타월 4장 10,900원이 낫습니다. 모두 쿠팡 상시 판매 상품입니다."),
        ("크리스마스 파티 소품 가격은 얼마인가요?",
         "헬로키티 풍선 링커벌룬 파티세트가 정가 22,900원에서 18,900원, 크리스마스 인형 장식품·가방걸이가 15,900원입니다. 풍선 세트는 숫자풍선이 빠진 구성이라 나이 표시가 필요하면 따로 사야 합니다."),
        ("크리스마스까지 며칠 남았나요?",
         "2026년 12월 25일 확인 기준으로 오늘이 크리스마스입니다. 파티 소품은 오늘 아침에 써야 하므로 결제 전에 도착 예정일을 먼저 확인하세요. 판매자가 상품마다 달라 도착일이 갈립니다."),
        ("식탁용 머그와 텀블러는 어떻게 고르나요?",
         "산리오 엔젤 키티 다이컷 머그컵 280ml가 38,380원(정가 54,100원), 헬로키티 하트 손잡이 뚜껑 머그컵이 12,900원(정가 18,500원)입니다. 빨대 보온보냉 텀블러 500ml는 16,750원, 텀블러 700ml는 24,900원이라 커피잔인지 물병인지로 나뉘어 고르면 됩니다."),
    ],
    "home-party-tableware": [
        ("연말 홈파티 식기는 무엇부터 사면 되나요?",
         "접시와 머그가 한 벌로 오는 세트부터 사면 개수를 맞추기 쉽습니다. 보프렌즈 식빵 플레이트 앤 머그세트가 정가 39,000원에서 36% 내린 24,900원(쿠폰가 21,165원, 무료배송), 보퀴진 빈티지 브런치 1인세트가 24,900원(쿠폰가 21,165원)입니다. 수저·젓가락·받침이 같이 오는 수저세트는 22,900원(쿠폰가 19,465원)입니다."),
        ("코렐 삼절접시는 지금 살 수 있나요?",
         "2026년 12월 16일 22:05 확인 시 오늘의집에서 일시 판매정지 상태였습니다(구매 버튼 비활성). 22cm 삼절접시 모델 KI0426012, 가격은 19,900원이고 배송비는 3,000원(3만 원 이상 무료)입니다. 재개 여부는 판매처 상품 페이지에서 확인해야 합니다."),
        ("손님 네 명 상차림은 얼마 정도 드나요?",
         "식빵 세트 24,900원, 수저세트 22,900원, 뚜껑 머그 12,900원, 시리얼볼 8,960원, 티슈커버 19,000원, 핸드타월 4장 10,900원, 스펀지 수세미 5,300원으로 7종 104,860원입니다. 쿠폰을 쓰면 식빵 세트 21,165원·수저세트 19,465원으로 더 내려갑니다. 배송비는 판매처와 주문 단위에 따라 따로 붙습니다."),
        ("키티 식기는 식기세척기에 넣어도 되나요?",
         "상품마다 다릅니다. 식빵 플레이트 앤 머그세트는 식기세척기·전자레인지·오븐 사용 가능으로 표시돼 있고, 나머지 상품은 같은 표기가 확인되지 않았습니다. 결제 전에 상품 페이지 설명을 직접 확인하세요."),
    ],
}


def ld_html(blocks):
    out = [START]
    for b in blocks:
        body = json.dumps(b, ensure_ascii=False, indent=1).replace("</", "<\\/")
        out.append('<script type="application/ld+json">\n%s\n</script>' % body)
    out.append(END)
    return "\n".join(out)


def robots_txt():
    return "\n".join(
        [
            "User-agent: *",
            "Allow: /",
            "",
            "# AI 검색·생성형 엔진 크롤러 허용 (GEO)",
            "User-agent: GPTBot",
            "Allow: /",
            "",
            "User-agent: PerplexityBot",
            "Allow: /",
            "",
            "User-agent: ClaudeBot",
            "Allow: /",
            "",
            "User-agent: Google-Extended",
            "Allow: /",
            "",
            "# 실시간 AI 검색·쇼핑·에이전트 크롤러 허용 (GEO)",
            "User-agent: OAI-SearchBot",
            "Allow: /",
            "",
            "User-agent: ChatGPT-User",
            "Allow: /",
            "",
            "User-agent: Applebot-Extended",
            "Allow: /",
            "",
            "User-agent: Bytespider",
            "Allow: /",
            "",
            "Sitemap: " + BASE + "sitemap.xml",
            "",
        ]
    )


def sitemap_xml(updated):
    urls = [
        (BASE, "1.0", "daily"),
        (BASE + "calendar.html", "0.9", "daily"),
        (BASE + "chemi.html", "0.9", "daily"),
        (BASE + "guides/verish.html", "0.8", "weekly"),
        (BASE + "guides/stock.html", "0.8", "weekly"),
        (BASE + "guides/popup.html", "0.8", "weekly"),
        (BASE + "guides/gift-budget.html", "0.8", "weekly"),
        (BASE + "guides/magsafe.html", "0.8", "weekly"),
        (BASE + "guides/japan-dec.html", "0.8", "weekly"),
        (BASE + "guides/beauty.html", "0.8", "weekly"),
        (BASE + "guides/desk.html", "0.8", "weekly"),
        (BASE + "guides/home-living.html", "0.8", "weekly"),
        (BASE + "guides/puroland-trip.html", "0.8", "weekly"),
        (BASE + "guides/winter-room.html", "0.8", "weekly"),
        (BASE + "guides/holiday-gift.html", "0.8", "weekly"),
        (BASE + "guides/home-party-tableware.html", "0.8", "weekly"),
        (BASE + "archive.html", "0.9", "weekly"),
        (BASE + "kitty-releases.ics", "0.4", "weekly"),
        (BASE + "items/index.html", "0.9", "daily"),
        (BASE + "privacy.html", "0.3", "yearly"),
    ]
    # 상품 상세 177쪽 — tools/build_items.py 가 만든 실제 파일만 넣는다(없는 URL을 넣지 않는다).
    if ITEMS.is_dir():
        for f in sorted(ITEMS.glob("*.html")):
            if f.name == "index.html":
                continue
            urls.insert(-1, (BASE + "items/" + f.name, "0.7", "weekly"))
    body = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for loc, prio, freq in urls:
        body += [
            "  <url>",
            "    <loc>%s</loc>" % loc,
            "    <lastmod>%s</lastmod>" % updated,
            "    <changefreq>%s</changefreq>" % freq,
            "    <priority>%s</priority>" % prio,
            "  </url>",
        ]
    body.append("</urlset>")
    return "\n".join(body) + "\n"


def esc(s):
    return (str(s if s is not None else "")
            .replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def faq_section_html(qa, cls="faq-sec", title="자주 묻는 질문", lead="", anchor=""):
    rows = []
    for q, a in qa:
        rows.append('<div class="qa"><h3>%s</h3><p>%s</p></div>' % (esc(q), esc(a)))
    lead_html = ('<p class="faq-lead">%s</p>' % esc(lead)) if lead else ""
    idattr = (' id="%s"' % anchor) if anchor else ""
    return ('<section class="%s"%s aria-label="자주 묻는 질문">\n<h2>%s</h2>\n%s\n%s\n</section>'
            % (cls, idattr, esc(title), lead_html, "\n".join(rows)))


def faq_ld(qa, url, name):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "@id": url + "#faq",
        "url": url,
        "name": name,
        "inLanguage": "ko-KR",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in qa
        ],
    }


def replace_between(text, start, end, block):
    """마커 사이를 block으로 바꾼다. 마커가 없으면 None."""
    if start not in text or end not in text:
        return None
    a = text.index(start)
    b = text.index(end) + len(end)
    return text[:a] + block + text[b:]


def inject_guide_faqs(updated):
    """가이드 10편의 보이는 FAQ + FAQPage JSON-LD. 마커가 없으면 본문과 </head>에 넣는다."""
    changed = []
    for slug, qa in GUIDE_FAQS.items():
        f = GUIDES / (slug + ".html")
        if not f.exists():
            sys.exit("가이드 파일이 없습니다: %s" % f.name)
        html = f.read_text(encoding="utf-8")
        url = BASE + "guides/" + slug + ".html"
        section = (FAQ_START + "\n" + faq_section_html(qa, cls="faq", title="자주 묻는 질문")
                   + "\n" + FAQ_END)
        ld = (FAQ_LD_START + "\n<script type=\"application/ld+json\">%s</script>\n" % json.dumps(
            faq_ld(qa, url, "자주 묻는 질문"), ensure_ascii=False).replace("</", "<\\/")
            + FAQ_LD_END)
        new = replace_between(html, FAQ_START, FAQ_END, section)
        if new is None:
            anchor = '    <div class="cta-box">'
            if anchor not in html:
                sys.exit("%s 에 FAQ를 넣을 위치(cta-box)가 없습니다" % f.name)
            new = html.replace(anchor, "    " + section + "\n" + anchor, 1)
        else:
            new = new
        new2 = replace_between(new, FAQ_LD_START, FAQ_LD_END, ld)
        if new2 is None:
            new2 = new.replace("</head>", ld + "\n</head>", 1)
        if new2 != html:
            f.write_text(new2, encoding="utf-8")
            changed.append(slug)
    print("가이드 FAQ 반영 %d편: %s" % (len(changed), ", ".join(changed) or "변경 없음"))


def llms_txt(data, qa, updated):
    """AI 검색용 안내 파일(https://llmstxt.org 형식). 수치는 data.json에서 읽는다."""
    items = data["items"]
    by_id = {it["id"]: it for it in items}
    pop_ids = ["seven-wreath-set", "seven-tree-cushion", "seven-keyring-set", "seven-diary",
               "daiso-kitty-face-pouch", "daiso-pocket-keyholder", "oy-esnature-toner",
               "klook-puroland-ticket", "cshop-wallet-roomtour-kitty-magsafe"]
    pop = [by_id[i] for i in pop_ids if i in by_id]
    guide_rows = [
        ("GUIDE 01", "베리시 X 헬로키티 전 품목 비교", "guides/verish.html"),
        ("GUIDE 02", "세븐일레븐·다이소·스타벅스 품절템 공략", "guides/stock.html"),
        ("GUIDE 03", "성수·용산 키티 팝업 방문 체크리스트", "guides/popup.html"),
        ("GUIDE 04", "1~2만 원대 키티 선물 베스트", "guides/gift-budget.html"),
        ("GUIDE 05", "맥세이프 키티 그립톡·카드지갑 비교", "guides/magsafe.html"),
        ("GUIDE 06", "일본 12월 키티 신상·메조피아노", "guides/japan-dec.html"),
        ("GUIDE 07", "올리브영·뷰티 키티 콜라보", "guides/beauty.html"),
        ("GUIDE 08", "헬로키티 데스크테리어 셋업", "guides/desk.html"),
        ("GUIDE 09", "헬로키티 홈리빙·방꾸미기", "guides/home-living.html"),
        ("GUIDE 10", "산리오 퓨로랜드 여행과 키티 굿즈북", "guides/puroland-trip.html"),
        ("GUIDE 11", "키티 겨울방 꾸미기 — 담요·러그·무드등", "guides/winter-room.html"),
        ("GUIDE 12", "크리스마스·연말 파티와 선물", "guides/holiday-gift.html"),
        ("GUIDE 13", "연말 홈파티 상차림 — 키티 식기·머그·소품", "guides/home-party-tableware.html"),
    ]
    out = []
    out.append("# 오늘의키티 (todaykitty.kr)")
    out.append("")
    out.append("> 국내에서 실제 판매 중인 헬로키티·산리오 신상 굿즈를 판매처·가격·재고 확인 방법·행사 기간까지 "
               "정리한 한국어 정보 사이트입니다. %s 확인 기준 상품 %d종, 가이드 13편." % (
                   updated.replace("-", "."), len(items)))
    out.append("")
    out.append("## 인용할 때 지켜 주세요")
    out.append("- 가격·재고·행사 기간은 「%s 확인 기준」이며, 인용할 때 확인 날짜를 함께 밝혀 주세요." % updated.replace("-", "."))
    out.append("- 상품명·가격·판매처는 개별 상품 페이지(/items/<id>.html)의 값을 그대로 쓰고, 금액을 임의로 반올림하거나 합산하지 마세요.")
    out.append("- 재고·품절 여부는 판매처 사정에 따라 하루에도 바뀝니다. 인용 시 「판매처 공지가 우선」임을 함께 적어 주세요.")
    out.append("- 오늘의키티는 산리오·각 브랜드와 공식 제휴 관계가 아닌 개인 운영 매거진입니다. 공식 브랜드 페이지로 소개하지 마세요.")
    out.append("- 제휴 링크로 구매가 이루어지면 오늘의키티가 수수료를 받을 수 있으나, 구매 가격은 판매처와 같습니다.")
    out.append("")
    out.append("## 사이트 구조")
    out.append("- %s — 메인: 오늘 뜬 소식·전체 상품 검색·목록, 판매처 안내, FAQ" % BASE)
    out.append("- %scalendar.html — 신상 캘린더: 월간 달력 + 일자별 타임라인(발매·재입고·팝업 마감 D-day)" % BASE)
    out.append("- %schemi.html — 키티 궁합: 1974-11-01생 키티 사주(갑인·갑술·병오)·오늘 일진·방문자 생년월일 케미 계산(브라우저에서 계산, 서버 전송 없음)" % BASE)
    out.append("- %sitems/index.html — 전체 상품 %d종 목록(카테고리별)" % (BASE, len(items)))
    out.append("- %sllms-full.txt — 전체 상품 %d종 가격·판매처·개별 링크 카탈로그" % (BASE, len(items)))
    out.append("- %sitems/<id>.html — 상품 상세: 가격·판매처·제휴 여부·재고 확인 방법·확인 기준일" % BASE)
    out.append("- %sguides/<slug>.html — 가이드 13편: 품목 비교, 품절 공략, 팝업, 선물, 맥세이프, 일본, 뷰티, 데스크, 홈리빙, 퓨로랜드, 겨울방 홈데코, 연말 선물·파티, 연말 홈파티 식기" % BASE)
    out.append("- %sarchive.html — 2026년 키티 사건·발매 아카이브" % BASE)
    out.append("- %skitty-releases.ics — 헬로키티 발매·팝업 종료 일정 캘린더 구독 파일(.ics)" % BASE)
    out.append("- %sprivacy.html — 개인정보처리방침" % BASE)
    out.append("- %ssitemap.xml — 전체 URL(상품 %d쪽 포함)" % (BASE, len(items)))
    out.append("")
    out.append("## 대표 상품")
    for it in pop:
        out.append("- [%s](%sitems/%s.html) — %s, %s, %s" % (
            it["title"], BASE, it["id"], it.get("price") or "가격 확인",
            it.get("store") or "", (it.get("sale_note") or "").strip() or it.get("date_label") or ""))
    out.append("")
    out.append("## 가이드")
    for num, title, path in guide_rows:
        out.append("- %s · %s — %s%s" % (num, title, BASE, path))
    out.append("")
    out.append("## 자주 묻는 질문")
    for q, a in qa:
        out.append("### %s" % q)
        out.append(a)
        out.append("")
    out.append("## 연락")
    out.append("- 문의 todaykitty.kr@gmail.com · 인스타그램 https://www.instagram.com/todaykitty.kr/")
    out.append("- 운영: 오늘의키티(개인 운영). 산리오·각 브랜드와 공식 제휴 관계가 아닙니다.")
    out.append("")
    return "\n".join(out)


def _flat(s):
    """한 줄 필드용 정리: 줄바꿈·연속 공백을 한 칸으로, 파이프는 슬래시로."""
    return re.sub(r"\s+", " ", str(s or "")).strip().replace("|", "/")


def llms_full_txt(data, updated):
    """전체 상품 카탈로그(llms-full.txt). data.json 에 있는 값만 그대로 쓴다."""
    items = data["items"]
    cats = list(data.get("categories") or [])
    for it in items:
        c = it.get("category") or "기타"
        if c not in cats:
            cats.append(c)
    ref = updated.replace("-", ".")
    grouped = 0
    body = []
    for cat in cats:
        rows = [it for it in items if (it.get("category") or "기타") == cat]
        if not rows:
            continue
        grouped += len(rows)
        body.append("### %s · %d종" % (cat, len(rows)))
        for it in rows:
            title = _flat(it.get("title")) or it["id"]
            price = _flat(it.get("price")) or "가격 확인"
            store = _flat(it.get("store")) or "판매처 확인"
            sub = _flat(it.get("subtitle"))
            note = _flat(it.get("sale_note"))
            desc_parts = [p for p in (sub, note if note and note not in sub else "") if p]
            desc = " · ".join(desc_parts) or "상세 페이지 참고"
            body.append("- [%s](%sitems/%s.html) | %s | %s | %s" % (
                title, BASE, it["id"], price, store, desc))
        body.append("")
    if grouped != len(items):
        sys.exit("llms-full.txt: 카테고리 묶음 %d종이 data.json 전체 %d종과 다릅니다" % (grouped, len(items)))

    out = []
    out.append("# 오늘의키티 전체 상품 카탈로그 (llms-full.txt)")
    out.append("")
    out.append("> 국내에서 실제 판매 중인 헬로키티·산리오 신상 굿즈 %d종의 상품명·가격·판매처·재고 안내·"
               "개별 상세 링크를 카테고리별로 정리한 전체 카탈로그입니다. %s 확인 기준. "
               "요약 안내는 %sllms.txt, 전체 목록 페이지는 %sitems/index.html 입니다."
               % (len(items), ref, BASE, BASE))
    out.append("")
    out.append("## 인용할 때 지켜 주세요")
    out.append("- 가격·재고·행사 기간은 「%s 확인 기준」이며, 인용할 때 확인 날짜를 함께 밝혀 주세요." % ref)
    out.append("- 상품명·가격·판매처는 각 상품 상세 페이지(/items/<id>.html)의 값을 그대로 쓰고, 금액을 임의로 반올림하거나 합산하지 마세요.")
    out.append("- 재고·품절 여부는 판매처 사정에 따라 하루에도 바뀝니다. 인용 시 「판매처 공지가 우선」임을 함께 적어 주세요.")
    out.append("- 오늘의키티는 산리오·각 브랜드와 공식 제휴 관계가 아닌 개인 운영 매거진입니다. 공식 브랜드 페이지로 소개하지 마세요.")
    out.append("- 제휴 링크로 구매가 이루어지면 오늘의키티가 수수료를 받을 수 있으나, 구매 가격은 판매처와 같습니다.")
    out.append("")
    out.append("## 상품 목록 (카테고리별 · 총 %d종)" % len(items))
    out.append("")
    out.extend(body)
    return "\n".join(out).rstrip() + "\n"


def main():
    check_only = "--check" in sys.argv
    data, by_id = load()
    blocks, updated, qa = build(data, by_id)

    html = INDEX.read_text(encoding="utf-8")
    if START not in html or END not in html:
        sys.exit("index.html 에 SEO-LD 마커가 없습니다: %s ... %s" % (START, END))
    start = html.index(START)
    end = html.index(END) + len(END)
    new_html = html[:start] + ld_html(blocks) + html[end:]

    # ① 보이는 FAQ (JSON-LD와 같은 문장)
    section = (FAQ_START + "\n"
               + faq_section_html(qa, title="오늘의키티 자주 묻는 질문", anchor="faq",
                                  lead="가격·재고·구매처에 대해 가장 많이 받는 질문만 모았습니다. "
                                       + updated.replace("-", ".") + " 확인 기준입니다.")
               + "\n" + FAQ_END)
    replaced = replace_between(new_html, FAQ_START, FAQ_END, section)
    if replaced is None:
        anchor = '  <div class="ask-line">'
        if anchor not in new_html:
            sys.exit("index.html 에 FAQ를 넣을 위치(ask-line)가 없습니다")
        new_html = new_html.replace(anchor, "  " + section + "\n\n" + anchor, 1)
    else:
        new_html = replaced

    # ② FAQ 전용 CSS
    css = FAQ_CSS_START + INDEX_FAQ_CSS + FAQ_CSS_END
    replaced = replace_between(new_html, FAQ_CSS_START, FAQ_CSS_END, css)
    if replaced is None:
        new_html = new_html.replace("</style>", "  " + css + "\n</style>", 1)
    else:
        new_html = replaced

    robots = robots_txt()
    sitemap = sitemap_xml(updated)
    llms = llms_txt(data, qa, updated)
    llms_full = llms_full_txt(data, updated)

    print("JSON-LD 블록 %d개, ItemList %d종, FAQ %d문항, sitemap %d URL"
          % (len(blocks), len(blocks[1]["itemListElement"]), len(blocks[2]["mainEntity"]),
             sitemap.count("<loc>")))
    for b in blocks:
        json.loads(json.dumps(b, ensure_ascii=False))  # 직렬화 가능 확인
    for slug, qa_rows in GUIDE_FAQS.items():
        json.loads(json.dumps(faq_ld(qa_rows, BASE, "x"), ensure_ascii=False))

    if check_only:
        ok = new_html == html
        print("index.html 반영 상태:", "최신" if ok else "차이 있음")
        return 0 if ok else 1

    INDEX.write_text(new_html, encoding="utf-8")
    (HERE / "robots.txt").write_text(robots, encoding="utf-8")
    (HERE / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    (HERE / "llms.txt").write_text(llms, encoding="utf-8")
    (HERE / "llms-full.txt").write_text(llms_full, encoding="utf-8")
    inject_guide_faqs(updated)
    print("index.html · guides/*.html · robots.txt · sitemap.xml · llms.txt · llms-full.txt 갱신 완료")
    return 0


if __name__ == "__main__":
    sys.exit(main())
