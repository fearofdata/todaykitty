"""무제휴 상품 검색 CTA 기본 노출 검사 — 배포 전 로컬 검증용

index.html 의 제휴 링크·구매 영역 헬퍼(fillTpl ~ renderBuyArea)를 그대로 떼어
quickjs 로 돌려, affiliate_links 가 빈 상품에서도 쿠팡·네이버 검색 버튼이
판매처 영역에 실제로 그려지는지 확인합니다.

확인 항목
1. 무제휴 상품(팝업·팬덤·일반): .buy-alt 안에 쿠팡·네이버 검색 버튼 2개가 그려진다.
2. 그 버튼의 data-link-kind 가 search_fallback, data-kind 가 channel 이다
   (제휴 코드가 없으므로 sponsored 표기 없음).
3. 버튼 URL 이 affiliate-config.js 의 searchTemplate 그대로다(임의 단축 주소 없음).
4. 제휴 직링크가 있는 상품에는 새 검색 줄을 그리지 않는다(기존 버튼 그대로).
5. 검색 CTA 가 핵심 CTA 와 중복되지 않는다(같은 판매처 버튼 1개).

    python3 tools/test_fallback_cta.py
"""
import json
import pathlib
import re
import sys

import quickjs

ROOT = pathlib.Path(__file__).resolve().parent.parent
START = "  function fillTpl(tpl, keyword) {"
END = "  /* 첫 화면 판매처 디렉토리"


def slice_buy_area():
    src = (ROOT / "index.html").read_text(encoding="utf-8")
    i = src.index(START)
    j = src.index(END, i)
    return src[i:j]


def new_context():
    ctx = quickjs.Context()
    ctx.eval("var window = globalThis;")
    ctx.eval((ROOT / "affiliate-config.js").read_text(encoding="utf-8"))
    ctx.eval("""
      var CFG = window.KITTY_CONFIG;
      var AFF = CFG.affiliate;
      var el = { mStores: { innerHTML: "" } };
      /* quickjs 에는 URL 이 없어 urlHost() 가 빈 값을 돌려준다 — 호스트만 뽑는 최소 구현 */
      var URL = function (u) {
        var s = String(u || ""), i = s.indexOf("://");
        var rest = i > -1 ? s.slice(i + 3) : s;
        this.hostname = rest.split("/")[0].split("?")[0].split("#")[0];
      };
      var TRACK = { detectVendor: function (u) {
        var s = String(u || "");
        if (s.indexOf("kream.co.kr") > -1) return { key: "kream", label: "크림(KREAM)" };
        if (s.indexOf("coupang.com") > -1) return { key: "coupang", label: "쿠팡" };
        if (s.indexOf("naver.com") > -1) return { key: "naver", label: "네이버 쇼핑" };
        if (s.indexOf("instagram.com") > -1) return { key: "instagram", label: "인스타그램" };
        if (s.indexOf("7-eleven.co.kr") > -1) return { key: "seveneleven", label: "세븐일레븐" };
        if (s.indexOf("starbucks.co.kr") > -1) return { key: "starbucks", label: "스타벅스" };
        return { key: "official", label: "원문·공식" };
      } };
      function esc(s) {
        return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;")
          .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
      }
      function shortBtnLabel(s) {
        var t = String(s || "").replace(/\\s*\\([^)]*\\)\\s*/g, " ").replace(/\\s+/g, " ").trim();
        if (!t) t = "바로가기";
        return t.length > 14 ? t.slice(0, 13).replace(/\\s+$/, "") + "…" : t;
      }
    """)
    ctx.eval(slice_buy_area())
    return ctx


def render(ctx, item):
    """renderBuyArea 를 돌리고 그려진 HTML 을 돌려준다."""
    ctx.eval("el.mStores.innerHTML = '';")
    ctx.eval("renderBuyArea(%s);" % json.dumps(item))
    return ctx.eval("el.mStores.innerHTML")


def alt_links(html):
    """그려진 .buy-alt 안의 <a> 태그들만 뽑는다."""
    m = re.search(r'<div class="buy-alt">.*?</div></div>', html, re.S)
    if not m:
        return []
    return re.findall(r"<a ([^>]*)>", m.group(0))


def attr(tag, name):
    m = re.search(r'%s="([^"]*)"' % name, tag)
    return m.group(1) if m else ""


