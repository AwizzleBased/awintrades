# Whole site in the Open desk style

Approved: mockups F (Home) and G (How I Trade) on the design canvas, Dec 19 ("Build these designs").

## Intent

The journal is now light, calm and readable (Open desk). The rest of the site is still the old dark theme. Move every page to the same look, so the site feels like one notebook, and rebuild the homepage around the latest journal entry, because the journal is the point of the site.

## Goals

- Home, How I Trade, About, Learn and Community use the journal's light layout: same header, fonts, colours, footer and phone menu.
- Home leads with the latest entry: its day number, title, setup, process grade, chart, takeaway, a button to the entry, and this week's grades.
- How I Trade keeps every word and every chart, in a new order: My day, then the rules beside the four-setup grid, then each setup with its charts on the left and steps and "Why I take it" on the right.
- About, Learn and Community keep their words; only the look changes.

## Non-goals and anti-goals

- No P&L anywhere. Grades stay process grades.
- No live TradingView chart or animated hero on the homepage.
- No eyebrows above headings, no italic accent lines.
- Don't change journal pages beyond what the shared layout needs.

## Approaches

1. **One shared layout for every page (picked).** Every page uses the journal layout, which gets a `nav` front matter value for the current link and an optional chart viewer. Page styles go in a new `assets/site.css`. The dark `site.html` and its header include are deleted. One look to maintain.
2. Keep two layouts and restyle `site.html` light. Two copies of the header and footer that drift apart.
3. Restyle the dark CSS in place. Least churn, but the old markup carries the eyebrows, italic lines and hero script we want gone.

## Decisions

- Home's latest entry reads from `site.posts.first`: chart is the first `assets/journal/` image in the post, takeaway is `takeaway` front matter. If there is no chart, the takeaway sits full width. If there are no posts, the section is left out.
- The week strip include takes the post to mark (default: the page) and the marker label (default "this page"; home uses "latest").
- How I Trade keeps the `#h2`, `#fl2`, `#l2`, `#fh2` anchors that the homepage cards link to, and the chart viewer (click a chart to enlarge it, arrows to step through).
- Sketch colours: buy green #2E7D5B, sell red #B03A2E.
- The per-setup line "Educational content only. Not financial advice." moves to the footer that every page already carries, verbatim.
- About's routine, path and quote stay on About; the homepage no longer repeats the routine.

## Builder's calls

Spacing and type sizes follow the mockups; anything the mockups don't show (About's path steps, Learn's video list) follows the same patterns: grey cards for steps, ruled lists for rows.
