"""기본 추천순(제휴 직링크 우선) 검사 — 배포 전 로컬 검증용

index.html 의 정렬 헬퍼(recoRank·affRank·soonLeft·cmpReco)를 그대로 떼어
quickjs 로 돌려, 2026-12-15 통합 마스터 전략의 기본 노출 순서가 실제로 지켜지는지 본다.

확인 항목
1. 같은 그룹(판매 중 + 실물 사진) 안에서 제휴 직링크 상품이 무제휴 상품보다 먼저 온다.
2. 제휴 상품끼리는 D-day 14일 이내(마감·발매 임박)가 먼저, 그다음 최신 확인일 순.
3. 종료·품절 상품은 제휴 직링크가 있어도 판매 중 상품 뒤로 간다(기존 규칙 유지).
4. data.json 의 "pin" 고정 상품은 그대로 맨 앞에 남는다(편집자 의도 우선).
5. 제휴 상품이 첫 화면 상위 20건에서 차지하는 비중이 이전 정렬(제휴 기준 없음)보다 늘어난다.

    python3 tools/test_reco_sort.py
"""
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = (ROOT / "index.html").read_text(encoding="utf-8")

# 정렬에 필요한 함수만 index.html 에서 그대로 떼어 온다(구현 복제 금지).
FUNCS = [
    "todayLocal", "parseD", "diffDays", "ddayInfo", "pad2",
    "stockText", "isSoldOut", "isEnded", "statusOf", "isClosed",
    "photoOf", "hasPhoto",
    "sortDate", "ordOf", "recoRank", "affRank", "soonLeft", "pinOf",
    "cmpReco", "sortItems",
    "itemAffiliateLink", "hasDirectAffiliate",
]


def grab(name):
    start = SRC.index("\n  function %s(" % name) + 1
    end = SRC.index("\n  }\n", start) + len("\n  }\n")
    return SRC[start:end]


def context():
    import quickjs
    ctx = quickjs.Context()
    ctx.eval("var window = globalThis; var broken = {}; var state = { ord: {}, sort: 'reco' };")
    ctx.eval("var AFF = {};")
    for name in FUNCS:
        ctx.eval(grab(name))
    # 함수 사이에 선언된 상수도 index.html 값 그대로 옮긴다
    for const in ("SOON_DAYS",):
        line = [l for l in SRC.splitlines() if l.strip().startswith("var %s = " % const)][0]
        ctx.eval(line.strip())
    return ctx


def order(ctx, items):
    """cmpReco 로 정렬한 id 목록(이전 정렬과 비교용으로 affRank·soonLeft 무력화 판도 만든다)."""
    ctx.eval("var ITEMS = %s;" % json.dumps(items, ensure_ascii=False))
    ctx.eval("var i, seen = {}; for (i = 0; i < ITEMS.length; i++) { state.ord[ITEMS[i].id] = i; }")
    new_order = json.loads(ctx.eval(
        "JSON.stringify(ITEMS.slice().sort(cmpReco).map(function (it) { return it.id; }))"))
    # 이전 동작(제휴 기준 없음): affRank·soonLeft 를 고정값으로 바꿔 같은 데이터로 다시 정렬
    ctx.eval("function affRankOld() { return 0; } function soonLeftOld() { return 9999; }")
    ctx.eval("""
      var _aff = affRank, _soon = soonLeft;
      function cmpOld(a, b) {
        var pn = pinOf(b) - pinOf(a); if (pn) return pn;
        var r = recoRank(a) - recoRank(b); if (r) return r;
        var da = sortDate(a), db = sortDate(b);
        if (da !== db) return String(db).localeCompare(String(da));
        return ordOf(a) - ordOf(b);
      }
    """)
    old_order = json.loads(ctx.eval(
        "JSON.stringify(ITEMS.slice().sort(cmpOld).map(function (it) { return it.id; }))"))
    return new_order, old_order


def run_js(ctx, expr, payload):
    ctx.eval("var ITEMS = %s;" % json.dumps(payload, ensure_ascii=False))
    return ctx.eval(expr)


def synthetic(ctx):
    """실데이터에 D-day 제휴 상품이 적어서, 규칙 자체를 합성 상품으로 검사한다."""
    res = ctx.eval("""
      (function () {
        function iso(off) {
          var t = todayLocal();
          var d = new Date(t.getFullYear(), t.getMonth(), t.getDate() + off);
          return d.getFullYear() + "-" + pad2(d.getMonth() + 1) + "-" + pad2(d.getDate());
        }
        function mk(id, date, off, aff) {
          return { id: id, date: date, image: "x.jpg", title: id, store: "테스트",
            dday: off === null ? { type: "always" } : { type: "until", to: iso(off) },
            affiliate_links: aff ? { coupang: "https://link.coupang.com/a/test" } : {} };
        }
        var list = [
          mk("t-aff-urgent", "2026-12-01", 3, true),     /* 제휴 · D-3 */
          mk("t-aff-new", "2026-12-15", null, true),     /* 제휴 · 상시 최신 */
          mk("t-free-urgent", "2026-12-14", 1, false),   /* 무제휴 · 내일 마감 */
          mk("t-aff-closed", "2026-12-14", -5, true)     /* 제휴 · 종료 */
        ];
        list.sort(cmpReco);
        return JSON.stringify(list.map(function (it) { return it.id; }));
      })()
    """)
    got = json.loads(res)
    want = ["t-aff-urgent", "t-aff-new", "t-free-urgent", "t-aff-closed"]
    return got == want, got, want


