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


NAV = {None: "home", "How I Trade": "how", "About": "about", "Learn": "learn", "Community": "community"}


@pytest.mark.parametrize("url,current", PAGES.items())
def test_every_page_uses_architecture_shell(site, url, current):
    doc = page(site, url)
    assert "ar" in doc.body["class"]
    assert doc.head.select_one('link[href$="/awintrades/assets/arch.css"]')
    assert doc.head.select_one(f'link[href$="/awintrades/assets/arch/{NAV[current]}.css"]')
    assert not doc.head.select_one('link[href$="/assets/journal.css"]')
    names = [a.get_text(strip=True) for a in doc.select(".ar-links a:not(.ar-links-join)")]
    assert names == ["Journal", "Learn", "How I Trade", "Community", "About"]
    cur = [a.get_text(strip=True) for a in doc.select(".ar-links a[aria-current]")]
    assert cur == ([current] if current else [])
    join = doc.select_one("a.ar-join")
    assert join["href"] == "https://discord.gg/bBXFQ883wz"
    assert DISCLAIMER in doc.select_one("footer.ar-foot").get_text(" ", strip=True)
    assert len(doc.select("h1")) == 1
    assert not doc.select(".eyebrow, h1 em, h2 em")
    assert len(doc.select('meta[name="theme-color"]')) == 1
    assert doc.select_one('script[src$="/awintrades/assets/arch.js"]')


def test_no_dark_layout_left(site):
    html = (site / "index.html").read_text()
    assert "tradingview" not in html.lower()
    assert "heroChart" not in html


def test_home_leads_with_latest_entry(site):
    doc = page(site, "/awintrades/")
    assert doc.h1.get_text(strip=True) == "A trading journal, kept in public."
    latest = doc.select_one("section.st-latest")
    assert "Friday, December 18" in latest.select_one(".st-lhead").get_text(" ", strip=True)
    assert latest.select_one(".jr-num").get_text(strip=True) == "18"
    assert "Breakout above yesterday" in latest.select_one("h2").get_text()
    assert latest.select_one(".jr-grade .v").get_text(strip=True) == "A−"
    img = latest.select_one(".st-split figure img")
    assert img["src"].startswith("/awintrades/assets/journal/")
    btn = latest.select_one("a.st-btn")
    assert btn["href"].startswith(DEC18) and "Dec 18" in btn.get_text()
    assert latest.select_one(".jr-take .q").get_text(strip=True)
    cur = latest.select_one(".jr-week .is-current")
    assert cur["data-day"] == "2026-12-18" and "latest" in cur.get_text()
    assert cur.name == "a" and cur["href"].startswith(DEC18)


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
    assert "No chart day" in latest.select_one("h2").get_text()
    assert "no-chart" in latest.select_one(".st-split")["class"]
    assert not latest.select(".st-split figure")
    assert latest.select_one("a.st-btn")["href"].endswith("/zz-no-chart-day/")


def test_how_keeps_every_setup(site):
    doc = page(site, "/awintrades/how-i-trade/")
    assert doc.h1.get_text(strip=True) == "How I trade"
    assert len(doc.select(".hw-loop li")) == 4
    assert len(doc.select(".hw-rules li")) == 5
    for k in ("h2", "fl2", "l2", "fh2"):
        sec = doc.select_one(f"section.hw-play#{k}")
        assert sec, k
        assert len(sec.select(".shots figure img")) == 4, k
        assert sec.select(".hw-steps li"), k
        assert sec.find(string=re.compile("Why I take it")), k
        assert sec.select_one("svg[role=img]"), k
    grid = [a["href"] for a in doc.select(".hw-mx .hw-fc-front")]
    # each card's back is filled with its section by the script; without it the sections stay in the page
    assert [b["data-for"] for b in doc.select(".hw-mx .hw-fc-body")] == [g[1:] for g in grid]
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


def test_home_grade_graph_uses_every_post(site):
    doc = page(site, "/awintrades/")
    posts = sorted((site.parent / "src" / "_posts").glob("*.md")) if (site.parent / "src").exists() else []
    pts = doc.select(".hm-graph .hm-pts .hm-pt")
    cards = doc.select(".hm-cards .hm-card")
    assert len(pts) == len(cards) >= 27
    if posts:
        assert len(pts) == len(posts)
    text = doc.select_one(".hm-graph").find_parent("section").get_text(" ", strip=True)
    assert "says nothing about profit" in text
    sat = [p for p in pts if "sat out" in p.get("aria-label", "").lower()]
    assert len(sat) == 7
