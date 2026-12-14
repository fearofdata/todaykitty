#!/usr/bin/env python3
"""`assets/js/chemi.js` 의 CHEMI-DATA 블록을 tools/chemi_data.json 에서 채운다.

양력·음력 변환표와 12절 입절 시각(KST)을 브라우저가 바로 읽는 짧은 문자열로 압축한다.

  tools/chemi_data.json   원본 표 (lunar-javascript 1.6.12 → 1919~2030, KST 보정)
  assets/js/chemi.js      CHEMI-DATA:START ~ END 사이를 생성물로 교체

    python3 tools/build_chemi.py          # 반영
    python3 tools/build_chemi.py --check  # 반영 없이 검증만
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SRC = HERE / "tools" / "chemi_data.json"
TARGET = HERE / "assets" / "js" / "chemi.js"
DATA = HERE / "data.json"
ITEMS_OUT = HERE / "assets" / "data" / "chemi-items.json"
START = "/* ==== CHEMI-DATA:START (tools/build_chemi.py 생성) ==== */"
END = "/* ==== CHEMI-DATA:END ==== */"
TERM_CHARS = 3  # 절기 간격 base36 자릿수 (최대 46,655분 = 32.4일)
# chemi.html 이 쓰는 필드만 담는다 (data.json 전체는 700KB라 페이지에서 읽기엔 너무 크다)
ITEM_FIELDS = ("id", "title", "price", "image", "store", "category", "tags", "date")


def b36(v, width):
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    out = ""
    v = int(v)
    while v:
        out = digits[v % 36] + out
        v //= 36
    out = out.rjust(width, "0")
    if len(out) > width:
        sys.exit("base36 자릿수 초과: %d → %s" % (v, out))
    return out


def pack_terms(raw):
    y0 = raw["term_y0"]
    years = sorted(int(y) for y in raw["terms"])
    y1 = years[-1]
    pack = []
    for y in range(y0, y1 + 1):
        rows = raw["terms"][str(y)]
        mins = []
        for row in rows:
            day, tm = row.split(" ")
            mo, dd = [int(x) for x in day.split("-")[1:]]
            hh, mi = [int(x) for x in tm.split(":")]
            # 1월 1일 0시부터의 분 (윤년 포함)
            doy = _doy(y, mo, dd)
            mins.append(doy * 1440 + hh * 60 + mi)
        if len(mins) != 12:
            sys.exit("%d년 12절이 아님: %d" % (y, len(mins)))
        pack.append(b36(mins[0], 4))
        for i in range(1, 12):
            d = mins[i] - mins[i - 1]
            if not (0 < d < 36 ** TERM_CHARS):
                sys.exit("%d년 %d번째 절기 간격이 범위를 벗어남: %d분" % (y, i, d))
            pack.append(b36(d, TERM_CHARS))
    return y0, "".join(pack), y1


def _doy(y, m, d):
    import datetime
    return (datetime.date(y, m, d) - datetime.date(y, 1, 1)).days


def payload():
    raw = json.loads(SRC.read_text(encoding="utf-8"))
    y0, pack, y1 = pack_terms(raw)
    lunar = raw["lunar"]
    assert len(lunar) == len(raw["lny"]), "음력 표 길이 불일치"
    data = {
        "lunarY0": raw["lunar_y0"],
        "lny0": raw["lny"][0],
        "lunar": lunar,
        "termY0": y0,
        "termPack": pack,
    }
    head = (
        '  /* 원본: %s\n'
        "     검증: %s\n"
        "     범위: 음력 %d~%d · 절기 %d~%d (%d자) */\n"
        % (raw.get("source", ""), raw.get("checked", ""),
           raw["lunar_y0"], raw["lunar_y0"] + len(lunar) - 1, y0, y1, len(pack))
    )
    return head + "  var DATA = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";"


def items_payload():
    """케미 페이지 럭키템 후보만 추린 작은 파일 — 제휴 직링크와 사진이 있는 판매 중 상품."""
    data = json.loads(DATA.read_text(encoding="utf-8"))
    out = []
    for it in data["items"]:
        aff = {k: v for k, v in (it.get("affiliate_links") or {}).items() if v}
        if not aff or not it.get("image"):
            continue
        if it.get("expired") is True:
            continue
        row = {k: it.get(k) for k in ITEM_FIELDS if it.get(k) not in (None, "", [], {})}
        dday = it.get("dday") or {}
        short = {k: dday.get(k) for k in ("type", "to") if dday.get(k)}
        if short:
            row["dday"] = short
        row["affiliate_links"] = aff
        out.append(row)
    body = {"updated": data.get("updated"), "items": out}
    return json.dumps(body, ensure_ascii=False, separators=(",", ":")), len(out)


def main():
    check = "--check" in sys.argv
    body = payload()
    js = TARGET.read_text(encoding="utf-8")
    a = js.find(START)
    b = js.find(END)
    if a < 0 or b < 0:
        sys.exit("chemi.js 에 CHEMI-DATA 마커가 없습니다")
    new = js[:a] + START + "\n" + body + "\n  " + js[b:]
    items_body, n = items_payload()
    old_items = ITEMS_OUT.read_text(encoding="utf-8") if ITEMS_OUT.exists() else ""
    changed = (new != js) or (items_body != old_items)
    if not changed:
        print("변경 없음 — 데이터 블록과 럭키템 후보(%d종)가 이미 최신입니다" % n)
        return
    if check:
        print("확인(미반영) — 생성물이 다릅니다")
        return
    if new != js:
        TARGET.write_text(new, encoding="utf-8")
    ITEMS_OUT.parent.mkdir(parents=True, exist_ok=True)
    ITEMS_OUT.write_text(items_body, encoding="utf-8")
    print("chemi.js 데이터 블록 %d자 · 럭키템 후보 %d종 (%d자) 반영" % (len(body), n, len(items_body)))


if __name__ == "__main__":
    main()
