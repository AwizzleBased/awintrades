import re

import pytest

from conftest import page

PAGES = {
    "/awintrades/": None,
    "/awintrades/how-i-trade/": "How I Trade",
    "/awintrades/about/": "About",
    "/awintrades/learn/": "Learn",
    "/awintrades/community/": "Community",
}
DISCLAIMER = (
    "Educational content only. Not financial advice. Futures trading involves "
    "substantial risk of loss and is not suitable for everyone."
)
DEC18 = "/awintrades/journal/2026/12/18/"


@pytest.mark.parametrize("url,current", PAGES.items())
def test_every_page_uses_light_shell(site, url, current):
    doc = page(site, url)
    assert "jr" in doc.body["class"]
    assert doc.head.select_one('link[href$="/awintrades/assets/journal.css"]')
    assert doc.head.select_one('link[href$="/awintrades/assets/site.css"]')
    cur = [a.get_text(strip=True) for a in doc.select(".jr-links a[aria-current]")]
    assert cur == ([current] if current else [])
    assert DISCLAIMER in doc.select_one("footer.jr-foot").get_text(" ", strip=True)
    assert len(doc.select("h1")) == 1
    assert not doc.select(".eyebrow, h1 em, h2 em")
    assert len(doc.select('meta[name="theme-color"]')) == 1


def test_no_dark_layout_left(site):
    html = (site / "index.html").read_text()
    assert "tradingview" not in html.lower()
    assert "heroChart" not in html


def test_home_leads_with_latest_entry(site):
    doc = page(site, "/awintrades/")
    latest = doc.select_one("section.st-latest")
    assert latest.h1 and "Breakout above yesterday" in latest.h1.get_text()
    assert "Dec 18" in latest.select_one(".st-lhead").get_text(" ", strip=True)
    assert latest.select_one(".jr-grade .v").get_text(strip=True) == "A−"
    img = latest.select_one(".st-split figure img")
    assert img["src"].startswith("/awintrades/assets/journal/")
    btn = latest.select_one("a.st-btn")
    assert btn["href"].startswith(DEC18) and "Dec 18" in btn.get_text()
    assert latest.select_one(".jr-take .q").get_text(strip=True)


def test_home_about_comes_after_entries(site):
    doc = page(site, "/awintrades/")
    about = doc.select_one("section.st-about")
    assert about.h2.get_text(strip=True) == "A trading journal, kept in public."
    assert about.select_one("svg[role=img]")
    order = [s["class"][0] for s in doc.select("main > section")]
    assert order[:3] == ["st-latest", "st-recent", "st-about"]


def test_home_recent_entries(site):
    rec = page(site, "/awintrades/").select_one("section.st-recent")
    cards = rec.select(".st-cards > li > a")
    assert [a["href"].split("/journal/")[1][:10] for a in cards] == ["2026/12/17", "2026/12/16", "2026/12/15"]
    assert all(a.select_one("img")["src"].startswith("/awintrades/assets/journal/") for a in cards)
    rows = rec.select(".st-idx tbody tr")
    assert len(rows) == 9 and "Dec 14" in rows[0].get_text(" ", strip=True)
    assert rows[0].select_one(".pv img")["src"] == "/awintrades/assets/journal/2026-12-14.png"
    assert len(rec.select("details.st-mdd li")) == 9
    months = rec.select(".st-arch a")
    assert [a["href"] for a in months] == ["/awintrades/journal/#2026-12", "/awintrades/journal/#2026-11"]
    assert "13 entries" in months[0].get_text() and "14 entries" in months[1].get_text()


def test_home_record(site):
    rec = page(site, "/awintrades/").select_one("section.st-record")
    pts = rec.select("a.pt")
    assert len(pts) == 27
    assert len(rec.select("a.pt.sat")) == 7
    assert "last" in pts[-1]["class"] and "Dec 18" in pts[-1]["aria-label"]
    assert pts[0]["href"].startswith("/awintrades/journal/2026/11/10/")
    cap = rec.get_text(" ", strip=True)
    assert "27 entries" in cap and "7 of those days" in cap


def test_home_setups_and_community(site):
    doc = page(site, "/awintrades/")
    cards = doc.select(".st-setups a")
    assert [a["href"] for a in cards] == [
        f"/awintrades/how-i-trade/#{k}" for k in ("h2", "fl2", "l2", "fh2")
    ]
    join = doc.select_one(".st-comm a.st-btn")
    assert join["href"] == "https://discord.gg/bBXFQ883wz"


def test_home_without_chart(tmp_path):
    from conftest import NO_CHART_DAY, build_site
    root = build_site(tmp_path, add={"_posts/2026-12-18-zz-no-chart-day.md": NO_CHART_DAY})
    latest = page(root, "/awintrades/").select_one("section.st-latest")
    assert "No chart day" in latest.h1.get_text()
    assert "no-chart" in latest.select_one(".st-split")["class"]
    assert not latest.select(".st-split figure")
    assert latest.select_one("a.st-btn")["href"].endswith("/zz-no-chart-day/")


def test_how_keeps_every_setup(site):
    doc = page(site, "/awintrades/how-i-trade/")
    assert doc.h1.get_text(strip=True) == "How I trade"
    assert len(doc.select(".st-loop li")) == 4
    assert len(doc.select(".st-rules li")) == 5
    for k in ("h2", "fl2", "l2", "fh2"):
        sec = doc.select_one(f"section.st-play#{k}")
        assert sec, k
        assert len(sec.select(".shots figure img")) == 4, k
        assert sec.select(".st-steps li"), k
        assert sec.find(string=re.compile("Why I take it")), k
        assert sec.select_one("svg[role=img]"), k
    grid = [a["href"] for a in doc.select(".st-grid4 a")]
    assert grid == ["#h2", "#fl2", "#l2", "#fh2"]
    assert doc.select_one("dialog#zoom")
    assert "Al Brooks" in doc.get_text()


@pytest.mark.parametrize("url,words", [
    ("/awintrades/about/", ["Freedom comes with a price", "The morning I'm building", "Find consistency"]),
    ("/awintrades/learn/", ["Three questions before every trade", "The BPA Project"]),
    ("/awintrades/community/", ["The ES plan, posted by 7:15 AM PT", "Join the free Discord"]),
])
def test_words_kept(site, url, words):
    text = page(site, url).get_text(" ", strip=True)
    for w in words:
        assert w in text, w
