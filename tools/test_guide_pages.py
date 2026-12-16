"""가이드 13편 트래킹 태그 전수 검사 (배포 전 로컬 검증용)

guides/*.html 13편에 GA4(G-Q8MB34WJS9) 스니펫·kitty-track.js·클릭 트래킹 속성이
빠짐없이 들어갔는지, 기존 head/본문 구조가 그대로인지 확인합니다.

    python3 tools/test_guide_pages.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
GUIDES = ROOT / "guides"
GA_ID = "G-Q8MB34WJS9"
SLUGS = [
    "beauty", "desk", "gift-budget", "holiday-gift", "home-living", "home-party-tableware",
    "japan-dec", "magsafe", "popup", "puroland-trip", "stock", "verish", "winter-room",
]

GA_LOAD = '<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>' % GA_ID
GA_CONFIG = "gtag('config', '%s');" % GA_ID
TRACK_SRC = re.compile(r'<script src="\.\./kitty-track\.js\?v=[^"]+"></script>')
BODY = re.compile(r'<body data-kitty-page data-guide="([^"]+)" data-guide-title="([^"]+)">')


def main():
    failures = []
    seen_slugs = []

    for slug in SLUGS:
        path = GUIDES / (slug + ".html")
        if not path.exists():
            failures.append("%s: 파일 없음" % path.name)
            continue
        src = path.read_text(encoding="utf-8")

        # 1. GA4 스니펫
        if src.count(GA_LOAD) != 1:
            failures.append("%s: gtag.js 로더 %d개 (기대 1개)" % (path.name, src.count(GA_LOAD)))
        if src.count(GA_CONFIG) != 1:
            failures.append("%s: gtag config %d개 (기대 1개)" % (path.name, src.count(GA_CONFIG)))
        if src.count(GA_ID) != 2:
            failures.append("%s: 측정 ID %d회 (기대 2회: 로더+config)" % (path.name, src.count(GA_ID)))
        head_end = src.find("</head>")
        if head_end < 0 or src.find(GA_LOAD) > head_end:
            failures.append("%s: GA 스니펫이 </head> 밖" % path.name)

        # 2. kitty-track.js (상대경로 ../)
        if not TRACK_SRC.search(src):
            failures.append("%s: ../kitty-track.js 스크립트 없음" % path.name)
        if not (ROOT / "kitty-track.js").exists():
            failures.append("kitty-track.js 파일 자체가 없음")
        track_pos = src.find("../kitty-track.js")
        if track_pos > src.find("</body>"):
            failures.append("%s: kitty-track.js 가 </body> 뒤" % path.name)

        # 3. body 식별자
        m = BODY.search(src)
        if not m:
            failures.append("%s: body 에 data-kitty-page/data-guide/data-guide-title 없음" % path.name)
        else:
            seen_slugs.append(m.group(1))
            if m.group(1) != slug:
                failures.append("%s: data-guide=%r (파일명과 불일치)" % (path.name, m.group(1)))
            if not m.group(2).strip():
                failures.append("%s: data-guide-title 이 비어 있음" % path.name)
            h1 = re.search(r"<h1>(.*?)</h1>", src, re.S)
            if h1 and h1.group(1).strip() != m.group(2):
                failures.append("%s: data-guide-title 과 h1 불일치" % path.name)

        # 4. CTA 클릭 트래킹 속성
        for tag in re.findall(r'<a class="cta" href="https?://[^>]*>', src):
            if 'data-track="1"' not in tag:
                failures.append("%s: CTA 에 data-track 없음 → %s" % (path.name, tag[:90]))
            if 'data-kind="' not in tag:
                failures.append("%s: CTA 에 data-kind 없음 → %s" % (path.name, tag[:90]))
            if 'data-link-kind="' not in tag:
                failures.append("%s: CTA 에 data-link-kind 없음 → %s" % (path.name, tag[:90]))
            if 'rel="noopener sponsored nofollow"' in tag and 'data-vendor="' not in tag:
                failures.append("%s: 제휴 CTA 에 data-vendor 없음 → %s" % (path.name, tag[:90]))

        # 5. 기존 head/본문 구조 유지
        for needle in ("<title>", 'name="description"', 'rel="canonical"',
                       'property="og:title"', 'name="viewport"'):
            if needle not in src:
                failures.append("%s: %s 누락" % (path.name, needle))
        if src.count("<body") != 1 or src.count("</body>") != 1:
            failures.append("%s: body 태그 개수 이상" % path.name)
        if not src.rstrip().endswith("</html>"):
            failures.append("%s: </html> 로 끝나지 않음" % path.name)

    if sorted(seen_slugs) != sorted(SLUGS):
        failures.append("data-guide 목록이 기대와 다름: %s" % sorted(seen_slugs))

    if failures:
        print("FAIL")
        for f in failures:
            print(" -", f)
        return 1
    print("PASS · 가이드 %d편 GA4(%s)·kitty-track.js·body 식별자·CTA 트래킹 속성 전수 확인"
          % (len(SLUGS), GA_ID))
    return 0


if __name__ == "__main__":
    sys.exit(main())
