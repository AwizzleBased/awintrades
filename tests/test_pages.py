import re

import pytest
import yaml

from conftest import REPO, page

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


def _norm(t):
    return " ".join(t.replace("\u2019", "'").replace("\u2018", "'").split())


def _entry_text(site, entry):
    y, m, d, slug = entry[:4], entry[5:7], entry[8:10], entry[11:]
    return _norm(page(site, f"/awintrades/journal/{y}/{m}/{d}/{slug}/").select_one("article").get_text(" ", strip=True))


def test_home_arrival(site):
    doc = page(site, "/awintrades/")
    assert doc.h1.get_text(strip=True) == "A trading journal, kept in public."
    tb = doc.select_one("section.hm-arrive dl.hm-tb").get_text(" ", strip=True)
    for w in ("Awin", "California", "ES futures", "5-minute", "Public trading journal", "27 sessions since Nov 10, 2026"):
        assert w in tb, w
    hero = doc.select_one("section.hm-arrive")
    # a real chart from the newest entry, never a drawn or invented one
    assert not hero.select("svg")
    fig = hero.select_one("figure.hm-latest")
    assert fig.img["src"] == "/awintrades/assets/journal/2026-12-18.png"
    assert fig.img["alt"].startswith("My chart for the day")
    cap = fig.figcaption
    assert "Latest entry · Fri, Dec 18, 2026" in cap.get_text(" ", strip=True)
    link = cap.select_one("a.hm-latest-t")
    assert link["href"] == "/awintrades/journal/2026/12/18/breakout-above-yesterdays-high-high-2-at-the-ema/"
    assert link.get_text(strip=True) == "Breakout above yesterday's high, High 2 at the EMA"
    assert doc.select_one('section.hm-meet a[href="/awintrades/about/"]')


def test_home_quotes_are_awins_own_words(site):
    data = yaml.safe_load((REPO / "_data/home.yml").read_text())
    doc = page(site, "/awintrades/")
    ex = data["excerpt"]
    assert _norm(ex["quote"]) in _entry_text(site, ex["entry"])
    assert _norm(ex["quote"]) in _norm(doc.select_one(".hm-excerpt blockquote").get_text())
    st = data["study"]
    text = _entry_text(site, st["entry"])
    assert _norm(st["insight"]) in text
    for m in st["marks"]:
        assert _norm(m["quote"]) in text, m["n"]
    about = _norm(page(site, "/awintrades/about/").get_text(" ", strip=True))
    assert _norm(data["closing"]) in about


def test_home_trade_study(site):
    doc = page(site, "/awintrades/")
    st = doc.select_one("section.hm-study")
    assert "The Low 2 I Skipped and the One I Took" in st.select_one("h2").get_text()
    assert st.select_one(".hm-crop img")["src"] == "/awintrades/assets/journal/2026-12-14.png"
    marks = st.select("a.hm-mk")
    assert [a["href"] for a in marks] == ["#hm-note-1", "#hm-note-2", "#hm-note-3"]
    for a in marks:
        assert st.select_one(a["href"]), a["href"]
        assert a.get("aria-label")
    btn = st.select_one("a.ar-btn")
    assert btn["href"] == "/awintrades/journal/2026/12/14/the-low-2-i-skipped-and-the-one-i-took/"
    assert "Process grade" in st.get_text() and "A−" in st.select_one(".hm-st-meta").get_text()


def test_home_archive_month(site):
    doc = page(site, "/awintrades/")
    month = doc.select_one("section.hm-archive aside.hm-month")
    text = month.get_text(" ", strip=True)
    assert "December 2026" in text and "13 sessions written, 1 sat out." in text
    assert "Lowest grade this month · Dec 4 · D" in text
    links = [a["href"] for a in month.select("a")]
    assert "/awintrades/journal/#2026-12" in links and "/awintrades/journal/" in links


def test_home_setups_and_community(site):
    doc = page(site, "/awintrades/")
    cards = doc.select(".hm-qs a")
    assert [a["href"] for a in cards] == [
        f"/awintrades/how-i-trade/#{k}" for k in ("h2", "fl2", "l2", "fh2")
    ]
    atlas = doc.select_one(".hm-atlas-sec")
    assert "Drawings of each pattern, not real sessions." in atlas.get_text()
    # the drawings show the pattern only: no entry arrows, entry lines or leg labels
    for sk in atlas.select("svg.hm-sk"):
        assert not sk.select("text, .hm-sig, .hm-entry"), sk
    join = doc.select_one(".hm-close a.st-btn")
    assert join["href"] == "https://discord.gg/bBXFQ883wz"
    assert [a["href"] for a in doc.select("nav.hm-index a")] == [
        "/awintrades/journal/", "/awintrades/learn/", "/awintrades/how-i-trade/", "/awintrades/about/"
    ]


def test_home_hero_follows_the_newest_chart(site_without_dec18):
    fig = page(site_without_dec18, "/awintrades/").select_one("figure.hm-latest")
    assert fig.img["src"] == "/awintrades/assets/journal/2026-12-17.png"
    assert "Breakout above resistance, High 2, held to target" in fig.figcaption.get_text()