def main():
    data = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
    items = data["items"]
    by_id = {it["id"]: it for it in items}
    ctx = context()
    new_order, old_order = order(ctx, items)

    fails = []

    def check(cond, msg):
        print(("  ok   " if cond else "  FAIL ") + msg)
        if not cond:
            fails.append(msg)

    def flags(it):
        p = json.dumps(it, ensure_ascii=False)
        return json.loads(ctx.eval(
            "JSON.stringify({rank: recoRank(%s), aff: affRank(%s), soon: soonLeft(%s), pin: pinOf(%s)})" % (p, p, p, p)))

    f = {i: flags(by_id[i]) for i in new_order}

    # 1·2. 같은 그룹 안에서 제휴 → 임박 → 최신 순 (인접 쌍 위반 검사)
    bad_aff, bad_soon, bad_date = [], [], []
    for a, b in zip(new_order, new_order[1:]):
        fa, fb = f[a], f[b]
        if fa["rank"] != fb["rank"] or fa["pin"] != fb["pin"]:
            continue
        if fa["aff"] > fb["aff"]:
            bad_aff.append((a, b))
        elif fa["aff"] == fb["aff"] == 0:
            sa, sb = fa["soon"], fb["soon"]
            if sa > sb:
                bad_soon.append((a, b))
            elif sa == sb and str(by_id[a].get("date") or "") < str(by_id[b].get("date") or ""):
                da = json.loads(ctx.eval("JSON.stringify(sortDate(%s))" % json.dumps(by_id[a], ensure_ascii=False)))
                db = json.loads(ctx.eval("JSON.stringify(sortDate(%s))" % json.dumps(by_id[b], ensure_ascii=False)))
                if da < db:
                    bad_date.append((a, b))

    check(not bad_aff, "같은 그룹에서 무제휴 상품이 제휴 상품보다 앞서지 않는다 (위반 %d쌍%s)" % (
        len(bad_aff), "" if not bad_aff else " 예: " + str(bad_aff[:3])))
    check(not bad_soon, "제휴 상품끼리 D-day 임박(D-14 이내)이 먼저 온다 (위반 %d쌍%s)" % (
        len(bad_soon), "" if not bad_soon else " 예: " + str(bad_soon[:3])))
    check(not bad_date, "그다음 최신 확인일 순 (위반 %d쌍%s)" % (
        len(bad_date), "" if not bad_date else " 예: " + str(bad_date[:3])))

    # 3. 종료·품절은 판매 중 뒤로
    ranks = [f[i]["rank"] for i in new_order]
    check(ranks == sorted(ranks), "종료·품절 상품은 판매 중 상품 뒤로 간다(판매 중 → 사진 없음 → 종료·품절)")

    # 4. pin 고정
    pinned = [i for i in new_order if f[i]["pin"] > 0]
    check(all(new_order.index(p) < 3 for p in pinned), "pin 고정 상품은 그대로 맨 앞(%d건: %s)" % (
        len(pinned), ", ".join(pinned)))

    # 5. 첫 화면 상위 20건의 제휴 비중
    def aff_ratio(order_ids, n=20):
        head = [by_id[i] for i in order_ids[:n]]
        return sum(1 for it in head if flags(it)["aff"] == 0), len(head)
    new_aff, n = aff_ratio(new_order)
    old_aff, _ = aff_ratio(old_order)
    check(new_aff >= old_aff, "상위 20건 제휴 상품 %d건(이전 정렬 %d건)" % (new_aff, old_aff))

    total_aff = sum(1 for it in items if flags(it)["aff"] == 0 and flags(it)["rank"] == 0)
    # 합성 케이스: 제휴 D-3 → 제휴 상시 최신 → 무제휴 임박 → 종료
    ok, got, want = synthetic(ctx)
    check(ok, "합성 검사: 제휴 D-3 우선·무제휴 임박보다 제휴 상시가 먼저·종료는 맨 뒤 (%s)" % ", ".join(got))
    print("  참고  판매 중·사진 있음 %d건 / 그중 제휴 직링크 %d건 / 전체 %d건" % (
        sum(1 for it in items if flags(it)["rank"] == 0), total_aff, len(items)))
    print("  참고  새 정렬 상위 10건: " + ", ".join(new_order[:10]))
    print("  참고  이전 정렬 상위 10건: " + ", ".join(old_order[:10]))

    print("ALL OK" if not fails else "ERRORS FOUND")
    return 0 if not fails else 1


def check_js():
    """문법 검사(tools/check_js.py)도 함께 돌린다."""
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "check_js.py"), str(ROOT / "index.html")],
                       capture_output=True, text=True)
    print(r.stdout.strip()[-600:])
    return r.returncode == 0


if __name__ == "__main__":
    ok = check_js()
    ok = (main() == 0) and ok
    sys.exit(0 if ok else 1)
