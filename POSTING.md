# How to post a journal entry

**Easiest:** paste your notes to Claude in the "business" project and say "post this". Claude formats it and publishes it.

**Yourself (phone or computer):** on GitHub, open this repo → `_posts` folder → **Add file → Create new file**.

1. Name the file `YYYY-MM-DD-short-title.md`, for example `2026-11-12-sat-out-the-chop.md`.
2. Paste this, fill it in, and click **Commit changes**:

```
---
title: Sat out the chop
day_type: Trading range day
market: ES Futures
status: sat out
grade: A
quick_context: Opening range with failed breakouts on both sides.
quick_execution: Sat out because no setup met my rules.
takeaway: No trend, no trade.
---
[![Chart]({{ site.baseurl }}/assets/journal/your-file.png)]({{ site.baseurl }}/assets/journal/your-file.png)
```

- `day_type` is the overall market structure shown on the calendar and review header. Use a short label (e.g., Bull spike and channel, Tight bear channel day, Broad bull channel, Trading range day, Bear-to-bull reversal day, or Bear spike → trading range). Describe the actual sequence when the structure changes. Use the trader’s classification when supplied; when the full-day structure is unclear, omit `day_type` and ask rather than guessing. Historical labels live in `_data/journal_day_types.json`; the post field overrides them. Keep the original `title` as the execution-focused review headline.
- `status` is `traded` or `sat out`. It identifies whether you traded or sat out.
- `quick_context`, `quick_execution` and `takeaway` are the three short notes shown alongside the chart. Keep each to one or two sentences; quote YAML values containing colons. Add more notes below the chart only if they are useful. Existing full reviews are preserved.
- Grade the process (did I follow my rules?), not P&L. Keep account balances and P&L off the site.
- Chart screenshot: either TradingView theme works; the light theme matches the journal page. Crop it tight, to just the session and the price scale, so the bars are big enough to read. Upload it to `assets/journal/`, then add `[![Chart]({{ site.baseurl }}/assets/journal/your-file.png)]({{ site.baseurl }}/assets/journal/your-file.png)` as the first line of the post. That first image becomes the big chart at the top of the day's page, and the picture in link previews.
- Two entries on the same day are fine; both show when you click that day.
- The site updates about a minute after you commit.

## Links to a day
Every entry has its own page: `https://awizzlebased.github.io/awintrades/journal/YYYY/MM/DD/title-from-the-file-name/`. Copy it from the address bar. The month calendar is `/`, and a single month is `/#YYYY-MM`. The former `/journal/` URL redirects to the homepage. Old `/journal/#YYYY-MM-DD` and `/#journal/YYYY-MM-DD` links still work: they forward to the day's page.

## Discord
New entries are posted to #recaps automatically (a short summary + link), about 2 minutes after they go up. Editing an old entry doesn't repost it. To post a day by hand: **Actions → Post journal to Discord → Run workflow**, enter the date. The webhook link is stored as the `DISCORD_WEBHOOK` secret (Settings → Secrets and variables → Actions).
