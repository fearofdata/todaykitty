"""제휴 직링크(affiliate_links) 우선순위 고정 검사 — 배포 전/수정 후 로컬 검증용

index.html·card-generator.html 에 실제로 들어 있는 헬퍼 함수를 그대로 떼어내
quickjs 로 돌려, 링크 선택 우선순위가 아래 4단계로 고정돼 있는지 확인합니다.

    ① item.affiliate_links[채널]  상품별 개별 제휴 직링크 (최우선)
    ② 채널 linkTemplate           채널 공통 제휴 링크
    ③ 채널 searchTemplate         기본 검색
    ④ fallback

    python3 tools/test_affiliate_links.py
"""
import json
import pathlib
import sys

import quickjs

ROOT = pathlib.Path(__file__).resolve().parent.parent

HELPERS_START = "  function fillTpl(tpl, keyword) {"
HELPERS_END_HUB = '    return "channel_direct";\n  }'
HELPERS_END_CARD = "    return null;\n  }"


def slice_helpers(name, end_marker):
    src = (ROOT / name).read_text(encoding="utf-8")
    start = src.index(HELPERS_START)
    end = src.index(end_marker, start) + len(end_marker)
    return src[start:end]


def new_context(file_name, end_marker):
    ctx = quickjs.Context()
    ctx.eval("var window = globalThis;")
    ctx.eval((ROOT / "affiliate-config.js").read_text(encoding="utf-8"))
    ctx.eval("""
      var CFG = window.KITTY_CONFIG;
      var AFF = CFG.affiliate;
      function esc(s) { return String(s == null ? "" : s); }
    """)
    ctx.eval(slice_helpers(file_name, end_marker))
    return ctx


def run(ctx, expr):
    return json.loads(ctx.eval("JSON.stringify(%s)" % expr))


def main():
    failures = []

    def check(label, actual, expected):
        if actual != expected:
            failures.append("%s\n    기대: %r\n    실제: %r" % (label, expected, actual))

    # ---- 1. 허브(index.html) 헬퍼 ----
    hub = new_context("index.html", HELPERS_END_HUB)
    direct_item = {"id": "t", "coupang_keyword": "헬로키티 키링",
                   "affiliate_links": {"coupang": "https://link.coupang.com/a/DIRECT"}}
    plain_item = {"id": "t", "coupang_keyword": "헬로키티 키링"}

    # ① 상품 직링크가 최우선
    check("① 상품 직링크",
          run(hub, 'affiliateUrl("coupang", "헬로키티 키링", "", %s)' % json.dumps(direct_item)),
          "https://link.coupang.com/a/DIRECT")
    check("① 제휴 표시", run(hub, 'hasAffiliateCode("coupang", %s)' % json.dumps(direct_item)), True)
    check("① link_kind", run(hub, 'linkKindFor("coupang", %s)' % json.dumps(direct_item)), "direct_affiliate")

    # ③ 제휴 코드가 없으면 검색 폴백
    search = run(hub, 'affiliateUrl("coupang", "키 링", "", %s)' % json.dumps(plain_item))
    check("③ 검색 폴백", search, "https://www.coupang.com/np/search?q=%ED%82%A4%20%EB%A7%81")
    check("③ 제휴 아님", run(hub, 'hasAffiliateCode("coupang", %s)' % json.dumps(plain_item)), False)
    check("③ link_kind", run(hub, 'linkKindFor("coupang", %s)' % json.dumps(plain_item)), "search_fallback")

    # ② 채널 템플릿 < ① 상품 직링크
    hub.eval('AFF.naver.linkTemplate = "https://naver.me/{keyword}";')
    check("② 채널 템플릿",
          run(hub, 'affiliateUrl("naver", "키링", "", %s)' % json.dumps(plain_item)),
          "https://naver.me/%ED%82%A4%EB%A7%81")
    check("② link_kind", run(hub, 'linkKindFor("naver", %s)' % json.dumps(plain_item)), "template_affiliate")
    both = {"id": "t", "affiliate_links": {"naver": "https://naver.me/DIRECT"}}
    check("① > ② 우선순위",
          run(hub, 'affiliateUrl("naver", "키링", "", %s)' % json.dumps(both)),
          "https://naver.me/DIRECT")

    # ④ 알 수 없는/꺼진 채널은 fallback
    check("④ fallback", run(hub, 'affiliateUrl("nope", "키링", "https://fallback", %s)' % json.dumps(plain_item)),
          "https://fallback")
    hub.eval('AFF.kream.enabled = false;')
    check("④ enabled=false", run(hub, 'affiliateUrl("kream", "키링", "https://fallback", %s)' % json.dumps(plain_item)),
          "https://fallback")

    # 형식이 망가진 affiliate_links 는 무시(크래시 없음)
    for broken in ("[]", '"string"', "null", '{"coupang": 123}', '{"coupang": ""}'):
        item = '{"id":"t","coupang_keyword":"키링","affiliate_links":%s}' % broken
        check("깨진 affiliate_links 무시 %s" % broken,
              run(hub, 'affiliateUrl("coupang", "키링", "", %s)' % item),
              "https://www.coupang.com/np/search?q=%ED%82%A4%EB%A7%81")
        check("깨진 affiliate_links 제휴 아님 %s" % broken,
              run(hub, 'hasAffiliateCode("coupang", %s)' % item), False)

    # ---- 2. 카드 생성기(card-generator.html) purchaseLink ----
    card = new_context("card-generator.html", HELPERS_END_CARD)
    check("생성기: 직링크 있는 상품",
          run(card, 'purchaseLink(%s)' % json.dumps(direct_item)),
          {"key": "coupang", "url": "https://link.coupang.com/a/DIRECT", "kind": "direct_affiliate"})
    check("생성기: 링크 없는 상품은 허브로만 안내", run(card, 'purchaseLink(%s)' % json.dumps(plain_item)), None)

    # ---- 3. 설정 파일과 collect_news.py 채널 키 일치 ----
    cfg_keys = run(hub, "CFG.stores")
    sys.path.insert(0, str(ROOT))
    import collect_news  # noqa: E402  (경로 확보 후 import)
    if list(collect_news.AFFILIATE_CHANNELS) != list(cfg_keys):
        failures.append("collect_news.AFFILIATE_CHANNELS 와 affiliate-config.js stores 가 다릅니다\n"
                        "    collect_news: %s\n    config: %s"
                        % (list(collect_news.AFFILIATE_CHANNELS), cfg_keys))

    print("제휴 직링크 우선순위 검사")
    print("-" * 60)
    if failures:
        for f in failures:
            print("[실패] " + f)
        print("-" * 60)
        print("결과: 실패 %d건" % len(failures))
        return 1
    print("결과: 통과 (① 직링크 → ② 템플릿 → ③ 검색 → ④ fallback)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
