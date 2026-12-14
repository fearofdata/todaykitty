"""상품 상세 페이지 자동 트래킹 확인 (배포 전 로컬 검증용)

kitty-track.js 가 /items/*.html 에서
  · <body data-kitty-page data-item=...> 만 보고 클릭 리스너를 붙이고
  · 페이지가 열릴 때 kitty_item_page_view 를 딱 한 번(page_type=item) 보내며
  · 제휴 버튼 클릭을 vendor·link_kind·item_id 까지 기록하고
  · data-item 이 없는 판매처 링크는 <body> 의 상품 id·이름으로 채우며
  · 목록(items/index.html, data-item 없음)에서는 조회 이벤트를 보내지 않고
  · 내부 링크(data-track 없음)는 기록하지 않는지
가짜 DOM 으로 확인합니다. (실제 브라우저 없이 quickjs 로 실행)

    python3 tools/test_item_track.py
"""
import json
import pathlib
import sys

import quickjs

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = (ROOT / "kitty-track.js").read_text(encoding="utf-8")

HARNESS = """
var window = globalThis;
globalThis.__store = {};
globalThis.__sent = [];
window.localStorage = {
  getItem: function (k) { return Object.prototype.hasOwnProperty.call(__store, k) ? __store[k] : null; },
  setItem: function (k, v) { __store[k] = String(v); },
  removeItem: function (k) { delete __store[k]; }
};
window.location = { pathname: "/items/ohou-kitty-bread-plate-mug.html",
                    href: "https://todaykitty.kr/items/ohou-kitty-bread-plate-mug.html" };
window.gtag = function () { __sent.push(Array.prototype.slice.call(arguments)); };

globalThis.__doc = {
  readyState: "complete",
  listeners: [],
  body: null,
  addEventListener: function (t, fn, cap) { this.listeners.push({ type: t, fn: fn, cap: cap }); },
  fire: function (ev) {
    for (var i = 0; i < this.listeners.length; i++) {
      if (this.listeners[i].type === ev.type) this.listeners[i].fn(ev);
    }
  }
};
window.document = globalThis.__doc;

function mkBody(attrs) {
  var a = attrs || {};
  return {
    attrs: a,
    hasAttribute: function (n) { return Object.prototype.hasOwnProperty.call(this.attrs, n); },
    getAttribute: function (n) { return this.attrs[n] === undefined ? null : this.attrs[n]; }
  };
}

function mkAnchor(attributes, href) {
  var attrs = attributes || {};
  return {
    attrs: attrs,
    href: href || attrs.href || "",
    getAttribute: function (n) { return this.attrs[n] === undefined ? null : this.attrs[n]; },
    /* 실제 페이지에서는 AUTO_SELECTOR(a[data-track],a.cta) 가 고르므로 같은 조건을 끔 */
    matchesAuto: function () {
      if (attrs["data-track"]) return true;
      return String(attrs["class"] || "").split(/\\s+/).indexOf("cta") > -1;
    },
    closest: function () { return this.matchesAuto() ? this : null; }
  };
}

function mkChild(anchor) {
  return { closest: function () { return anchor; } };
}
"""

ITEM_BODY = {
    "data-kitty-page": "",
    "data-item": "ohou-kitty-bread-plate-mug",
    "data-item-title": "[오늘의집 단독] 보프렌즈 헬로키티 식기 식빵 플레이트 앤 머그세트",
    "data-item-category": "주방·식기",
}


def new_ctx(body_attrs):
    ctx = quickjs.Context()
    ctx.eval(HARNESS)
    ctx.eval("window.document.body = mkBody(%s);" % json.dumps(body_attrs, ensure_ascii=False))
    ctx.eval(SRC)
    return ctx


def records(ctx):
    return json.loads(ctx.eval("JSON.stringify(window.KITTY_TRACK.read())"))


def events(ctx):
    return json.loads(ctx.eval(
        "JSON.stringify(__sent.map(function (a) { return { kind: a[0], name: a[1], p: a[2] || {} }; }))"
    ))


