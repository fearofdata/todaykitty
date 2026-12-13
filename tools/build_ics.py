#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""헬로키티 발매·팝업 일정 캘린더(kitty-releases.ics)를 만든다.

원칙
- data.json·archive.json 에서 날짜를 확인한 일정만 넣는다(추정 날짜 금지).
- RFC 5545: 줄바꿈은 CRLF, 한 줄은 75옥타이트 이하로 접는다(멀티바이트 문자는 쪼개지 않는다).
- 종일 일정은 DTSTART;VALUE=DATE, 시각 일정은 TZID=Asia/Seoul.

    python3 tools/build_ics.py
"""
import json
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
OUT = HERE / "kitty-releases.ics"
DATA = HERE / "data.json"

# (uid, 날짜, 시각(HHMM 또는 None=종일), 종료일(종일이면 다음 날), 요약, 설명, 장소, 링크, 알람분)
EVENTS = [
    ("9090girl-2nd-online", "2026-12-18", "2100", "2026-12-19",
     "9090girl X 헬로키티 2차 온라인 발매 (21:00)",
     "13종 컬렉션. 온라인 스토어 21:00 오픈, 매장은 다음 날부터.",
     "9090girl 일본 온라인 스토어", "https://todaykitty.kr/#global-9090girl-kitty-2nd", 60),
    ("9090girl-2nd-store", "2026-12-19", None, "2026-12-20",
     "9090girl X 헬로키티 2차 매장 판매 시작",
     "일본 18개 매장에서 판매 시작.", "9090girl 일본 매장 18곳",
     "https://todaykitty.kr/#global-9090girl-kitty-2nd", 0),
    ("seven-diary-2nd", "2026-12-23", None, "2026-12-24",
     "세븐일레븐 헬로키티 다이어리 2차 재입고",
     "9,900원 만년형 다이어리. 1차 6만 개 완판, 공식 인스타그램 12.11 재입고 공지. 앱 재고찾기로 점포 확인.",
     "전국 세븐일레븐", "https://todaykitty.kr/#seven-diary", 0),
    ("puroland-xmas-end", "2026-12-25", None, "2026-12-26",
     "산리오 퓨로랜드 크리스마스 일루미네이션 마지막 날",
     "12월 25일까지 크리스마스 일루미네이션. 입장권은 클룩에서 판매.",
     "도쿄 산리오 퓨로랜드", "https://todaykitty.kr/#klook-puroland-ticket", 0),
    ("sanrio-question-shop-end", "2026-12-27", None, "2026-12-28",
     "산리오캐릭터즈 물음표 상점 용산 마지막 날",
     "용산 아이파크몰 6층 리빙파크. 럭키백 59,000원.",
     "서울 용산 아이파크몰 6층", "https://todaykitty.kr/#popup-sanrio-question-shop", 0),
    ("verish-seongsu-end", "2026-12-31", None, "2027-01-01",
     "베리시 X 헬로키티 성수 팝업 마지막 날",
     "속옷·라운지웨어 20종, 11:00~22:00, 예약 없이 현장 방문.",
     "서울 성동구 연무장길 36 서연무장 1·2층", "https://todaykitty.kr/#popup-verish-hello-kitty", 0),
    ("starbucks-kitty-end", "2026-12-31", None, "2027-01-01",
     "스타벅스 X 헬로키티 프로모션 마지막 날",
     "굿즈 22종 프로모션 종료. 리유저블컵 증정은 이미 종료.",
     "전국 스타벅스", "https://todaykitty.kr/#sb-dante-tumbler", 0),
]


def esc(t):
    return (t.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n"))


def fold(line):
    """UTF-8 75옥타이트 이하로 접는다(바이트 경계에서 멀티바이트 문자를 자르지 않는다)."""
    out, cur, cur_len = [], "", 0
    for ch in line:
        n = len(ch.encode("utf-8"))
        if cur_len + n > 73:          # 접는 줄은 앞 공백 1바이트를 쓴다
            out.append(cur)
            cur, cur_len = " " + ch, 1 + n
        else:
            cur += ch
            cur_len += n
    out.append(cur)
    return "\r\n".join(out)


def ymd(s):
    d = date.fromisoformat(s)
    return "%04d%02d%02d" % (d.year, d.month, d.day)


def main():
    rows = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//todaykitty.kr//Hello Kitty Releases 2026//KO",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "X-WR-CALNAME:오늘의키티 발매 캘린더",
        "X-WR-CALDESC:헬로키티 발매·팝업 종료 일정. todaykitty.kr 확인 기준.",
        "X-WR-TIMEZONE:Asia/Seoul",
        "REFRESH-INTERVAL;VALUE=DURATION:PT12H",
        "X-PUBLISHED-TTL:PT12H",
        "BEGIN:VTIMEZONE",
        "TZID:Asia/Seoul",
        "BEGIN:STANDARD",
        "DTSTART:19700101T000000",
        "TZOFFSETFROM:+0900",
        "TZOFFSETTO:+0900",
        "TZNAME:KST",
        "END:STANDARD",
        "END:VTIMEZONE",
    ]
    for uid, day, hhmm, endday, summary, desc, loc, url, alarm in EVENTS:
        rows += ["BEGIN:VEVENT",
                 "UID:%s@todaykitty.kr" % uid,
                 "DTSTAMP:20261213T030000Z"]
        if hhmm:
            rows.append("DTSTART;TZID=Asia/Seoul:%sT%s00" % (ymd(day), hhmm))
            rows.append("DTEND;TZID=Asia/Seoul:%sT%s00" % (ymd(day), "%02d%02d" % (
                (int(hhmm[:2]) + 1) % 24, int(hhmm[2:]))))
        else:
            rows.append("DTSTART;VALUE=DATE:%s" % ymd(day))
            rows.append("DTEND;VALUE=DATE:%s" % ymd(endday))
        rows += ["SUMMARY:" + esc(summary),
                 "DESCRIPTION:" + esc(desc),
                 "LOCATION:" + esc(loc),
                 "URL:" + url,
                 "TRANSP:TRANSPARENT"]
        if alarm:
            rows += ["BEGIN:VALARM",
                     "TRIGGER:-PT%dM" % alarm,
                     "ACTION:DISPLAY",
                     "DESCRIPTION:" + esc(summary[:60]),
                     "END:VALARM"]
        rows.append("END:VEVENT")
    rows.append("END:VCALENDAR")

    body = "\r\n".join(fold(r) for r in rows) + "\r\n"
    OUT.write_bytes(body.encode("utf-8"))
    print("kitty-releases.ics · 이벤트 %d개 · %d바이트" % (len(EVENTS), len(body.encode("utf-8"))))


if __name__ == "__main__":
    main()
