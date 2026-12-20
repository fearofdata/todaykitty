#!/usr/bin/env python3
"""todaykitty.kr 지표 수집기 — 무료 공식 API만 사용한다(브라우저 크롤링 없음).

  Cloudflare GraphQL Analytics  (zone todaykitty.kr, 읽기 전용 API 토큰)
  GA4 Data API                 (속성 569270765, 서비스 계정)
  Search Console API           (sc-domain:todaykitty.kr, 서비스 계정)

사용:
  python3 tools/kitty_metrics.py                 # 사람이 읽는 요약
  python3 tools/kitty_metrics.py --json          # 기계용 JSON
  python3 tools/kitty_metrics.py --source cf     # 한 소스만 (cf|ga4|gsc|all)

자격 증명:
  CLOUDFLARE_ANALYTICS_TOKEN   환경변수(vault `CLOUDFLARE_ANALYTICS_TOKEN`)
  서비스 계정 키 JSON           GA4_SA_KEY 환경변수 또는 기본 경로

각 소스는 따로 상태를 보고한다. GA4·GSC 권한이 아직 없으면 그 소스만
"error"로 표시되고 나머지는 정상 값을 낸다(스크립트는 계속 진행).
"""
import argparse
import base64
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

KST = timezone(timedelta(hours=9))

CF_GRAPHQL = "https://api.cloudflare.com/client/v4/graphql"
CF_ZONE_TAG = "fc4c5b5d436680f3a6e8200823366bae"      # todaykitty.kr
CF_ZONE_NAME = "todaykitty.kr"

GA4_PROPERTY = "569270765"
GSC_SITE = "sc-domain:todaykitty.kr"

DEFAULT_SA_KEY = "/workspace/downloads/opportune-epoch-469112-a4-159316cafb71.json"

GA4_EVENTS = [
    ("kitty_item_view", "상품 조회"),
    ("kitty_store_click", "판매처 클릭"),
    ("kitty_guide_view", "가이드 조회"),
    ("kitty_filter_change", "필터 변경"),
    ("kitty_chemi_submit", "케미 제출"),
    ("kitty_chemitalk_click", "케미토크 클릭"),
    ("kitty_guide_item_click", "가이드 상품 클릭"),
    ("kitty_guide_check", "가이드 체크"),
]

# 봇으로 볼 User-Agent 조각(소문자 비교)
BOT_MARKERS = ("bot", "crawler", "spider", "gptbot", "chatgpt-user", "claude-web",
               "claude-user", "anthropic", "perplexity", "ccbot", "bytespider",
               "amazonbot", "applebot", "yeti", "headlesschrome", "python-requests",
               "curl/", "wget")


# ---------------------------------------------------------------- 공통 유틸

def http_json(url, data=None, headers=None, timeout=25):
    body = json.dumps(data).encode() if data is not None else None
    request = urllib.request.Request(url, data=body, headers=headers or {})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            raw = response.read(4 * 1024 * 1024)
    except urllib.error.HTTPError as err:
        detail = ""
        try:
            detail = err.read(1024).decode("utf-8", "replace")
        except Exception:
            pass
        raise RuntimeError(f"HTTP {err.code} {err.reason}: {detail}") from err
    return json.loads(raw)


def now_kst():
    return datetime.now(KST)


# ---------------------------------------------------------------- Cloudflare

CF_QUERY = """
query($zone:String!,$since:Time!,$until:Time!,$sinceDay:Date!){
  viewer{ zones(filter:{zoneTag:$zone}){
    hourly: httpRequests1hGroups(limit:72, filter:{datetime_geq:$since, datetime_lt:$until}, orderBy:[datetime_ASC]){
      dimensions{ datetime }
      sum{ requests pageViews }
      uniq{ uniques }
    }
    daily: httpRequests1dGroups(limit:9, filter:{date_geq:$sinceDay}, orderBy:[date_ASC]){
      dimensions{ date }
      sum{ requests }
      uniq{ uniques }
    }
  } }
}
"""

CF_PATHS_QUERY = """
query($zone:String!,$since:Time!,$until:Time!){
  viewer{ zones(filter:{zoneTag:$zone}){
    httpRequestsAdaptiveGroups(limit:15, filter:{datetime_geq:$since, datetime_lt:$until}, orderBy:[count_DESC]){
      count
      dimensions{ clientRequestPath }
    }
  } }
}
"""

CF_UA_QUERY = """
query($zone:String!,$since:Time!,$until:Time!){
  viewer{ zones(filter:{zoneTag:$zone}){
    httpRequestsAdaptiveGroups(limit:100, filter:{datetime_geq:$since, datetime_lt:$until}, orderBy:[count_DESC]){
      count
      dimensions{ userAgent }
    }
  } }
}
"""

