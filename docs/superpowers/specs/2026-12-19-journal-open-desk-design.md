# Journal redesign: "Open desk", one page per day

Date: 2026-12-19. Status: draft, waiting for Awin's approval.
Mockup: direction C ("Open desk") on the design canvas "Awin Trades journal: redesign directions".

## Why

Awin feels the journal is too dark, looks "vibe coded" and generic, and isn't his own. He wants it calm and disciplined, like a real trader's notebook, and still his. The idea of the journal stays the same: one entry per session, graded on process, not P&L.

## Goals

- Each trading day gets its own page in the C layout, from top to bottom:
  - the site header;
  - a week strip;
  - a big day number with the title, and a process-grade badge;
  - a large chart;
  - the full write-up in one reading column;
  - the takeaway, signed "— Awin";
  - Previous / Whole month / Next.
- On each day page, the chart and the title are the main thing.
- `/journal/` becomes the full month calendar, where "See all of December" goes.
- Nothing already shared breaks: `/journal/#YYYY-MM-DD` links, Discord recaps, and the homepage links all still land on the right day.
- The page works on a phone as well as on a desktop.

## Non-goals

- The rest of the site stays dark for now: homepage, Learn, How I Trade, Community and About. A light restyle of the whole site is a possible second project.
- No change to how entries are written. The `_posts` front matter and the POSTING.md routine stay the same.
- No "Off the charts" section and no "Recent pages" sidebar. Awin removed both from the mockup.

## Anti-goals (a failure even if it works)

- Anything that implies profits. There are no P&L figures or account numbers, and grades are on process only.
- Generic, template-looking UI: glows, gradients, italic display serifs, small all-caps labels over every heading.
- Breaking a link that is already out in Discord or anywhere else.
- More upkeep per post than today. Awin posts from his phone, or by pasting notes to Claude.

## Constraints

- The site is Jekyll on GitHub Pages: plain Liquid, no plugins outside the GitHub Pages allowlist, no build step.
- Base URL is `/awintrades`.
- Day pages use the existing permalinks: `/journal/:year/:month/:day/:title/`.
- Posts today:
  - 27 posts, Nov 10 to Dec 18. 7 are sat-out days, and every one has a grade.
  - Every post has a chart screenshot.
  - No two posts share a date yet. POSTING.md says two on one day is allowed.
- The disclaimer must appear on every page: "Educational content only. Not financial advice. Futures trading involves substantial risk of loss and is not suitable for everyone."
- Trading starts about 7:15 AM PT, on ES/MES.

## Approaches considered

1. **A real page for each day.** Chosen by Awin.
   - Each post renders as its own C page, and `/journal/` is the month calendar.
   - It matches C, which is built as one page per day.
   - Shared links show that day's chart as the preview.
   - It is the most work, because links need forwarding and the Discord script needs updating.
2. **Restyle the current single page.**
   - The calendar and the entry panel are kept on one URL, and the entry is drawn in C's layout.
   - It is less work, but every day stays under one address, and the big-chart layout fights the calendar for space.
3. **Restyle the whole site light in one go.**
   - This is the biggest job, and it mixes two decisions together.
   - It is deferred as a possible second step.

## What Awin decided

- Direction C, one page per day.
- No Recent pages sidebar; the week strip already shows dates and grades.
- The chart and title lead the page.
- No "Off the charts" section.
- A clear way back to the full month: "See all of December →" above the week strip, and a card with the same wording between Previous and Next.

## Design: the day page (the `post` layout)

- **Look**
  - Warm off-white page `#FBFAF7` with ink `#17171A`, muted text `#5E5C57` and lines `#ECEAE6`.
  - One accent, orange `#F26B2F`, with darker text `#B4431A`. It is used only for "this page" markers.
  - Fonts: Bricolage Grotesque for display, IBM Plex Sans for text, IBM Plex Mono for dates and labels.
  - The content column is 960px wide, centred.
- **Header**
  - The same links as the rest of the site (Journal, Learn, How I Trade, Community, About, and Join Discord), drawn light.
  - Journal is marked as the current page.
- **Week strip**
  - A "This week" label on the left, and "See all of ‹Month› →" on the right, linking to `/journal/` opened on that month.
  - Five cards, Mon to Fri, for the week the entry is in. Each card shows the day and either:
    - the grade, linked to that day's page;
    - "Sat out" with its grade;
    - "No entry" (muted, not linked) for a weekday in the past with no post;
    - "Not written yet" (dashed) for a day still to come.
  - The current page's card has a dark border, a 4px orange top edge and "· this page".
- **Title row**
  - The big day number (about 136px).
  - The title, at about 46px.
  - Under the title, one facts line: "‹Weekday, Month D, YYYY› · ‹market› · ‹setup›". It is not a label above the title.
  - A process-grade badge on the right: "Process grade", the letter, and "How well I followed my rules".
  - A sat-out day adds "Sat out" to the facts line.
