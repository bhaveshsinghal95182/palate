# Blueprint

A drafting sheet: cool paper, hairline rules, square corners, monospaced metadata. Nothing
floats, because a drawing does not float. The interface is a technical document that happens
to be interactive.

## Use it when

- The product is judged on precision: devtools, infrastructure, logs, data pipelines,
  documentation, APIs, admin surfaces.
- The audience reads monospace for pleasure and trusts a measure more than a gradient.
- Density matters: many values, many rows, little decoration.

Avoid it for consumer products, anything emotional, and screens that need a single obvious
call to action. Blueprint has no glow, so the primary action has to earn attention through
placement and weight.

## Tokens

```css
:root {
  --paper: #f2f5f8;
  --surface: #ffffff;
  --surface-hi: #ffffff;
  --ink: #12202e;
  --ink-soft: #33475b;
  --muted: #5b6b7c;
  --accent: #1f5fbf;
  --accent-ink: #ffffff;
  --line: #c7d3de;
  --line-strong: #8da2b5;

  --r-sm: 0px;
  --r-md: 2px;
  --r-lg: 2px;

  --shadow-rest: none;
  --shadow-sink: none;

  --font-display: "Geist", system-ui, sans-serif;
  --font-body: "Geist", system-ui, sans-serif;
  --font-mono: "Geist Mono", ui-monospace, monospace;
  --motion: cubic-bezier(0.2, 0.7, 0.3, 1);
}
```

## Type

Mono for every label, number, key and unit. Geist for body prose and headings. Labels 10 to
11px uppercase with 0.08em tracking; values 13 to 15px mono; headings 24 to 32px, weight
550, tracking -0.02em. No display type above 40px.

## Structure

Everything is a rule and a label. Panels are bounded by `1px solid var(--line)`, with corner
ticks instead of rounded corners:

```css
.panel {
  border: 1px solid var(--line);
  background: var(--surface);
  position: relative;
}
.panel::before,
.panel::after {
  content: "";
  position: absolute;
  width: 7px;
  height: 7px;
  border: 1px solid var(--line-strong);
}
.panel::before { top: -1px; left: -1px; border-right: 0; border-bottom: 0; }
.panel::after { bottom: -1px; right: -1px; border-left: 0; border-top: 0; }
```

A faint grid is allowed at 2 to 3 percent ink, never more:

```css
background-image:
  linear-gradient(var(--line) 1px, transparent 1px),
  linear-gradient(90deg, var(--line) 1px, transparent 1px);
background-size: 24px 24px;
background-position: -1px -1px;
```

## Components

**Button.** Square, 1px border, `--surface` fill, mono label. Hover fills with `--ink` and
flips the text to paper. The primary is `--accent` fill with white text; no shadow, no
gradient.

**Card.** A ruled panel with a mono header row: `FIG. 03 — QUEUE`. The header rule is the
component's identity.

**Input.** 1px border, square, 40 to 44px tall, mono value. Focus thickens the border to
2px in `--accent`; no ring glow.

**Navigation.** A left rail of mono labels separated by rules, or a top bar with tab labels
and a 2px underline on the active one. No icons-only navigation; the words are the point.

**Status.** A mono tag with a leading glyph: `● OK`, `▲ WARN`, `■ FAIL`. Never colour alone.

## Mandatory signals

- Square or 2px corners everywhere.
- Hairline rules as the main separator.
- Mono metadata, including units and timestamps.
- At least one technical flourish: corner ticks, a dimension line, a revision block, a
  sheet number.
- No elevation at all.

## Forbidden

- Radii above 2px.
- Drop shadows, inner shadows, glass, gradients on surfaces.
- Warm colours or more than one accent.
- Playful illustrations.
- Cards that float; everything sits on the sheet.

## Signature move

Corner ticks on panels plus a small `REV 02 / SHEET 1 OF 4` block in the corner of the
page. Put it on the main surface, once.

## Accessibility

`--accent` on white is about 5.3:1; use it for links and the primary fill only. Status must
carry a glyph and a word, not just colour. Mono at 11px is the floor; body copy stays at
15px or more. Focus is a 2px accent border, which is visible without a glow.
