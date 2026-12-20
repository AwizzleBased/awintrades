# Design brief

The creative direction for the Awin Trades website, compiled from Awin's own briefs (Dec 20, 2026) and the decisions he has approved since (see `DECISIONS.md`).

**This file changes only when Awin asks.** If a task or a design idea conflicts with anything here, stop and explain the conflict to Awin before building it.

---

## 1. What the site is

Awin Trades is a public trading journal kept by Awin, a price action trader in California. He trades ES futures on the 5-minute chart, with the trend, and writes down every session: the plan, what happened, and a grade on how well he followed his rules. The site also invites readers to a free Discord community.

It is not a product, a course or a signal service. It is education only, not financial advice.

Live: https://awizzlebased.github.io/awintrades/

## 2. Direction: "Quiet Discovery"

Evolve the existing site; do not redesign it from scratch.

- Light, airy, minimal, cool, organic and quietly interactive.
- Inspired by travel through Oregon and Japan.
- Authored rather than assembled from cards: it should read like a printed journal or a set of architectural drawings.
- Asymmetry and generous space are welcome, but large whitespace only where it marks a clear change of section. The page should feel connected and paced, not like isolated blocks floating in space.

### Avoid
- Generic card grids, or every section built as the same card component.
- Excessive animation or gradients.
- Dark dashboards, gamification, SaaS layouts.
- Marketing copy and invented copy.
- Meaningless decoration.
- Generic data visualisations, smooth stock-market line graphs, wide infographics, or instructional diagrams that dominate a page.

## 3. Colour

| Role | Value | Use |
|---|---|---|
| Paper | `#F7F7F5` | Background |
| Carbon / ink | `#101114` | Text, rules, the one dark section on a page |
| Electric cobalt | `#2945E8` | Only where listed below |

Cobalt is only for: important annotations, active states, process grades, directional marks, key transitions, and one focal point. Never as decoration.

Supporting values in use on Home: cobalt on dark `#9AA8FF`, muted text `#5E626C`, hairline `#DADAD6`.

## 4. Type

Keep the editorial typography: Archivo (variable width) for headlines and text, IBM Plex Mono for labels, dates, captions and section numbers.

## 5. Charts, drawings and trading content

- Never invent trading results, trades, prices or performance data.
- Never show an invented entry, signal candle, H1, H2, stop, target or trade marker.
- Never present a drawing or conceptual illustration as a real session.
- Real charts are Awin's own screenshots with his own markings. Anything added to one must come from the entry's text and be said in the caption.
- A teaching diagram (for example the market cycle on Learn) is built as deterministic SVG or HTML/CSS with every coordinate, label and annotation written out. No generated images for technical chart logic. It is labelled "Conceptual diagram, not a real trading session". No trade signal unless it is part of an actual supplied chart.
- Grades are on process (did I follow my rules?), never on profit. No account balances or P&L on the site.

## 6. Preserve

- The existing authentic journal entries, word for word. Do not rewrite them without Awin's permission.
- The current page content.
- The black, white and cobalt identity.
- The editorial typography.
- The process-focused grading philosophy.
- The page architecture: Home, Journal, Learn, How I Trade, Community, About.
- Accessibility and responsive behaviour.

Also: do not turn the homepage into a sales funnel, do not make the site look like a generic trading SaaS, and do not replace the identity with a completely different aesthetic.

## 7. Homepage blueprint

The homepage is an entrance into Awin Trades, not a compressed sitemap (Awin, Dec 20). It should create connection, curiosity and a sense of Awin's world, and give a reason to explore the deeper pages, without explaining every part of the site. Visitors should leave thinking "I understand who Awin is, and I want to explore further", not "I have already seen every page".

Sequence: Arrival → Meet Awin → one meaningful journal story → a small signal of ongoing progress → a simple invitation.

1. **Hero:** "A trading journal, kept in public.", the intro, a title block, and a real chart artifact from an existing journal entry. No conceptual market-cycle chart or invented signal.
2. **Meet Awin:** a short, direct welcome and one authentic journal excerpt.
3. **Featured journal study:** one meaningful story on its real chart, focused on the difficult moment and the lesson. Do not over-explain the entry.
4. **Small progress signal:** for example "27 sessions documented · Process graded, not P&L.", with at most a small indicator and a link to the Journal. Never a second dashboard. The four setups get only a short teaser ("Four setups. One repeatable process.") linking to How I Trade.
5. **Closing:** a simple, personal Discord invitation (daily plan, live notes, recap). Not a Community page in miniature.

Belongs on the deeper pages, not Home: the full archive (Journal), the setup atlas (How I Trade), concept lessons (Learn), the full personal story (About), and a "keep exploring" list of every page.

## 8. Spacing

One consistent editorial scale (approved Dec 20):

| Name | Size | Use |
|---|---|---|
| caption | 12px | A figure and its caption; captions stay attached to their figures |
| s2 | 24px | A label and its heading, a heading and its text |
| s3 | 48px | Parts inside one section |
| section | 96px | Between sections (80px tablet, 64px phone); each opens with a thin rule and its § number |
| pause | 128px | Once, before the closing invitation |

## 9. Motion

Little and slow. Drawings may draw on when they scroll into view. Nothing loops or pulses. Everything shows at once when reduced motion is on.
