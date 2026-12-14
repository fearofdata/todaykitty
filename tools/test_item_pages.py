"""상품 상세(items/*.html) + 전체 목록(items/index.html) 트래킹 태그 전수 검사

배포 전 로컬 검증용. items 폴더의 모든 페이지에
  · GA4(G-Q8MB34WJS9) 스니펫이 <head> 안에 정확히 한 벌(측정 ID 2회: 로더 + config)
  · ../kitty-track.js?v=... 로드가 </body> 앞에 1회
  · <body data-kitty-page data-item="<파일명 id>" data-item-title="..."> 식별자
  · 구매·판매처 링크(a[data-track])에 data-kind·data-link-kind·data-item
가 빠짐없이 들어갔고, 기존 head/본문 구조(title·description·canonical·OG·JSON-LD)가
그대로인지 확인합니다.

    python3 tools/test_item_pages.py
"""
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ITEMS = ROOT / "items"
GA_ID = "G-Q8MB34WJS9"
GA_LOAD = '<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>' % GA_ID
GA_CONFIG = "gtag('config', '%s');" % GA_ID
TRACK_SRC = re.compile(r'<script src="\.\./kitty-track\.js\?v=[^"]+"></script>')
BODY_ITEM = re.compile(
    r'<body data-kitty-page data-item="([^"]+)" data-item-title="([^"]+)" data-item-category="([^"]*)">')
ANCHOR = re.compile(r'<a class="btn [^"]*"[^>]*>')
LINK_KINDS = {"direct_affiliate", "template_affiliate", "search_fallback", "channel_direct"}
KINDS = {"affiliate", "channel", "source", "banner", "link"}


def check_head(path, src, failures):
    if src.count(GA_LOAD) != 1:
        failures.append("%s: gtag.js 로더 %d개 (기대 1개)" % (path, src.count(GA_LOAD)))
    if src.count(GA_CONFIG) != 1:
        failures.append("%s: gtag config %d개 (기대 1개)" % (path, src.count(GA_CONFIG)))
    if src.count(GA_ID) != 2:
        failures.append("%s: 측정 ID %d회 (기대 2회: 로더+config)" % (path, src.count(GA_ID)))
    head_end = src.find("</head>")
    if head_end < 0 or src.find(GA_LOAD) > head_end or src.find(GA_CONFIG) > head_end:
        failures.append("%s: GA 스니펫이 </head> 밖" % path)
    # gtag 함수 정의가 GA 로더보다 먼저(클릭 이벤트가 dataLayer 로 가도록)
    if src.find("function gtag()") < 0 or src.find("function gtag()") > head_end:
        failures.append("%s: 인라인 gtag 함수 정의가 head 안에 없음" % path)


def check_track_js(path, src, failures):
    n = len(TRACK_SRC.findall(src))
    if n != 1:
        failures.append("%s: kitty-track.js 로드 %d회 (기대 1회)" % (path, n))
    pos = src.find("../kitty-track.js")
    if pos < 0:
        return
    if pos > src.find("</body>"):
        failures.append("%s: kitty-track.js 가 </body> 뒤" % path)
    if src.count("</body>") != 1 or src.count("<body") != 1:
        failures.append("%s: body 태그 개수 이상" % path)
    if not src.rstrip().endswith("</html>"):
        failures.append("%s: </html> 로 끝나지 않음" % path)


