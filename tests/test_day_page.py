from conftest import page

J = "/awintrades/journal/"
DEC16 = J + "2026/12/16/wedge-bottom-at-support-bull-spike-high-2-at-the-ema/"
DEC17 = J + "2026/12/17/breakout-above-resistance-high-2-held-to-target/"
DEC18 = J + "2026/12/18/breakout-above-yesterdays-high-high-2-at-the-ema/"
NOV13 = J + "2026/11/13/bear-breakout-low-2-at-the-ema/"
SECOND = J + "2026/12/17/zz-second-entry/"
NOCHART = J + "2026/12/11/no-chart-day/"
IMG = "/awintrades/assets/journal/2026-12-17.png"


def text(el):
    return " ".join(el.get_text(" ", strip=True).split())


def day(doc, d):
    return doc.select_one(f'.jr-day[data-day="{d}"]')


def test_title_row(site):
    doc = page(site, DEC17)
    assert text(doc.select_one(".jr-num")) == "17"
    assert text(doc.h1) == "Breakout above resistance, High 2, held to target"
    meta = doc.select_one(".jr-meta")
    assert text(meta) == "Thursday, December 17, 2026 · MES Futures · H2"
    assert meta.find_previous("h1") is not None
    g = text(doc.select_one(".jr-grade"))
    assert "Process grade" in g and "A" in g


def test_chart_and_text(site):
    doc = page(site, DEC17)
    img = doc.select_one(f'.jr-chart img[src$="{IMG}"]')
    assert img and img.find_parent("a")["href"] == IMG
    cap = doc.select_one(".jr-chart figcaption")
    assert "Dec 17 session." in text(cap)
    assert cap.find("a", string="Open the full chart")["href"] == IMG
    assert [text(h) for h in doc.select(".jr-text h2")] == ["What happened", "Review"]
    assert not doc.select(".jr-text h3")
    assert not doc.select_one(".jr-text img")


def test_link_preview(site):
    doc = page(site, DEC17)
    og = lambda p: doc.select_one(f'meta[property="og:{p}"]')["content"]
    assert og("image") == "https://awizzlebased.github.io/awintrades/assets/journal/2026-12-17.png"
    own = "https://awizzlebased.github.io" + DEC17
    assert og("url") == own
    assert doc.select_one('link[rel="canonical"]')["href"] == own
    assert og("description") == "Strong context made me want to swing. With 1 contract, the plan is the target."


def test_takeaway(site):
    t = text(page(site, DEC17).select_one(".jr-take"))
    assert "Takeaway for tomorrow" in t
    assert "Strong context made me want to swing. With 1 contract, the plan is the target." in t
    assert "— Awin" in t


def test_week_full(site):
    doc = page(site, DEC17)
    days = doc.select(".jr-week .jr-day")
    assert [d["data-day"] for d in days] == [f"2026-12-{n}" for n in range(14, 19)]
    cur = day(doc, "2026-12-17")
    assert "is-current" in cur["class"] and "this page" in text(cur)
    assert day(doc, "2026-12-16").name == "a" and day(doc, "2026-12-16")["href"] == DEC16
    assert day(doc, "2026-12-18").name == "a" and day(doc, "2026-12-18")["href"] == DEC18
    for d in days:
        if d is not cur:
            assert d.name == "a" and d["href"].startswith(J + "2026/12/" + d["data-day"][-2:] + "/")


def test_week_gaps(site):
    doc = page(site, NOV13)
    empty = day(doc, "2026-11-09")
    assert "is-empty" in empty["class"] and "No entry" in text(empty) and empty.name != "a"
    sat = day(doc, "2026-11-12")
    assert "is-sat" in sat["class"] and "Sat out" in text(sat) and "A+" in text(sat)


def test_week_future(site_without_dec18):
    fut = day(page(site_without_dec18, DEC17), "2026-12-18")
    assert "is-future" in fut["class"] and "Not written yet" in text(fut) and fut.name != "a"


def test_pager(site):
    cards = page(site, DEC17).select(".jr-pager .jr-card")
    prev, month, nxt = cards
    assert prev["href"] == DEC16 and "Wed 16" in text(prev) and "A" in text(prev)
    assert month["href"] == J + "#2026-12" and "See all of December" in text(month)
    assert nxt["href"] == DEC18 and "Fri 18" in text(nxt)


def test_pager_newest(site):
    nxt = page(site, DEC18).select(".jr-pager .jr-card")[-1]
    assert "is-future" in nxt["class"] and nxt.name != "a" and "Not written yet" in text(nxt)


def test_no_chart_no_figure(site_with_extra_posts):
    doc = page(site_with_extra_posts, NOCHART)
    assert not doc.select_one(".jr-chart")
    assert "Quiet day." in text(doc.select_one(".jr-text"))


def test_double_day(site_with_extra_posts):
    assert day(page(site_with_extra_posts, DEC16), "2026-12-17")["href"] == DEC17
    nxt = page(site_with_extra_posts, DEC17).select(".jr-pager .jr-card")[-1]
    assert nxt["href"] == SECOND and "Second entry" in text(nxt)


def test_optional_fields(site_with_extra_posts):
    doc = page(site_with_extra_posts, SECOND)
    assert text(doc.select_one(".jr-meta")) == "Thursday, December 17, 2026 · ES Futures"
    assert not doc.select_one(".jr-take")


def test_chart_beside_writeup(site):
    read = page(site, DEC17).select_one(".jr-read")
    assert read and "has-chart" in read["class"]
    assert [c["class"][0] for c in read.find_all(recursive=False)] == ["jr-chart", "jr-side"]
    side = read.select_one(".jr-side")
    assert side.select_one(".jr-text") and side.select_one(".jr-take")


def test_no_chart_single_column(site_with_extra_posts):
    read = page(site_with_extra_posts, NOCHART).select_one(".jr-read")
    assert "has-chart" not in read["class"]
