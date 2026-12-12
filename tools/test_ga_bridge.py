"""kitty-track.js GA4 브리지 동작 확인 (배포 전 로컬 검증용)

quickjs 로 kitty-track.js 를 가짜 window(gtag·localStorage·location)에 올려
커스텀 이벤트가 의도한 이름·파라미터로만 나가는지 봅니다.

    python3 tools/test_ga_bridge.py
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
window.location = { pathname: "/index.html", href: "https://todaykitty.kr/" };
"""

WITH_GTAG = """
window.gtag = function () { __sent.push(Array.prototype.slice.call(arguments)); };
"""


def dump(ctx):
    return json.loads(ctx.eval(
        "JSON.stringify(__sent.map(function (a) { "
        "return { kind: a[0], name: a[1], p: a[2] || {} }; }))"
    ))


def main():
    failures = []

    # ---- gtag 있음 ----
    ctx = quickjs.Context()
    ctx.eval(HARNESS + WITH_GTAG)
    ctx.eval(SRC)
    ctx.eval("""
      window.trackClick({ itemId: "seven-diary", itemTitle: "헬로키티 다이어리",
                          store: "세븐일레븐", vendor: "coupang",
                          vendorLabel: "쿠팡(파트너스)", kind: "affiliate" });
      window.trackClick({ itemId: "sb-dante-tumbler", itemTitle: "단테 텀블러",
                          vendor: "official", vendorLabel: "원문·공식", kind: "source" });
      window.trackClick({ itemId: "cu-star-jelly", itemTitle: "산리오별빛젤리",
                          vendor: "naver", vendorLabel: "네이버 쇼핑", kind: "channel" });
      window.trackClick({ itemId: "seven-diary", itemTitle: "헬로키티 다이어리",
                          vendor: "coupang", vendorLabel: "쿠팡(파트너스)",
                          kind: "affiliate", linkKind: "direct_affiliate" });
      window.trackClick({ vendor: "contact", vendorLabel: "문의·제휴", kind: "inquiry-copy" });
      window.KITTY_GA.itemView({ id: "seven-wreath-set", title: "헬로키티 리스인형세트",
                                 category: "편의점·마트", content_type: "sale" });
      window.KITTY_GA.itemView({ id: "popup-x", title: "팝업", category: "팝업·전시" });
      window.KITTY_GA.filterChange("굿즈");
    """)
    events = dump(ctx)

    def find(name):
        return [e for e in events if e["name"] == name]

    store = find("kitty_store_click")
    views = find("kitty_item_view")
    filters = find("kitty_filter_change")

    if len(store) != 4:
        failures.append(f"kitty_store_click {len(store)}건 (기대 4건, 문의 클릭은 제외): {events}")
    else:
        kinds = [e["p"].get("link_kind") for e in store]
        if kinds != ["affiliate", "official", "direct", "direct_affiliate"]:
            failures.append(f"link_kind 매핑 {kinds} (기대 affiliate·official·direct·direct_affiliate)")
        first = store[0]["p"]
        if first.get("channel") != "coupang" or first.get("item_id") != "seven-diary" \
                or first.get("item_title") != "헬로키티 다이어리":
            failures.append(f"channel·item 파라미터 {first}")
        if "channel_label" not in first:
            failures.append("channel_label 누락")

    if len(views) != 2:
        failures.append(f"kitty_item_view {len(views)}건 (기대 2건)")
    else:
        v = views[0]["p"]
        if v.get("item_id") != "seven-wreath-set" or v.get("category") != "편의점·마트" \
                or v.get("content_type") != "sale":
            failures.append(f"item_view 파라미터 {v}")
        if views[1]["p"].get("content_type") != "sale":
            failures.append(f"content_type 기본값 {views[1]['p']}")

    if len(filters) != 1 or filters[0]["p"].get("category") != "굿즈":
        failures.append(f"kitty_filter_change {filters}")

    # 클릭 기록(localStorage)은 GA와 무관하게 남아야 한다
    if ctx.eval("window.KITTY_TRACK.read().length") != 5:
        failures.append("localStorage 클릭 기록이 5건이 아님 (GA 연동이 기록을 막음)")
    if ctx.eval("window.KITTY_TRACK.read()[3].linkKind") != "direct_affiliate":
        failures.append("클릭 기록에 linkKind(direct_affiliate)가 남지 않음")

    # ---- gtag 없음 ----
    ctx2 = quickjs.Context()
    ctx2.eval(HARNESS)
    ctx2.eval(SRC)
    ctx2.eval("""
      window.trackClick({ itemId: "a", vendor: "coupang", kind: "affiliate" });
      window.KITTY_GA.itemView({ id: "a", title: "t" });
      window.KITTY_GA.filterChange("전체");
    """)
    if ctx2.eval("window.KITTY_GA.ready()") is not False:
        failures.append("gtag 없을 때 ready()가 false가 아님")
    if ctx2.eval("window.KITTY_TRACK.read().length") != 1:
        failures.append("gtag 없을 때 클릭 기록이 남지 않음")

    if failures:
        print("FAIL")
        for f in failures:
            print(" -", f)
        return 1
    print("PASS · kitty_store_click 4건(affiliate/official/direct/direct_affiliate) · kitty_item_view 2건 · "
          "kitty_filter_change 1건 · 문의 클릭 GA 미전송 · gtag 없을 때 무예외·기록 유지")
    return 0


if __name__ == "__main__":
    sys.exit(main())
