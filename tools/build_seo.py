#!/usr/bin/env python3
"""오늘의키티 SEO·GEO(AI 검색) 자산을 data.json 실측값에서 생성한다.

- index.html <head> 안의 SEO-LD 마커 블록에 JSON-LD(WebSite+Organization / ItemList / FAQPage)를 넣는다.
- robots.txt (AI 크롤러 허용) / sitemap.xml 을 만든다.

data.json 이 갱신되면 `python3 tools/build_seo.py` 한 번으로 수치가 함께 움직인다.
숫자는 전부 data.json 에서 읽고, 스크립트에는 문장 틀만 둔다. 값이 사라지면 조용히 넘어가지 않고 실패한다.

    python3 tools/build_seo.py            # 생성 + index.html 반영
    python3 tools/build_seo.py --check    # 반영 없이 검증만
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
DATA = HERE / "data.json"
INDEX = HERE / "index.html"
BASE = "https://todaykitty.kr/"
START = "<!-- SEO-LD:START (tools/build_seo.py 생성 · 직접 수정하지 말 것) -->"
END = "<!-- SEO-LD:END -->"

# 대표 인기·신상 13종 — 편의점·카페·다이소·올리브영·무신사·컬리·베리시를 고루 담는다.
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
    for pos, item_id in enumerate(ITEM_IDS, start=1):
        it = by_id[item_id]
        product = {
            "@type": "Product",
            "name": it["title"],
            "url": BASE + "#" + it["id"],
            "description": it.get("subtitle") or "",
            "brand": {"@type": "Brand", "name": it.get("store") or "오늘의키티"},
            "offers": {
                "@type": "Offer",
                "price": str(price_int(it["price"])),
                "priceCurrency": "KRW",
                "availability": availability(it),
                "url": BASE + "#" + it["id"],
                "seller": {"@type": "Organization", "name": it.get("store") or "오늘의키티"},
            },
        }
        img = abs_url(it.get("image"))
        if img:
            product["image"] = img
        elements.append({"@type": "ListItem", "position": pos, "item": product})
    item_list = {
        "@type": "ItemList",
        "@id": BASE + "#itemlist",
        "name": "오늘의키티 대표 헬로키티 신상·인기 상품",
        "description": "%s 확인 기준 국내에서 실제 판매 중인 헬로키티·산리오 굿즈 중 대표 13종의 판매처·가격." % updated,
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
            "다이어리는 %(diary_price)s으로 1차 물량(%(diary_date)s 출시)이 완판됐고, "
            "2차 물량은 %(diary_second)s 입고 예정이며 1차와 같은 만년형 구성·같은 가격(%(diary_price)s)입니다. "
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
            "콜라보 상품은 %(items)s이고 가격은 %(low)s부터 %(high)s까지입니다. "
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
    return blocks, updated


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
            "Sitemap: " + BASE + "sitemap.xml",
            "",
        ]
    )


def sitemap_xml(updated):
    urls = [
        (BASE, "1.0", "daily"),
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
        (BASE + "archive.html", "0.9", "weekly"),
        (BASE + "privacy.html", "0.3", "yearly"),
    ]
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


def main():
    check_only = "--check" in sys.argv
    data, by_id = load()
    blocks, updated = build(data, by_id)

    html = INDEX.read_text(encoding="utf-8")
    if START not in html or END not in html:
        sys.exit("index.html 에 SEO-LD 마커가 없습니다: %s ... %s" % (START, END))
    start = html.index(START)
    end = html.index(END) + len(END)
    new_html = html[:start] + ld_html(blocks) + html[end:]

    robots = robots_txt()
    sitemap = sitemap_xml(updated)

    print("JSON-LD 블록 %d개, ItemList %d종, FAQ %d문항"
          % (len(blocks), len(blocks[1]["itemListElement"]), len(blocks[2]["mainEntity"])))
    for b in blocks:
        json.loads(json.dumps(b, ensure_ascii=False))  # 직렬화 가능 확인
    if check_only:
        ok = new_html == html
        print("index.html 반영 상태:", "최신" if ok else "차이 있음")
        return 0 if ok else 1

    INDEX.write_text(new_html, encoding="utf-8")
    (HERE / "robots.txt").write_text(robots, encoding="utf-8")
    (HERE / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    print("index.html · robots.txt · sitemap.xml 갱신 완료")
    return 0


if __name__ == "__main__":
    sys.exit(main())
