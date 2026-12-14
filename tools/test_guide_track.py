"""가이드 페이지 자동 트래킹 확인 (배포 전 로컬 검증용)

kitty-track.js 의 페이지 자동 바인딩(bindPage)이
  · <body data-kitty-page data-guide-title="..."> 표시가 있는 페이지에서만 붙고
  · a[data-track] · a.cta 클릭을 vendor·kind·link_kind·guide 까지 기록하며
  · "#"·mailto 링크는 건너뛰는지
를 가짜 DOM 으로 확인합니다. (실제 브라우저 없이 quickjs 로 실행)

    python3 tools/test_guide_track.py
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
window.location = { pathname: "/guides/verish.html", href: "https://todaykitty.kr/guides/verish.html" };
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

function mkBody(guide) {
  var attrs = {};
  if (guide !== null) {
    attrs["data-kitty-page"] = "";
    attrs["data-guide-title"] = guide;
  }
  return {
    attrs: attrs,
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
    closest: function () { return this; }
  };
}

function mkChild(anchor) {
  return { closest: function () { return anchor; } };
}
"""


def new_ctx(guide):
    ctx = quickjs.Context()
    ctx.eval(HARNESS)
    ctx.eval("window.document.body = mkBody(%s);" % ("null" if guide is None else json.dumps(guide)))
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
    guide = "베리시 X 헬로키티 전 품목 비교 (14개 정가·재고·팝업)"

    # ---- 1. 가이드 페이지: 제휴 CTA 클릭 ----
    ctx = new_ctx(guide)
    if ctx.eval("window.document.listeners.length") != 1:
        failures.append("data-kitty-page 페이지에서 클릭 리스너가 1개가 아님")
    if ctx.eval("window.document.listeners[0].cap") is not True:
        failures.append("리스너가 캡처 단계로 붙지 않음(다른 핸들러가 전파를 막으면 기록 누락)")

    ctx.eval("""
      var a = mkAnchor({ "data-track": "1", "class": "cta",
                         "data-vendor": "coupang", "data-vendor-label": "쿠팡(파트너스)",
                         "data-kind": "affiliate", "data-link-kind": "direct_affiliate",
                         "data-item": "cp-kitty-keyboard", "data-item-title": "헬로키티 저소음 키보드" },
                       "https://link.coupang.com/a/jqlimPiP12");
      window.document.fire({ type: "click", target: mkChild(a) });
    """)
    recs = records(ctx)
    if len(recs) != 1:
        failures.append("가이드 CTA 클릭이 1건 기록되지 않음: %s" % recs)
    else:
        r = recs[0]
        if r.get("guide") != guide:
            failures.append("guide 값 누락·불일치: %r" % r.get("guide"))
        if r.get("vendor") != "coupang" or r.get("vendorLabel") != "쿠팡(파트너스)":
            failures.append("vendor·vendorLabel 불일치: %s / %s" % (r.get("vendor"), r.get("vendorLabel")))
        if r.get("kind") != "affiliate" or r.get("linkKind") != "direct_affiliate":
            failures.append("kind·linkKind 불일치: %s / %s" % (r.get("kind"), r.get("linkKind")))
        if r.get("id") != "cp-kitty-keyboard" or r.get("item") != "헬로키티 저소음 키보드":
            failures.append("상품 id·item 불일치: %s / %s" % (r.get("id"), r.get("item")))
        if r.get("page") != "verish.html":
            failures.append("page 값이 파일명이 아님: %r" % r.get("page"))

    ev = [e for e in events(ctx) if e["name"] == "kitty_store_click"]
    if len(ev) != 1:
        failures.append("kitty_store_click 이 1건이 아님: %s" % events(ctx))
    else:
        p = ev[0]["p"]
        if p.get("guide") != guide or p.get("channel") != "coupang" or p.get("link_kind") != "direct_affiliate":
            failures.append("GA 파라미터 불일치: %s" % p)

    # ---- 2. data-vendor 없이 URL 만 있는 CTA (판매처 자동 추정) ----
    ctx = new_ctx(guide)
    ctx.eval("""
      var b = mkAnchor({ "class": "cta" }, "https://ozip.me/QPTMsSw?af");
      window.document.fire({ type: "click", target: b });
      var c = mkAnchor({ "class": "cta" },
                       "https://lpweb.kr/click.php?m=gmarket&a=A100711753&tu=x");
      window.document.fire({ type: "click", target: c });
      var d = mkAnchor({ "class": "cta" }, "https://kream.co.kr/products/1195339");
      window.document.fire({ type: "click", target: d });
    """)
    recs = records(ctx)
    got = [(r.get("vendor"), r.get("linkKind")) for r in recs]
    if got != [("ohou", ""), ("gmarket", ""), ("kream", "")]:
        failures.append("URL 추정 vendor 불일치: %s" % (got,))
    kinds = [e["p"].get("link_kind") for e in events(ctx) if e["name"] == "kitty_store_click"]
    if kinds != ["direct", "direct", "direct"]:
        failures.append("data-link-kind 없을 때 link_kind 매핑: %s" % (kinds,))

    # ---- 3. "#"·mailto·트래킹 대상 아닌 링크는 건너뜀 ----
    ctx = new_ctx(guide)
    ctx.eval("""
      window.document.fire({ type: "click", target: mkAnchor({ "class": "cta" }, "#") });
      window.document.fire({ type: "click", target: mkAnchor({ "class": "cta" }, "mailto:todaykitty.kr@gmail.com") });
      window.document.fire({ type: "click",
                             target: { closest: function () { return null; } } });
    """)
    if records(ctx):
        failures.append("내부·메일 링크가 기록됨: %s" % records(ctx))
    if ctx.eval("window.KITTY_GA.ready()") is not True:
        failures.append("gtag 이 있는데 ready() 가 true 가 아님")

    # ---- 4. 표시 없는 페이지(index.html 등)는 리스너를 붙이지 않음 ----
    ctx = new_ctx(None)
    if ctx.eval("window.document.listeners.length") != 0:
        failures.append("data-kitty-page 없는 페이지에 리스너가 붙음(이중 집계 위험)")

    # ---- 5. 수동 바인딩(KITTY_TRACK.bindPage)은 한 번만 ----
    ctx = new_ctx(None)
    ctx.eval("window.KITTY_TRACK.bindPage(); window.KITTY_TRACK.bindPage();")
    if ctx.eval("window.document.listeners.length") != 1:
        failures.append("bindPage 를 두 번 불렀을 때 리스너가 중복 등록됨")

    if failures:
        print("FAIL")
        for f in failures:
            print(" -", f)
        return 1
    print("PASS · 가이드 자동 트래킹 · guide/vendor/kind/link_kind 기록 · URL 추정(오늘의집·G마켓·KREAM) · "
          "내부·메일 링크 제외 · 표시 없는 페이지 미바인딩")
    return 0


if __name__ == "__main__":
    sys.exit(main())
