# Newsprint

A printed page that happens to scroll. Cream paper, black ink, a serif that carries the
headline, hairline rules, and no depth anywhere. Hierarchy comes from scale and position,
not from shadows.

## Use it when

- Words are the product: publishing, essays, documentation with a voice, portfolios,
  newsletters, case studies, long reads.
- The brand should feel human and confident rather than technical or playful.
- There is one strong headline per screen worth setting large.

Avoid it for dense dashboards, mobile tools with many controls, and anything that needs to
communicate state through colour. Newsprint has almost no colour vocabulary.

## Tokens

```css
:root {
  --paper: #f6f1e4;
  --surface: #f6f1e4;
  --surface-hi: #fbf7ec;
  --ink: #141210;
  --ink-soft: #3d3833;
  --muted: #6f675c;
  --accent: #a8321f;
  --accent-ink: #f6f1e4;
  --line: #1a1714;
  --line-soft: rgba(20, 18, 16, 0.18);

  --r-sm: 0px;
  --r-md: 0px;
  --r-lg: 0px;

  --shadow-rest: none;
  --shadow-sink: none;

  --font-display: "Instrument Serif", "Source Serif 4", Georgia, serif;
  --font-body: "Geist", system-ui, sans-serif;
  --font-mono: "Geist Mono", ui-monospace, monospace;
  --motion: cubic-bezier(0.2, 0.7, 0.3, 1);
}
```

If Instrument Serif is not available, any high-contrast serif works. Do not substitute a
slab or a rounded serif; the style depends on the contrast between thick stems and thin
hairlines.

## Type

Display serif at `clamp(44px, 8vw, 112px)`, line height 0.95, tracking -0.02em. Section
labels 11px uppercase sans with 0.16em tracking. Body 17 to 18px, line height 1.55, measure
62 to 72 characters. Pull quotes at 26 to 34px serif italic. Never set UI labels in the
serif below 16px.

## Structure

The page is a column with rules, not cards. Sections are separated by a 1px `--line` rule
that spans the text measure. Margins are generous and asymmetric is allowed: a narrow
marginal note beside a wide body column.

```css
.rule { border-top: 1px solid var(--line); }
.kicker {
  font: 600 11px/1 var(--font-body);
  letter-spacing: 0.16em;
  text-transform: uppercase;
}
```

## Components

**Button.** A text link with a 1px underline offset 4px, or a rectangular stamp: 1px ink
border, no radius, uppercase 11px, 44px tall. The primary is an ink fill with paper text.
No shadow.

**Card.** No card. An article block: kicker, serif headline, rule, body. If a boundary is
needed, use a rule, never a box.

**Input.** A single underline, 1px ink, 44px tall, transparent fill. Focus thickens the
underline to 2px. No box, no radius.

**Navigation.** A masthead with the wordmark in serif, a rule beneath, and text links in
small caps. The active link is underlined, not filled.

**Status.** A small caps label in `--accent`, used like a stamp: `DRAFT`, `LIVE`, `SOLD OUT`.
One accent, one word.

## Mandatory signals

- Cream paper, never pure white.
- A serif display headline at real scale.
- Hairline rules as the only separator.
- Zero radius and zero shadow.
- Generous margins and a readable measure.

## Forbidden

- Shadows, gradients, glass, or any elevation.
- Rounded cards, pills, or 20px radii.
- Multiple accent colours.
- Sans-serif display type.
- Dense control clusters; if the screen needs twelve buttons, this is the wrong style.

## Signature move

An oversized serif headline with a rule above its kicker, breaking the column slightly wider
than the body text. Once per page.

## Accessibility

Body text is about 13:1 on cream. Keep body at 17px and up; serif at small sizes loses
legibility. Links need an underline, not colour alone. The accent is for short labels only,
not paragraphs. Focus is a 2px ink underline or outline, square.
