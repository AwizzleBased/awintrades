import importlib.util
import re
from pathlib import Path

from conftest import REPO, page

spec = importlib.util.spec_from_file_location("post_to_discord", REPO / ".github/scripts/post_to_discord.py")
ptd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ptd)


def test_entry_url():
    assert ptd.entry_url("_posts/2026-12-17-breakout-above-resistance-high-2-held-to-target.md") == (
        "https://awizzlebased.github.io/awintrades/journal/2026/12/17/breakout-above-resistance-high-2-held-to-target/"
    )


def test_url_matches_site(site):
    for f in sorted((REPO / "_posts").glob("*.md")):
        rel = ptd.entry_url(str(f)).removeprefix(ptd.SITE + "/")
        assert (site / rel / "index.html").exists(), f.name


def test_homepage_links(site):
    home = page(site, "/awintrades/")
    hrefs = [a["href"] for a in home.select(".hm-excerpt a, .hm-study a, .hm-cards a") if "/journal/20" in a["href"] and "/assets/" not in a["href"]]
    assert len(hrefs) >= 3
    for h in hrefs:
        assert re.match(r"/awintrades/journal/\d{4}/", h) and "#" not in h, h