SYSTEM_PATH_PREFIXES = ("/cdn-cgi/", "/favicon.ico", "/kitty-track.js", "/affiliate-config.js",
                        "/robots.txt", "/data.json", "/archive.json", "/assets/logo/",
                        "/sitemap.xml", "/llms.txt", "/llms-full.txt")

def _cf_zones(query, variables):
    payload = http_json(CF_GRAPHQL, {"query": query, "variables": variables},
                        {"Authorization": "Bearer " + os.environ.get("CLOUDFLARE_ANALYTICS_TOKEN", "").strip(),
                         "Content-Type": "application/json"})
    if payload.get("errors"):
        raise RuntimeError("cloudflare graphql: " + json.dumps(payload["errors"], ensure_ascii=False)[:300])
    zones = ((payload.get("data") or {}).get("viewer") or {}).get("zones") or []
    if not zones:
        raise RuntimeError("cloudflare graphql: zone rows missing")
    return zones[0]


def item_requests_since(minutes=90, limit=10):
    """최근 N분 동안 상품 이미지 경로별 요청 수(어떤 상품이 갑자기 퍼지는지 보는 신호)."""
    now = datetime.now(timezone.utc)
    query = """
query($zone:String!,$since:Time!,$until:Time!){
  viewer{ zones(filter:{zoneTag:$zone}){
    httpRequestsAdaptiveGroups(limit:%d, filter:{datetime_geq:$since, datetime_lt:$until, clientRequestPath_like:"/assets/items/%%"}, orderBy:[count_DESC]){
      count
      dimensions{ clientRequestPath }
    }
  } }
}
""" % limit
    zone = _cf_zones(query, {"zone": CF_ZONE_TAG,
                             "since": (now - timedelta(minutes=minutes)).strftime("%Y-%m-%dT%H:%M:%SZ"),
                             "until": now.strftime("%Y-%m-%dT%H:%M:%SZ")})
    return [{"path": row["dimensions"]["clientRequestPath"], "requests": row["count"]}
            for row in (zone.get("httpRequestsAdaptiveGroups") or [])]


