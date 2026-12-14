#!/usr/bin/env python3
"""전 페이지 상단 헤더를 메인(index.html) 기준으로 통일한다.

index.html 헤더(로고 + 상단 탭 7개 + 큐레이션 CTA)를 tools/site_nav.py 한 곳에서 만들고,
정적 페이지(archive / privacy / guides* / items*)에 같은 마크업과 CSS 를 넣는다.
생성 스크립트(tools/build_*.py)도 같은 모듈을 쓰므로 다시 생성해도 결과가 같다.

    python3 tools/apply_site_nav.py --check   # 반영 없이 무엇이 바뀔지 확인
    python3 tools/apply_site_nav.py           # 반영
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from site_nav import END, HH_SCRIPT, START, header_html, style_block  # noqa: E402

HERE = Path(__file__).resolve().parent.parent

# 활성 탭 — 페이지 성격에 맞는 탭 하나만 켠다.
ACTIVE = {
    "calendar.html": ("calendar", False),
    "chemi.html": ("chemi", False),
    "archive.html": ("archive", False),
    "privacy.html": (None, False),
    "items/index.html": ("grid", False),
}

HEADER_RE = re.compile(r"<header\b[^>]*>.*?</header>", re.S)


def targets():
    files = [HERE / "calendar.html", HERE / "chemi.html", HERE / "archive.html", HERE / "privacy.html"]
    files += sorted((HERE / "guides").glob("*.html"))
    files += sorted((HERE / "items").glob("*.html"))
    return [f for f in files if f.exists()]


def plan(path):
    """(prefix, active, curation) 를 정한다."""
    rel = path.relative_to(HERE)
    depth = len(rel.parts) - 1
    prefix = "" if depth == 0 else "../" * depth
    key = str(rel).replace("\\", "/")
    if key in ACTIVE:
        active, curation = ACTIVE[key]
    elif rel.parts[0] == "guides":
        active, curation = None, True
    else:  # items/*
        active, curation = "grid", False
    return prefix, active, curation


def apply_file(path, check=False):
    html = path.read_text(encoding="utf-8")
    prefix, active, curation = plan(path)
    header = header_html(prefix, active=active, curation=curation)

    m = HEADER_RE.search(html)
    if not m:
        return None, "헤더 없음"
    old_header = m.group(0)
    new = html[:m.start()] + header.strip() + html[m.end():]

    style = style_block()
    if START in new and END in new:
        a = new.index(START)
        b = new.index(END) + len(END)
        new = new[:a] + style + new[b:]
    else:
        head_end = new.find("</head>")
        if head_end < 0:
            return None, "</head> 없음"
        anchor = new.rfind("</style>", 0, head_end)
        if anchor < 0:  # <style> 이 없는 페이지면 </head> 바로 앞에 넣는다
            new = new[:head_end] + style + "\n" + new[head_end:]
        else:
            at = anchor + len("</style>")
            new = new[:at] + "\n" + style + new[at:]

    if path.name == "archive.html":
        if "site-nav:hh" in new:  # 이미 있으면 그 자리에서 같은 내용으로 교체
            a = new.index("<!-- site-nav:hh")
            b = new.index("</script>", a) + len("</script>\n")
            new = new[:a] + HH_SCRIPT + new[b:]
        else:
            new = new.replace("</body>", HH_SCRIPT + "</body>", 1)

    if new == html:
        return False, "변경 없음"
    if not check:
        path.write_text(new, encoding="utf-8")
    return True, "헤더 교체" if old_header != header.strip() else "CSS 갱신"


def main():
    check = "--check" in sys.argv
    changed = unchanged = skipped = 0
    for f in targets():
        ok, why = apply_file(f, check=check)
        if ok is None:
            skipped += 1
            print("SKIP %s — %s" % (f.relative_to(HERE), why))
        elif ok:
            changed += 1
            print("EDIT %s — %s" % (f.relative_to(HERE), why))
        else:
            unchanged += 1
    print("--- %s %d개 · 변경 없음 %d개 · 건너뜀 %d개"
          % ("확인(미반영)" if check else "반영", changed, unchanged, skipped))


if __name__ == "__main__":
    main()