- **Chart**
  - The first image in the post, at the full 960px width with rounded corners.
  - Tapping it opens the full-size image, as today.
  - Caption: "‹Mon D› session.", with an "Open the full chart" link at the right.
- **Write-up**
  - The rest of the post content exactly as written (Plan, What happened, Review), in one 640px column at 17px with 1.7 line spacing.
- **Takeaway**
  - Shown only when the front matter has `takeaway`.
  - A heavy rule, then "Takeaway for tomorrow", the takeaway at about 28px, and "— Awin".
- **Bottom navigation**, three cards:
  - "← Previous · ‹Day D› · ‹grade›", with that day's title;
  - "‹Month Year›: See all of ‹Month›", the same wording as the link above the week strip;
  - "Next · ‹Day D› · ‹grade›", with its title, or a dashed "Next: not written yet" on the newest entry.
- **Footer**
  - The disclaimer, plus the YouTube and Discord links.
- **Link previews**
  - Keep what `post.html` already sets: the title, the takeaway as the description, and the chart as the image.
  - Drop the redirect it does now.

## Design: the month page (`/journal/`)

- The same light look and header.
- Page heading: "‹Month Year›", with ‹ › buttons for the month before and after. "Journal" is a small label above the heading.
- Under the heading, one line: "‹n› sessions written, ‹n› sat out. Grades on process, not P&L."
- **Calendar grid**, Monday to Friday only, because weekends are never traded. Each cell has:
  - the date and the grade, linking to the day page;
  - "Sat out" for a sat-out day;
  - a muted look for a weekday with no entry;
  - a dashed outline for today.
- Below the grid, the month's entries as a list, newest first: date, title, setup and grade, each linking to its page.
- It opens on the month of the newest entry, or on the month given in the link (`/journal/?m=2026-11` or `#2026-11`, whichever is simpler; builder's call).
- This page has no mockup yet. A month-page mockup goes on the canvas for Awin to approve before it is built.

## Old links and other places that link to a day

- `/journal/#YYYY-MM-DD`: a small script on `/journal/` forwards to that day's page, using a date-to-URL list that Liquid writes into the page.
- Old `/#journal/YYYY-MM-DD` links already forward to `/journal/#…`, so they reach the day page in two hops.
- Homepage "recent entries" list and the latest-chart link: point both straight at the day pages (`post.url`).
- Discord script (`.github/scripts/post_to_discord.py`): link to the post's real URL. Jekyll's `:title` comes from the file name, so the URL is `/journal/YYYY/MM/DD/<rest of the file name>/`. Messages already posted keep working through the forward.
- POSTING.md:
  - Update the "Links to a day" section.
  - Change the screenshot tip: light-theme TradingView screenshots now match the page, so the "switch to dark theme" advice goes.

## Phone layout (mocked on board C, checked with the design skills)

- **Header:** the brand, a "Menu" button and "Join Discord". The page links fold into the menu, and every tap target is at least 24px tall.

- **Week strip:** five compact cards in one row, with the weekday over the date and the grade below. "this page" is dropped, and the orange top edge marks the page.
- **Title row:**
  - The day number shrinks to about 72px and sits beside the title.
  - The title is about 28px.
  - The grade badge goes full width under the title: the letter, then "Process grade" over "How well I followed my rules".
- **Chart:** runs edge to edge.
- **Write-up:** text stays at 17px.
- **Bottom navigation:** the three cards stack, with Previous first.
- **Month page:** the grid keeps five columns, and each cell shows only the date and grade.

## Left to the builder

- How to compute "previous", "next" and "this week" in Liquid, from `page.previous` / `page.next` and `site.posts` filtered by date.
- How the month page builds its grid: Liquid for every month with entries, plus a little script to switch months; or Liquid only, one block per month, shown one at a time.
- Whether the journal pages use their own small stylesheet or a light-theme block in `site.html`. The dark pages must not change.
- Loading the new fonts on the journal pages only.
- Keeping the "Enlarge" tag and lazy-loading on chart images, from the earlier fix.

- Two entries on one day (allowed, none yet): the week-strip card and the month cell link to the earlier one, and that page's Next goes to the second. (My call.)
- "Not written yet" means after the newest entry, not after today's date: the site only rebuilds when something is posted, so `site.time` would go stale. (My call.)
- The month page's ‹ › buttons only step between months that have entries. (My call.)

## My calls (Awin can overrule)

- Only the journal goes light. The rest of the site stays dark for now.
- The grade badge says "How well I followed my rules" in place of "Rules followed", so it explains the grade and works for every letter.
- No mono labels as decoration: mono is only for dates and grades.
- The week strip and month grid show Monday to Friday only.
- Charts show the screenshot as uploaded. The mockup used a hand-cropped chart; real posts show whatever is uploaded, so a tighter screenshot looks better.
