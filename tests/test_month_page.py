import json

from conftest import page

J = "/awintrades/journal/"
DEC17 = J + "2026/12/17/breakout-above-resistance-high-2-held-to-target/"


def text(el):
    return " ".join(el.get_text(" ", strip=True).split())


def month(site, m):
    return page(site, J).select_one(f'section.jr-month[data-month="{m}"]')


def cell(sec, d):
    return sec.select_one(f'.jr-cell[data-day="{d}"]')


def test_month_sections(site):
    secs = page(site, J).select("section.jr-month")
    assert [s["data-month"] for s in secs] == ["2026-12", "2026-11"]
    assert [s["id"] for s in secs] == ["m-2026-12", "m-2026-11"]


def test_december(site):
    sec = month(site, "2026-12")
    assert text(sec.h1) == "December 2026"
    assert "13 sessions written, 1 sat out. Grades on process, not P&L." in text(sec)
    cells = sec.select(".jr-grid .jr-cell")
    assert len(cells) == 25
    assert len([c for c in cells if c.has_attr("data-day")]) == 23
    assert "is-out" in cells[0]["class"] and text(cells[0]) == "30"
    sat = cell(sec, "2026-12-02")
    assert "is-sat" in sat["class"] and "A+" in text(sat)
    assert "is-empty" in cell(sec, "2026-12-11")["class"]
    c17 = cell(sec, "2026-12-17")
    assert c17.name == "a" and c17["href"] == DEC17
    rows = sec.select(".jr-list li")
    assert len(rows) == 13 and "Dec 18" in text(rows[0])


def test_november(site):
    sec = month(site, "2026-11")
    assert "14 sessions written, 6 sat out. Grades on process, not P&L." in text(sec)
    assert "is-empty" in cell(sec, "2026-11-26")["class"]


def test_month_nav(site):
    sec = month(site, "2026-12")
    hrefs = [a["href"] for a in sec.select(".jr-step a")]
    assert hrefs == ["#2026-11"]
    assert [a["href"] for a in month(site, "2026-11").select(".jr-step a")] == ["#2026-12"]


def test_day_index(site):
    days = json.loads(page(site, J).select_one("script#jr-days").string)
    assert len(days) == 27
    assert ["2026-12-17", DEC17] in days
    assert days == sorted(days)