def main():
    failures = []
    hub = new_context()
    cfg = hub.eval("JSON.stringify({coupang: AFF.coupang.searchTemplate, naver: AFF.naver.searchTemplate})")
    tpl = json.loads(cfg)

    def url_for(key, kw):
        enc = hub.eval('encodeURIComponent(%s)' % json.dumps(kw))
        return tpl[key].replace("{keyword}", enc)

    popup = {"id": "popup-x", "content_type": "popup", "store": "베리시 성수 플래그십",
             "title": "베리시 X 헬로키티 팝업", "affiliate_links": {},
             "link": "https://popply.co.kr/popup/6912", "content_type_note": ""}
    fandom = {"id": "fandom-x", "content_type": "fandom", "store": "세븐일레븐",
              "title": "세븐일레븐 키티 다이어리 재입고", "affiliate_links": {},
              "coupang_keyword": "헬로키티 다이어리 재입고",
              "link": "https://www.instagram.com/p/Dgy96xCN_Vp/"}
    sale = {"id": "sale-x", "content_type": "sale", "store": "KREAM / 베리시",
            "title": "베리시 헬로키티 카디건 세트", "price": "118,000원",
            "affiliate_links": {}, "link": "https://kream.co.kr/products/1195552"}
    with_aff = {"id": "aff-x", "content_type": "sale", "store": "쿠팡",
                "title": "헬로키티 장패드", "price": "14,000원",
                "affiliate_links": {"coupang": "https://link.coupang.com/a/DIRECT"},
                "link": "https://www.coupang.com/vp/products/8160792490"}

    for item, kw in ((popup, popup["title"]), (fandom, fandom["coupang_keyword"]), (sale, sale["title"])):
        html = render(hub, item)
        links = alt_links(html)
        label = item["id"]
        if len(links) != 2:
            failures.append("%s · 검색 CTA 개수 기대 2, 실제 %d\n    %s" % (label, len(links), html[:400]))
            continue
        vendors = [attr(a, "data-vendor") for a in links]
        if vendors != ["coupang", "naver"]:
            failures.append("%s · 검색 CTA 판매처 기대 [coupang, naver], 실제 %r" % (label, vendors))
        for a, key in zip(links, ("coupang", "naver")):
            if attr(a, "data-link-kind") != "search_fallback":
                failures.append("%s · %s data-link-kind 기대 search_fallback, 실제 %r"
                                % (label, key, attr(a, "data-link-kind")))
            if attr(a, "data-kind") != "channel":
                failures.append("%s · %s data-kind 기대 channel(제휴 코드 없음), 실제 %r"
                                % (label, key, attr(a, "data-kind")))
            if "sponsored" in a.split("data-track")[0].split("rel=")[-1]:
                failures.append("%s · %s 검색 버튼에 sponsored rel 이 붙었습니다" % (label, key))
            if attr(a, "href") != url_for(key, kw):
                failures.append("%s · %s href 가 searchTemplate 과 다릅니다\n    기대: %s\n    실제: %s"
                                % (label, key, url_for(key, kw), attr(a, "href")))
            if attr(a, "data-vendor-label") == "":
                failures.append("%s · %s channel_label(data-vendor-label) 이 비었습니다" % (label, key))
        hrefs = re.findall(r'href="([^"]+)"', html)
        dup = [h for h in set(hrefs) if hrefs.count(h) > 1]
        if dup:
            failures.append("%s · 같은 URL 버튼이 두 번 그려졌습니다: %r" % (label, dup))

    html = render(hub, with_aff)
    if "buy-alt" in html:
        failures.append("제휴 직링크가 있는 상품에 검색 줄이 그려졌습니다")
    if "link.coupang.com" not in html:
        failures.append("제휴 직링크가 있는 상품의 기존 제휴 버튼이 사라졌습니다")

    # ---- 상품 상세 페이지(build_items.py)가 쓰는 검색 URL 과 JS 설정 대조 ----
    sys.path.insert(0, str(ROOT / "tools"))
    import build_items  # noqa: E402  (import 만으로는 파일을 쓰지 않는다)
    for key in ("coupang", "naver"):
        if build_items.SEARCH_TEMPLATE.get(key) != tpl[key]:
            failures.append("build_items.SEARCH_TEMPLATE[%s] 가 affiliate-config.js 와 다릅니다\n"
                            "    JS: %r\n    PY: %r"
                            % (key, tpl[key], build_items.SEARCH_TEMPLATE.get(key)))

    # ---- data.json 전수 검사: 무제휴 61건 모두 검색 줄이 있고, 제휴 상품에는 없다 ----
    data = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
    no_band, aff_band, partial = [], [], []
    no_aff = 0
    for it in data["items"]:
        links = alt_links(render(hub, it))
        aff = isinstance(it.get("affiliate_links"), dict) and any(
            isinstance(v, str) and v.strip() for v in it["affiliate_links"].values())
        if aff:
            if links:
                aff_band.append(it["id"])
            continue
        no_aff += 1
        if not links:
            no_band.append(it["id"])
            continue
        if len(links) == 1:
            # 핵심 CTA 가 이미 검색이면 같은 판매처 버튼은 빼므로 1개만 남을 수 있다
            partial.append(it["id"])
        bad_kind = [a for a in links if attr(a, "data-link-kind") != "search_fallback"]
        if bad_kind or len(links) > 2:
            no_band.append(it["id"])
    if no_band:
        failures.append("무제휴 상품인데 검색 줄이 없거나 형식이 틀림: %d건 %r" % (len(no_band), no_band[:6]))
    if aff_band:
        failures.append("제휴 상품인데 검색 줄이 그려짐: %d건 %r" % (len(aff_band), aff_band[:6]))

    print("무제휴 상품 검색 CTA 검사")
    print("-" * 60)
    if failures:
        for f in failures:
            print("[실패] " + f)
        print("-" * 60)
        print("결과: 실패 %d건" % len(failures))
        return 1
    print("결과: 통과 (무제휴 %d건 전부 검색 CTA 노출 · link_kind=search_fallback · 단독 CTA 와 중복 없음)" % no_aff)
    return 0


if __name__ == "__main__":
    sys.exit(main())