def check_anchors(path, src, item_id, failures):
    anchors = ANCHOR.findall(src)
    if not anchors:
        return 0
    for tag in anchors:
        if 'data-track="1"' not in tag:
            failures.append("%s: 구매 버튼에 data-track 없음 → %s" % (path, tag[:90]))
            continue
        kind = re.search(r'data-kind="([^"]*)"', tag)
        lk = re.search(r'data-link-kind="([^"]*)"', tag)
        if not kind or kind.group(1) not in KINDS:
            failures.append("%s: data-kind 값 이상 → %s" % (path, tag[:90]))
        if not lk or lk.group(1) not in LINK_KINDS:
            failures.append("%s: data-link-kind 값 이상 → %s" % (path, tag[:90]))
        if kind and kind.group(1) == "affiliate":
            if 'data-vendor="' not in tag or 'data-vendor-label="' not in tag:
                failures.append("%s: 제휴 버튼에 data-vendor 없음 → %s" % (path, tag[:90]))
            if lk and lk.group(1) != "direct_affiliate":
                failures.append("%s: 제휴 버튼 link_kind=%s (기대 direct_affiliate)" % (path, lk.group(1)))
            if 'rel="sponsored nofollow noopener"' not in tag:
                failures.append("%s: 제휴 버튼 rel 표기 누락 → %s" % (path, tag[:90]))
        if lk and lk.group(1) == "search_fallback" and "rel=\"sponsored" in tag:
            failures.append("%s: 검색 폴백 버튼에 sponsored 표기 → %s" % (path, tag[:90]))
        if item_id and item_id not in tag:
            failures.append("%s: 버튼 data-item 이 페이지 상품 id 와 다름 → %s" % (path, tag[:90]))
    return len(anchors)


def main():
    failures = []
    pages = sorted(p for p in ITEMS.glob("*.html") if p.name != "index.html")
    if not pages:
        print("FAIL\n - items/*.html 이 없음")
        return 1

    data = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
    ids = {it["id"]: it for it in data["items"]}

    anchors_total = 0
    affiliate_pages = 0
    for p in pages:
        src = p.read_text(encoding="utf-8")
        name = "items/" + p.name
        check_head(name, src, failures)
        check_track_js(name, src, failures)

        m = BODY_ITEM.search(src)
        if not m:
            failures.append("%s: <body data-kitty-page data-item=...> 식별자 없음" % name)
        else:
            if m.group(1) != p.stem:
                failures.append("%s: data-item=%r (파일명과 불일치)" % (name, m.group(1)))
            if not m.group(2).strip():
                failures.append("%s: data-item-title 이 비어 있음" % name)
            h1 = re.search(r"<h1>(.*?)</h1>", src, re.S)
            if h1 and html.unescape(h1.group(1)).strip() != html.unescape(m.group(2)):
                failures.append("%s: data-item-title 과 h1 불일치" % name)
            it = ids.get(p.stem)
            if it:
                if html.unescape(m.group(2)) != it["title"]:
                    failures.append("%s: data-item-title 이 data.json 제목과 다름" % name)
                if (it.get("category") or "") != m.group(3):
                    failures.append("%s: data-item-category 가 data.json 과 다름" % name)
                if it.get("affiliate_links"):
                    affiliate_pages += 1

        anchors_total += check_anchors(name, src, p.stem, failures)

        # 기존 구조 유지
        for needle in ("<title>", 'name="description"', 'rel="canonical"',
                       'property="og:title"', 'name="viewport"', 'application/ld+json',
                       'href="../index.html"'):
            if needle not in src:
                failures.append("%s: %s 누락" % (name, needle))

    # ---- 전체 목록 ----
    idx = ITEMS / "index.html"
    if not idx.exists():
        failures.append("items/index.html 없음")
    else:
        src = idx.read_text(encoding="utf-8")
        check_head("items/index.html", src, failures)
        check_track_js("items/index.html", src, failures)
        if '<body data-kitty-page data-page="items-index">' not in src:
            failures.append("items/index.html: body 에 data-kitty-page/data-page 없음")
        listed = len(re.findall(r'<a href="\./[^"]+\.html">', src))
        if listed != len(pages):
            failures.append("items/index.html: 나열된 상품 %d개 (상세 페이지 %d개)" % (listed, len(pages)))

    if failures:
        print("FAIL · %d건" % len(failures))
        for f in failures[:40]:
            print(" -", f)
        if len(failures) > 40:
            print(" ... 그 밖 %d건" % (len(failures) - 40))
        return 1

    print("PASS · 상품 상세 %d편 + 목록 1편 · GA4(%s) 2회 · kitty-track.js 1회 · "
          "body 식별자(data-item) · 구매 버튼 트래킹 속성 %d개 (제휴 페이지 %d편)"
          % (len(pages), GA_ID, anchors_total, affiliate_pages))
    return 0


if __name__ == "__main__":
    sys.exit(main())