def collect_cloudflare():
    now = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    since = (now - timedelta(hours=48)).strftime("%Y-%m-%dT%H:%M:%SZ")
    until = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    today = now_kst().date().isoformat()
    zone = _cf_zones(CF_QUERY, {"zone": CF_ZONE_TAG, "since": since, "until": until, "sinceDay": today})

    raw_hourly = zone.get("hourly") or []
    series = []
    for row in raw_hourly:
        stamp = datetime.strptime(row["dimensions"]["datetime"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        series.append({"hour": row["dimensions"]["datetime"],
                       "kst": stamp.astimezone(KST).strftime("%Y-%m-%d %H:%M"),
                       "requests": row["sum"]["requests"],
                       "pageviews": row["sum"]["pageViews"],
                       "uniques": row["uniq"]["uniques"]})

    today_kst = now_kst().date().isoformat()
    today_rows = [row for row in series if row["kst"].startswith(today_kst)]
    recent24 = [row for row in series
                if row["hour"] >= (now - timedelta(hours=24)).strftime("%Y-%m-%dT%H:%M:%SZ")]
    prev24 = [row for row in series
              if (now - timedelta(hours=48)).strftime("%Y-%m-%dT%H:%M:%SZ") <= row["hour"]
              < (now - timedelta(hours=24)).strftime("%Y-%m-%dT%H:%M:%SZ")]
    daily = [{"date": row["dimensions"]["date"], "requests": row["sum"]["requests"],
              "uniques": row["uniq"]["uniques"]} for row in (zone.get("daily") or [])]

    paths = _cf_zones(CF_PATHS_QUERY, {"zone": CF_ZONE_TAG,
                                       "since": (now - timedelta(hours=24)).strftime("%Y-%m-%dT%H:%M:%SZ"),
                                       "until": until})
    top_paths = [{"path": row["dimensions"]["clientRequestPath"], "requests": row["count"]}
                 for row in (paths.get("httpRequestsAdaptiveGroups") or [])]

    ua_zone = _cf_zones(CF_UA_QUERY, {"zone": CF_ZONE_TAG,
                                      "since": (now - timedelta(hours=24)).strftime("%Y-%m-%dT%H:%M:%SZ"),
                                      "until": until})
    ua_rows = [{"ua": row["dimensions"]["userAgent"], "requests": row["count"]}
               for row in (ua_zone.get("httpRequestsAdaptiveGroups") or [])]
    bots = [row for row in ua_rows if any(marker in row["ua"].lower() for marker in BOT_MARKERS)]

    return {
        "source": "cloudflare",
        "zone": CF_ZONE_NAME,
        "requests_24h": sum(row["requests"] for row in recent24),
        "uniques_24h": sum(row["uniques"] for row in recent24),
        "requests_prev24h": sum(row["requests"] for row in prev24),
        "uniques_prev24h": sum(row["uniques"] for row in prev24),
        "requests_today": sum(row["requests"] for row in today_rows),
        "pageviews_today": sum(row["pageviews"] for row in today_rows),
        "uniques_today": sum(row["uniques"] for row in today_rows),
        "today_note": "KST 자정부터 지금까지 1시간 단위 합(방문자는 시간별 고유값 합)",
        "bot_requests_24h": sum(row["requests"] for row in bots),
        "bot_agents_24h": [{"ua": row["ua"][:80], "requests": row["requests"]}
                           for row in sorted(bots, key=lambda r: -r["requests"])[:8]],
        "top_paths_24h": [row for row in top_paths
                          if not row["path"].startswith(SYSTEM_PATH_PREFIXES)][:10],
        "hourly": series,
        "daily": daily,
        "observed_at": now_kst().strftime("%Y-%m-%d %H:%M"),
    }


# ---------------------------------------------------------------- Google (서비스 계정)

_SA_TOKEN = {"value": None, "expires": 0}


def google_access_token():
    if _SA_TOKEN["value"] and _SA_TOKEN["expires"] > time.time() + 60:
        return _SA_TOKEN["value"]
    key_path = os.environ.get("GA4_SA_KEY") or DEFAULT_SA_KEY
    key = json.loads(Path(key_path).read_text(encoding="utf-8"))

    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import padding

    def b64(raw):
        return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()

    issued = int(time.time())
    header = b64(json.dumps({"alg": "RS256", "typ": "JWT"}).encode())
    claim = b64(json.dumps({
        "iss": key["client_email"],
        "scope": ("https://www.googleapis.com/auth/analytics.readonly "
                  "https://www.googleapis.com/auth/webmasters.readonly"),
        "aud": "https://oauth2.googleapis.com/token",
        "iat": issued, "exp": issued + 3600,
    }).encode())
    signing_input = (header + "." + claim).encode()
    private_key = serialization.load_pem_private_key(key["private_key"].encode(), password=None)
    signature = private_key.sign(signing_input, padding.PKCS1v15(), hashes.SHA256())
    assertion = header + "." + claim + "." + b64(signature)

    body = urllib.parse.urlencode({
        "grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer",
        "assertion": assertion,
    }).encode()
    request = urllib.request.Request("https://oauth2.googleapis.com/token", data=body,
                                     headers={"Content-Type": "application/x-www-form-urlencoded"})
    with urllib.request.urlopen(request, timeout=20) as response:
        token = json.loads(response.read())
    _SA_TOKEN["value"] = token["access_token"]
    _SA_TOKEN["expires"] = issued + int(token.get("expires_in", 3600))
    return _SA_TOKEN["value"]


def collect_ga4():
    token = google_access_token()
    headers = {"Authorization": "Bearer " + token, "Content-Type": "application/json"}

    def run_report(start, end, metrics, dimensions=None, limit=None):
        payload = {"dateRanges": [{"startDate": start, "endDate": end}],
                   "metrics": [{"name": m} for m in metrics]}
        if dimensions:
            payload["dimensions"] = [{"name": d} for d in dimensions]
        if limit:
            payload["limit"] = limit
        return http_json(f"https://analyticsdata.googleapis.com/v1beta/properties/{GA4_PROPERTY}:runReport",
                         payload, headers)

    today = run_report("today", "today", ["activeUsers", "screenPageViews"])
    today_totals = (today.get("totals") or [{}])[0] if today.get("totals") else {}
    today_metrics = [m.get("value") for m in (today_totals.get("metricValues") or [])]
    if not today_metrics and today.get("rows"):
        today_metrics = [v.get("value") for v in today["rows"][0]["metricValues"]]

    week = run_report("7daysAgo", "today", ["activeUsers", "screenPageViews"])
    week_totals = (week.get("totals") or [{}])[0] if week.get("totals") else {}
    week_metrics = [m.get("value") for m in (week_totals.get("metricValues") or [])]
    if not week_metrics and week.get("rows"):
        week_metrics = [v.get("value") for v in week["rows"][0]["metricValues"]]

    events_report = run_report("today", "today", ["eventCount"], dimensions=["eventName"], limit=50)
    counts = {row["dimensionValues"][0]["value"]: int(row["metricValues"][0]["value"])
              for row in events_report.get("rows") or []}

    item_view = run_report("today", "today", ["eventCount"], dimensions=["customEvent:item_title"], limit=10)

    return {
        "source": "ga4",
        "property": GA4_PROPERTY,
        "visitors_today": int(today_metrics[0]) if today_metrics and today_metrics[0] else 0,
        "pageviews_today": int(today_metrics[1]) if len(today_metrics) > 1 and today_metrics[1] else 0,
        "visitors_7d": int(week_metrics[0]) if week_metrics and week_metrics[0] else 0,
        "pageviews_7d": int(week_metrics[1]) if len(week_metrics) > 1 and week_metrics[1] else 0,
        "events_today": {name: counts.get(name, 0) for name, _ in GA4_EVENTS},
        "top_items_today": [
            {"title": row["dimensionValues"][0]["value"], "views": int(row["metricValues"][0]["value"])}
            for row in item_view.get("rows") or []
        ],
        "observed_at": now_kst().strftime("%Y-%m-%d %H:%M"),
    }


def collect_gsc(days=7):
    token = google_access_token()
    site = urllib.parse.quote(GSC_SITE, safe="")
    start = (now_kst().date() - timedelta(days=days)).isoformat()
    end = (now_kst().date() - timedelta(days=1)).isoformat()
    payload = {"startDate": start, "endDate": end, "type": "web"}
    totals = http_json(f"https://searchconsole.googleapis.com/webmasters/v3/sites/{site}/searchAnalytics/query",
                       payload, {"Authorization": "Bearer " + token, "Content-Type": "application/json"})
    rows = totals.get("rows") or []
    clicks = round(rows[0]["clicks"]) if rows else 0
    impressions = round(rows[0]["impressions"]) if rows else 0
    position = round(rows[0]["position"], 1) if rows else 0

    queries = http_json(f"https://searchconsole.googleapis.com/webmasters/v3/sites/{site}/searchAnalytics/query",
                        dict(payload, dimensions=["query"], rowLimit=10),
                        {"Authorization": "Bearer " + token, "Content-Type": "application/json"})
    return {
        "source": "gsc",
        "site": GSC_SITE,
        "range": {"start": start, "end": end},
        "clicks": clicks,
        "impressions": impressions,
        "ctr": (round(rows[0]["ctr"] * 100, 1) if rows else 0),
        "position": position,
        "top_queries": [
            {"query": row["keys"][0], "clicks": round(row["clicks"]),
             "impressions": round(row["impressions"]), "position": round(row["position"], 1)}
            for row in (queries.get("rows") or [])
        ],
        "observed_at": now_kst().strftime("%Y-%m-%d %H:%M"),
    }


# ---------------------------------------------------------------- 실행

def safe(name, fn):
    try:
        value = fn()
        return value
    except urllib.error.HTTPError as error:
        detail = error.read().decode(errors="replace")[:300]
        return {"source": name, "error": f"HTTP {error.code}: {detail}"}
    except Exception as error:  # noqa: BLE001 - 소스별 실패를 값으로 돌려준다
        return {"source": name, "error": f"{type(error).__name__}: {error}"}


def main():
    parser = argparse.ArgumentParser(description="todaykitty.kr 지표 (Cloudflare / GA4 / Search Console)")
    parser.add_argument("--source", default="all", choices=["all", "cf", "ga4", "gsc"])
    parser.add_argument("--json", action="store_true", help="JSON으로 출력")
    parser.add_argument("--days", type=int, default=7, help="GSC 조회 기간(일)")
    args = parser.parse_args()

    result = {}
    if args.source in ("all", "cf"):
        result["cloudflare"] = safe("cloudflare", collect_cloudflare)
    if args.source in ("all", "ga4"):
        result["ga4"] = safe("ga4", collect_ga4)
    if args.source in ("all", "gsc"):
        result["gsc"] = safe("gsc", lambda: collect_gsc(args.days))

    if args.json:
        print(json.dumps({"generated_at": now_kst().strftime("%Y-%m-%d %H:%M"),
                          "sources": result}, ensure_ascii=False, indent=1))
        return 0

    for name, data in result.items():
        print(f"<{name}>")
        if "error" in data:
            print("  실패:", data["error"])
            continue
        for key, value in data.items():
            if key in ("hourly", "daily", "source"):
                continue
            print(f"  {key}: {value}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
