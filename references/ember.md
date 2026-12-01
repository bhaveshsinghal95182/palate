# Ember

Charcoal and warm light. The page is dark but not cold: brown-black surfaces, paper-coloured
text, and one amber accent that behaves like a lamp rather than paint. Glow is reserved for
the thing you are meant to touch.

## Use it when

- The product is used at night or in a dark room: creative tools, video, audio, gaming,
  trading, dashboards on a second monitor.
- You want dark mode with warmth and a single strong action, not neon cyberpunk.
- Content is image or video and should feel like it is lit from the interface.

Avoid it for reading-heavy pages, printed-feeling brands, and anything where the user needs
to judge colour accurately. Amber on dark shifts perception.

## Tokens

```css
:root {
  --paper: #12100e;
  --surface: #1b1714;
  --surface-hi: #241e19;
  --ink: #f5eee5;
  --ink-soft: #c9bcae;
  --muted: #8f8172;
  --accent: #e8893a;
  --accent-ink: #1a120b;
  --line: rgba(245, 238, 229, 0.10);
  --line-strong: rgba(245, 238, 229, 0.22);

  --r-sm: 12px;
  --r-md: 16px;
  --r-lg: 22px;

  --glow: 0 0 0 1px rgba(232, 137, 58, 0.28), 0 12px 40px -12px rgba(232, 137, 58, 0.45);
  --shadow-rest: 0 20px 40px -24px rgba(0, 0, 0, 0.8);
  --shadow-sink: inset 0 2px 6px rgba(0, 0, 0, 0.55), inset 0 -1px 0 rgba(245, 238, 229, 0.06);

  --font-display: "Geist", system-ui, sans-serif;
  --font-body: "Geist", system-ui, sans-serif;
  --font-mono: "Geist Mono", ui-monospace, monospace;
  --motion: cubic-bezier(0.34, 1.4, 0.64, 1);
}
```

Never use pure black or pure white. The warmth is the style; `#000` and `#fff` kill it.

## Type

Geist. Display 36 to 64px, weight 550, tracking -0.035em. Body 16px, line height 1.5.
Numbers and timers in Geist Mono. Labels 11px uppercase, 0.12em, `--muted`. Body text is
`--ink` at 92 to 96 percent opacity, not 100; full white on charcoal glares.

## Light

A surface is a warm gradient, not a fill:

```css
background: linear-gradient(180deg, var(--surface-hi), var(--surface));
box-shadow: var(--shadow-rest);
```

The amber glow is an event, not a material. It appears on the primary button, the active
nav item, and the one live value on screen. Two glows compete; one reads as intent.

```css
.glow { box-shadow: var(--glow); }
```

## Components

**Button.** Warm gradient, 1px `--line`, radius 16px, `--ink` text. The primary is amber
fill with `--accent-ink`, plus `--glow`; pressing removes the glow and sinks it.

**Card.** Warm gradient, radius 22px, 1px line. Cards that hold media get a subtle inner
vignette instead of a border on the image edge.

**Input.** A dark well, `--shadow-sink`, no border, 52px tall. Focus is a 1px amber border
plus a faint glow.

**Navigation.** A dark rail or top bar with the active item in amber text and a small glow
dot. The active item never fills with amber; that is for actions.

**Status.** A dot plus a word. Success may be green, but desaturated; danger is a dull red,
never a fire engine.

## Mandatory signals

- Warm charcoal surfaces, never neutral grey or black.
- Exactly one amber accent, used for action and focus.
- A glow on the primary action or the active state.
- Soft gradients on surfaces so large areas do not band.
- Paper-warm text, not pure white.

## Forbidden

- Pure `#000` or `#fff`.
- Two accent colours, or neon.
- Glow on cards, chips, borders and body text at the same time.
- Heavy 1px grey grids.
- Glass blur; this is a solid, warm material.

## Signature move

The amber glow under the primary action, and a second glow on the single live value the
screen is about. Nothing else glows.

## Accessibility

`--accent` on `--paper` is about 7:1 and `--accent-ink` on `--accent` about 6:1. Do not use
`--muted` below 12px. Focus is a 1px amber border plus a 2px offset ring, visible on dark.
Test every surface pair; dark themes fail quietly because the eye adapts.

## Motion

Short and warm: 180 to 320ms on `--motion`. Amber states can fade; layout should not bounce.
A glow that pulses is a heartbeat, and a heartbeat on every card is a rave.