def main():
    failures = []

    # ---- 1. 상품 상세: 리스너 1개(캡처) + 조회 이벤트 1회 ----
    ctx = new_ctx(ITEM_BODY)
    if ctx.eval("window.document.listeners.length") != 1:
        failures.append("상품 상세에서 클릭 리스너가 1개가 아님")
    elif ctx.eval("window.document.listeners[0].cap") is not True:
        failures.append("리스너가 캡처 단계로 붙지 않음")

    pv = [e for e in events(ctx) if e["name"] == "kitty_item_page_view"]
    if len(pv) != 1:
        failures.append("상품 상세에서 kitty_item_page_view 가 1건이 아님: %s" % events(ctx))
    else:
        p = pv[0]["p"]
        if p.get("item_id") != ITEM_BODY["data-item"]:
            failures.append("조회 이벤트 item_id 불일치: %s" % p)
        if p.get("item_title") != ITEM_BODY["data-item-title"]:
            failures.append("조회 이벤트 item_title 불일치: %s" % p)
        if p.get("category") != ITEM_BODY["data-item-category"]:
            failures.append("조회 이벤트 category 불일치: %s" % p)
        if p.get("page_type") != "item":
            failures.append("조회 이벤트 page_type 불일치: %s" % p)
    if ctx.eval("window.KITTY_TRACK.read().length") != 0:
        failures.append("조회만으로 클릭 기록이 남음: %s" % records(ctx))

    # ---- 2. 제휴 구매 버튼 (data-vendor 있음) ----
    ctx = new_ctx(ITEM_BODY)
    ctx.eval("""
      var a = mkAnchor({ "class": "btn main", "data-track": "1", "data-vendor": "ohou",
                         "data-vendor-label": "오늘의집", "data-kind": "affiliate",
                         "data-link-kind": "direct_affiliate",
                         "data-item": "ohou-kitty-bread-plate-mug",
                         "data-item-title": "[오늘의집 단독] 보프렌즈 헬로키티 식기 식빵 플레이트 앤 머그세트" },
                       "https://ozip.me/QPTMsSw?af");
      window.document.fire({ type: "click", target: mkChild(a) });
    """)
    recs = records(ctx)
    if len(recs) != 1:
        failures.append("제휴 버튼 클릭이 1건 기록되지 않음: %s" % recs)
    else:
        r = recs[0]
        if r.get("vendor") != "ohou" or r.get("vendorLabel") != "오늘의집":
            failures.append("vendor 불일치: %s / %s" % (r.get("vendor"), r.get("vendorLabel")))
        if r.get("kind") != "affiliate" or r.get("linkKind") != "direct_affiliate":
            failures.append("kind·linkKind 불일치: %s / %s" % (r.get("kind"), r.get("linkKind")))
        if r.get("id") != "ohou-kitty-bread-plate-mug":
            failures.append("item id 불일치: %r" % r.get("id"))
        if r.get("page") != "ohou-kitty-bread-plate-mug.html":
            failures.append("page 값이 파일명이 아님: %r" % r.get("page"))
    store = [e for e in events(ctx) if e["name"] == "kitty_store_click"]
    if len(store) != 1:
        failures.append("kitty_store_click 이 1건이 아님: %s" % events(ctx))
    else:
        p = store[0]["p"]
        if p.get("channel") != "ohou" or p.get("link_kind") != "direct_affiliate":
            failures.append("GA store_click 파라미터 불일치: %s" % p)
        if p.get("item_id") != "ohou-kitty-bread-plate-mug":
            failures.append("GA store_click item_id 불일치: %s" % p)

    # ---- 3. data-item 없는 판매처 링크 → <body> 상품으로 채움 + URL 로 판매처 추정 ----
    ctx = new_ctx(ITEM_BODY)
    ctx.eval("""
      var b = mkAnchor({ "data-track": "1", "data-kind": "channel",
                         "data-link-kind": "channel_direct" },
                       "https://store.ohou.se/goods/3696671");
      window.document.fire({ type: "click", target: mkChild(b) });
      var c = mkAnchor({ "data-track": "1", "data-kind": "channel",
                         "data-link-kind": "search_fallback" },
                       "https://www.coupang.com/np/search?q=kitty");
      window.document.fire({ type: "click", target: mkChild(c) });
    """)
    recs = records(ctx)
    got = [(r.get("vendor"), r.get("linkKind"), r.get("id")) for r in recs]
    want = [("ohou", "channel_direct", "ohou-kitty-bread-plate-mug"),
            ("coupang", "search_fallback", "ohou-kitty-bread-plate-mug")]
    if got != want:
        failures.append("판매처 링크 기록 불일치: %s (기대 %s)" % (got, want))
    if [r.get("item") for r in recs][:1] != [ITEM_BODY["data-item-title"]]:
        failures.append("판매처 링크에 상품명이 안 붙음: %s" % [r.get("item") for r in recs])
    kinds = [e["p"].get("link_kind") for e in events(ctx) if e["name"] == "kitty_store_click"]
    if kinds != ["channel_direct", "search_fallback"]:
        failures.append("판매처 링크 link_kind GA 매핑: %s" % (kinds,))

    # ---- 4. 목록 페이지(data-item 없음): 리스너는 붙고 조회 이벤트는 없음 ----
    ctx = new_ctx({"data-kitty-page": "", "data-page": "items-index"})
    if ctx.eval("window.document.listeners.length") != 1:
        failures.append("목록 페이지에서 리스너가 붙지 않음")
    if [e for e in events(ctx) if e["name"] == "kitty_item_page_view"]:
        failures.append("목록 페이지에서 상품 조회 이벤트가 나감: %s" % events(ctx))

    # ---- 5. 내부 링크(data-track 없음)·"#": 기록 안 함 ----
    ctx = new_ctx(ITEM_BODY)
    ctx.eval("""
      window.document.fire({ type: "click", target: mkAnchor({}, "./ohou-kitty-bread-plate-mug.html") });
      window.document.fire({ type: "click", target: mkAnchor({ "class": "crumb" }, "#") });
      window.document.fire({ type: "click", target: { closest: function () { return null; } } });
    """)
    if records(ctx):
        failures.append("내부·앵커 링크가 기록됨: %s" % records(ctx))

    # ---- 6. gtag 이 없으면 조용히 건너뜀(기록은 유지) ----
    ctx = quickjs.Context()
    ctx.eval(HARNESS.replace("window.gtag = function () { __sent.push(Array.prototype.slice.call(arguments)); };", ""))
    ctx.eval("window.document.body = mkBody(%s);" % json.dumps(ITEM_BODY, ensure_ascii=False))
    ctx.eval(SRC)
    ctx.eval("""
      var a = mkAnchor({ "data-track": "1", "data-kind": "affiliate",
                         "data-link-kind": "direct_affiliate", "data-vendor": "ohou" },
                       "https://ozip.me/QPTMsSw?af");
      window.document.fire({ type: "click", target: mkChild(a) });
    """)
    if len(records(ctx)) != 1:
        failures.append("gtag 없을 때 클릭 기록이 사라짐")

    if failures:
        print("FAIL")
        for f in failures:
            print(" -", f)
        return 1
    print("PASS · 상품 상세 자동 트래킹 · kitty_item_page_view 1회 · 제휴/판매처/검색 링크 기록 · "
          "body data-item 폴백 · 목록 페이지 조회 이벤트 없음 · 내부 링크 제외 · gtag 없어도 무예외")
    return 0


if __name__ == "__main__":
    sys.exit(main())
