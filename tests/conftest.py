"""Build a copy of the site with Jekyll and hand the built folder to tests."""
import shutil
import subprocess
from pathlib import Path

import pytest
from bs4 import BeautifulSoup

REPO = Path(__file__).resolve().parent.parent
SKIP = {".git", "_site", ".jekyll-cache", ".superpowers"}

SECOND_ENTRY = """---
title: Second entry
status: traded
grade: B
---
[![Chart]({{ site.baseurl }}/assets/journal/2026-12-17.png)]({{ site.baseurl }}/assets/journal/2026-12-17.png)

A second write-up on the same day.
"""

NO_CHART_DAY = """---
title: No chart day
status: traded
grade: A
---
Quiet day.
"""


def build_site(dest: Path, drop=(), add=None) -> Path:
    """Copy the repo, drop/add posts, build it, and return the built site root."""
    src = dest / "src"
    shutil.copytree(REPO, src, ignore=lambda d, names: [n for n in names if Path(d) == REPO and n in SKIP])
    for name in drop:
        (src / "_posts" / name).unlink()
    for rel, text in (add or {}).items():
        (src / rel).write_text(text)
    out = dest / "awintrades"
    subprocess.run(["jekyll", "build", "-s", str(src), "-d", str(out), "--quiet"], check=True)
    return out


@pytest.fixture(scope="session")
def site(tmp_path_factory):
    return build_site(tmp_path_factory.mktemp("site"))


@pytest.fixture(scope="session")
def site_without_dec18(tmp_path_factory):
    return build_site(
        tmp_path_factory.mktemp("no18"),
        drop=("2026-12-18-breakout-above-yesterdays-high-high-2-at-the-ema.md",),
    )


@pytest.fixture(scope="session")
def site_with_extra_posts(tmp_path_factory):
    return build_site(
        tmp_path_factory.mktemp("extra"),
        add={
            "_posts/2026-12-17-zz-second-entry.md": SECOND_ENTRY,
            "_posts/2026-12-11-no-chart-day.md": NO_CHART_DAY,
        },
    )


def page(root: Path, url: str) -> BeautifulSoup:
    """Parse the built page for a site URL such as /awintrades/journal/."""
    rel = url.removeprefix("/awintrades/").strip("/")
    return BeautifulSoup((root / rel / "index.html").read_text(), "html.parser")
