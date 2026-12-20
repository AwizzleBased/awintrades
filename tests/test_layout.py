import pytest

def test_docs_and_tests_not_published(site):
    assert not (site / "docs").exists()
    assert not (site / "tests").exists()

from conftest import page

DISCLAIMER = (
    "Educational content only. Not financial advice. Futures trading involves "
    "substantial risk of loss and is not suitable for everyone."
)
J = "/awintrades/journal/"
DEC17 = J + "2026/12/17/breakout-above-resistance-high-2-held-to-target/"


@pytest.mark.parametrize("url", [J, DEC17])
def test_journal_shell(site, url):
    """The month page and every entry use the shared frame, fonts and the Quiet Discovery palette."""
    doc = page(site, url)
    head = doc.head
    assert any("Archivo" in l.get("href", "") for l in head.find_all("link"))
    assert head.select_one('link[href$="/awintrades/assets/arch.css"]')
    assert head.select_one('link[href$="/awintrades/assets/arch/journal.css"]')
    assert not head.select_one('link[href$="/assets/journal.css"]')
    assert {"ar", "is-journal", "ar-quiet"} <= set(doc.body["class"])
    assert head.select_one('meta[name="theme-color"]')["content"] == "#F7F7F5"
    nav = doc.select_one("header.ar-head nav")
    names = [a.get_text(strip=True) for a in nav.select(".ar-links a:not(.ar-links-join)")]
    assert names == ["Journal", "Learn", "How I Trade", "Community", "About"]
    assert [a.get_text(strip=True) for a in nav.select(".ar-links a[aria-current]")] == ["Journal"]
    join = nav.select_one("a.ar-join")
    assert join.get_text(strip=True) == "Join Discord" and join["href"] == "https://discord.gg/bBXFQ883wz"
    assert DISCLAIMER in doc.select_one("footer.ar-foot").get_text(" ", strip=True)
    assert doc.select_one('script[src$="/awintrades/assets/arch.js"]')
    assert not doc.select_one('meta[http-equiv="refresh"]')


@pytest.mark.parametrize("url", ["/awintrades/", J, DEC17, "/awintrades/learn/", "/awintrades/how-i-trade/", "/awintrades/community/", "/awintrades/about/"])
def test_every_page_uses_the_quiet_palette(site, url):
    """Every page carries the Quiet Discovery palette (DESIGN_BRIEF.md, D-019)."""
    doc = page(site, url)
    assert "ar-quiet" in doc.body["class"]
    assert doc.head.select_one('meta[name="theme-color"]')["content"] == "#F7F7F5"


def test_entry_sheet_names_the_day(site):
    sheet = page(site, DEC17).select_one("footer.ar-foot .ar-tb").get_text(" ", strip=True)
    assert "Journal · Dec 17, 2026" in sheet


def test_dark_site_has_no_dashboard(site):
    html = (site / "index.html").read_text()
    for word in ("calGrid", "entryPanel", "openDay", "journal dashboard"):
        assert word not in html, word
