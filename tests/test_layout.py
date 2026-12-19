def test_docs_and_tests_not_published(site):
    assert not (site / "docs").exists()
    assert not (site / "tests").exists()

from conftest import page

DISCLAIMER = (
    "Educational content only. Not financial advice. Futures trading involves "
    "substantial risk of loss and is not suitable for everyone."
)
DEC17 = "/awintrades/journal/2026/12/17/breakout-above-resistance-high-2-held-to-target/"


def test_journal_shell(site):
    doc = page(site, DEC17)
    head = doc.head
    assert any("Bricolage+Grotesque" in l.get("href", "") for l in head.find_all("link"))
    assert head.select_one('link[href$="/awintrades/assets/journal.css"]')
    nav = doc.select_one("header.jr-head nav")
    names = [a.get_text(strip=True) for a in nav.select(".jr-links a")]
    assert names == ["Journal", "Learn", "How I Trade", "Community", "About"]
    join = nav.find("a", string="Join Discord")
    assert join and join["href"] == "https://discord.gg/bBXFQ883wz"
    assert nav.select_one(".jr-links a").get("aria-current") == "page"
    assert DISCLAIMER in doc.select_one("footer.jr-foot").get_text(" ", strip=True)
    assert not doc.select_one('meta[http-equiv="refresh"]')


def test_dark_site_has_no_dashboard(site):
    html = (site / "index.html").read_text()
    for word in ("calGrid", "entryPanel", "openDay", "journal dashboard"):
        assert word not in html, word
