#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
data.json 을 index.html / card-generator.html 의 인라인 폴백 블록에 주입합니다.

사용법 (이 폴더에서):
    python3 build.py

- data.json 만 고치고 파일을 file:// 로 열면 인라인 폴백(예전 데이터)이 보입니다.
- 그래서 data.json 수정 후 이 스크립트를 한 번 돌려 주세요.
- Cloudflare Pages 등에 배포하면 브라우저가 data.json 을 먼저 읽으므로 이 과정 없이도 반영됩니다.
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "data.json"
TARGETS = ("index.html", "card-generator.html")
PATTERN = re.compile(
    r'(<script id="fallback-data" type="application/json">)(.*?)(</script>)',
    re.S,
)


def load_data():
    with DATA.open(encoding="utf-8") as fp:
        return json.load(fp)


def dump_data(data):
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    # </script> 로 조기 종료되지 않도록
    return text.replace("</", "<\\/")


def inject(path, payload):
    text = path.read_text(encoding="utf-8")
    if not PATTERN.search(text):
        raise SystemExit("[x] fallback-data 마커 없음: %s" % path.name)
    new_text = PATTERN.sub(lambda m: m.group(1) + payload + m.group(3), text, count=1)
    path.write_text(new_text, encoding="utf-8")
    print("[v] %-22s %6d bytes 주입" % (path.name, len(payload)))


def main():
    if not DATA.exists():
        raise SystemExit("[x] data.json 이 없습니다: %s" % DATA)
    data = load_data()
    if not isinstance(data.get("items"), list) or not data["items"]:
        raise SystemExit("[x] data.json 에 items 배열이 비어 있습니다")
    payload = dump_data(data)
    for name in TARGETS:
        target = HERE / name
        if not target.exists():
            print("[!] 건너뜀 (파일 없음): %s" % name)
            continue
        inject(target, payload)
    print("[v] 완료 · 수록 %d건" % len(data["items"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
