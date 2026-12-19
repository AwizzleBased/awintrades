import json
import socket
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent


@pytest.fixture(scope="module")
def base(site):
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    srv = subprocess.Popen(
        ["python3", "-m", "http.server", str(port), "--bind", "127.0.0.1", "-d", str(site.parent)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    import time
    for _ in range(50):
        try:
            socket.create_connection(("127.0.0.1", port), timeout=0.2).close()
            break
        except OSError:
            time.sleep(0.1)
    yield f"http://127.0.0.1:{port}"
    srv.terminate()


def test_month_page_script(base):
    r = subprocess.run(["node", str(HERE / "browser_check.mjs"), base], capture_output=True, text=True, check=True)
    out = json.loads(r.stdout)
    assert out["forward"]["url"] == "/awintrades/journal/2026/12/17/breakout-above-resistance-high-2-held-to-target/"
    assert out["gap"]["url"] == "/awintrades/journal/"
    assert out["gap"]["visible"] == ["2026-11"]
    assert out["plain"]["visible"] == ["2026-12"]
    assert out["month"]["visible"] == ["2026-11"]
    r = out["reading"]
    assert r["chartOnScreen"] and r["chartLeftOfText"] and r["chartWidth"] >= 680, r
    assert out["errors"] == []
    assert set(out["overflow"]) == {"day", "month", "home", "how", "about", "learn", "community"}
    assert not any(out["overflow"].values()), out["overflow"]
    for name in ("home", "about"):
        assert out["wide"][name]["column"] >= 1300, out["wide"]
        assert out["wide"][name]["widestParagraph"] <= 900, out["wide"]
    assert not any(out["drawn"].values()), out["drawn"]
    z = out["zoom"]
    assert z["open"] and z["first"].endswith("/assets/setups/fl2-1.png") and z["next"].endswith("/assets/setups/fl2-2.png"), z