def test_learn_market_cycle_is_conceptual(site):
    data = yaml.safe_load((REPO / "_data/market_cycle.yml").read_text())
    fig = page(site, "/awintrades/learn/").select_one("figure.ln-fig")
    svg = fig.select_one("svg[role=img]")
    assert svg.title.get_text().startswith("Conceptual diagram, not a real trading session")
    assert "Conceptual diagram, not a real trading session" in fig.figcaption.get_text()
    # every bar comes from the data file, and nothing marks an entry or signal
    assert len(svg.select(".ln-up, .ln-dn")) == len(data["candles"]) == 27
    assert [t.get_text() for t in svg.select("text")] == [p["label"] for p in data["phases"]]
    assert [p["label"] for p in data["phases"]] == ["Spike", "Channel", "Trading range", "Breakout"]
    assert not svg.select(".ln-set, .ln-hx, .ln-dimg")
    for k in data["candles"]:
        assert k["h"] <= min(k["o"], k["c"]) and k["l"] >= max(k["o"], k["c"]), k


def test_home_follows_the_newest_entry(tmp_path):
    from conftest import NO_CHART_DAY, build_site
    root = build_site(tmp_path, add={"_posts/2026-12-18-zz-no-chart-day.md": NO_CHART_DAY})
    doc = page(root, "/awintrades/")
    # the newest entry has no chart: the hero keeps the newest chart and says it is from the journal
    hero = doc.select_one("figure.hm-latest")
    assert "From the journal" in hero.figcaption.get_text() and "zz-no-chart-day" not in str(hero)
    on = doc.select_one(".hm-cards .hm-card.is-on")
    assert "No chart day" in on.get_text()


def test_how_keeps_every_setup(site):
    doc = page(site, "/awintrades/how-i-trade/")
    assert doc.h1.get_text(strip=True) == "How I trade"
    # the daily loop: Prepare, Read, Execute, Review, Journal
    assert [li.b.get_text() for li in doc.select(".hw-loop li")] == ["Prepare", "Read", "Execute", "Review", "Journal"]
    rules = doc.select(".hw-rules li")
    assert [li.select_one(".hw-pn").get_text() for li in rules] == ["1", "2", "3", "4", "5"]
    # the one drawing among the rules is labelled conceptual, and carries no trade marks
    rng = doc.select_one(".hw-rules .hw-range")
    assert rng.select_one("svg")["aria-label"].startswith("Conceptual drawing, not a real session")
    assert "Conceptual drawing, not a real session" in rng.figcaption.get_text()
    assert not rng.select("text")
    for k in ("h2", "fl2", "l2", "fh2"):
        sec = doc.select_one(f"section.hw-play#{k}")
        assert sec, k
        assert len(sec.select(".shots figure img")) == 4, k
        assert sec.select(".hw-steps li"), k
        assert sec.find(string=re.compile("Why I take it")), k
        svg = sec.select_one("svg[role=img]")
        assert svg and svg["aria-label"].startswith("Drawing, not a real session"), k
        # the drawing shows the pattern only: no signal bar, H1/H2 label, entry or stop (D-008, D-020)
        assert not svg.select(".hw-mark, .hw-entry, .hw-stop, .hw-other"), k
        words = svg.get_text(" ")
        for banned in ("fails", "signal bar", "Entry", "Stop", "H1", "H2", "L1", "L2"):
            assert banned not in words and banned not in svg["aria-label"], (k, banned)
        # the written sequence stays, word for word
        assert sec.select(".hw-steps li .k")[-1].get_text() in ("5 Stop", "4 Stop"), k
    assert not doc.select(".hw-mx-dir")
    grid = [a["href"] for a in doc.select(".hw-mx .hw-fc-front")]
    # each card's back is filled with its section by the script; without it the sections stay in the page
    assert [b["data-for"] for b in doc.select(".hw-mx .hw-fc-body")] == [g[1:] for g in grid]
    assert grid == ["#h2", "#fl2", "#l2", "#fh2"]
    assert doc.select_one("dialog#zoom")
    assert "Al Brooks" in doc.get_text()
    # each open sheet carries the atlas locator, with its own setup marked
    for k in ("h2", "fl2", "l2", "fh2"):
        loc = doc.select_one(f'.hw-fc-back#fc-{k} .hw-loc')
        assert [x["href"] for x in loc.select("a")] == ["#h2", "#fl2", "#l2", "#fh2"], k
        assert loc.select_one("a[aria-current]")["href"] == f"#{k}", k


def test_how_real_trade_is_awins_own_words(site):
    data = yaml.safe_load((REPO / "_data/how.yml").read_text())["trade"]
    doc = page(site, "/awintrades/how-i-trade/")
    sec = doc.select_one("section.hw-trade")
    text = _entry_text(site, data["entry"])
    rows = sec.select(".hw-ledger div")
    for row, want in zip(rows, data["ledger"]):
        assert _norm(want["quote"]) in text, want["label"]
        assert _norm(row.dd.get_text()) == _norm(want["quote"])
    # the takeaway row is the entry's own takeaway
    assert _norm(rows[-1].dd.get_text()) in text
    assert sec.select_one(".hw-trade-crop img")["src"] == "/awintrades" + data["image"]
    assert sec.select_one("a.hw-trade-more")["href"] == "/awintrades/journal/2026/12/17/breakout-above-resistance-high-2-held-to-target/"
    assert sec.select_one(".ar-grade").get_text() == "A"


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
