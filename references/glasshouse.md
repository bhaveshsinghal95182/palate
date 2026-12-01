# Glasshouse

Frosted panels floating over a colour field. Light passes through the surfaces instead of
landing on them, so the interface reads as atmosphere first and content second. The colour
lives in the background, never in the glass.

## Use it when

- The product should feel premium, social or atmospheric: consumer apps, media, launches,
  events, music, travel, anything where the first ten seconds matter.
- There is imagery or a brand colour worth showing behind the UI.
- Dark mode is the default, or the product is used at night.

Avoid it for dense tools, long reading, data tables, and anything used for hours. Blur is
expensive and low-contrast glass is tiring.

## Tokens

```css
:root {
  --field-a: #1b2340;
  --field-b: #3b2350;
  --field-c: #123a44;

  --glass: rgba(255, 255, 255, 0.08);
  --glass-strong: rgba(255, 255, 255, 0.14);
  --line: rgba(255, 255, 255, 0.18);
  --line-strong: rgba(255, 255, 255, 0.32);

  --ink: #f4f6fb;
  --ink-soft: rgba(244, 246, 251, 0.78);
  --muted: rgba(244, 246, 251, 0.58);
  --accent: #9ec1ff;
  --accent-ink: #0b1220;

  --r-sm: 12px;
  --r-md: 18px;
  --r-lg: 26px;
  --r-xl: 34px;

  --blur: 22px;
  --shadow-rest: 0 24px 60px -30px rgba(0, 0, 0, 0.55);
  --shadow-sink: inset 0 1px 0 rgba(255, 255, 255, 0.28);
  --font-display: "Geist", system-ui, sans-serif;
  --font-body: "Geist", system-ui, sans-serif;
  --motion: cubic-bezier(0.22, 0.61, 0.36, 1);
}
```

The field is a fixed gradient, not a flat colour:

```css
background:
  radial-gradient(90% 70% at 15% 0%, var(--field-b), transparent 60%),
  radial-gradient(80% 60% at 85% 100%, var(--field-c), transparent 65%),
  var(--field-a);
```

Add a very slow drift (30 to 60 seconds) to the field only if the product can afford the
paint. Never animate a blurred panel.

## Type

Geist or Inter. Display 40 to 64px, weight 500, tracking -0.03em. Body 16px, line height
1.5. Labels 12px. Light weights disappear on glass; stay at 400 and above.

## Glass

A panel is three things at once: a translucent fill, a 1px light border, and a top
specular line.

```css
background: linear-gradient(160deg, var(--glass-strong), var(--glass));
border: 1px solid var(--line);
backdrop-filter: blur(var(--blur)) saturate(1.3);
box-shadow: var(--shadow-rest), inset 0 1px 0 rgba(255, 255, 255, 0.35);
```

The top inset is the specular highlight. Without it the panel looks like fog; with too much
it looks like plastic.

## Components

**Button.** Glass fill, light border, 1px specular top. The primary action is a solid
`--accent` fill with `--accent-ink` text, no blur; one solid object anchors the screen.

**Card.** Glass panel, radius 26 to 34px. Never stack more than two blurred layers.

**Input.** A darker well inside the glass: `rgba(0, 0, 0, 0.22)` with the light border. Text
`--ink`.

**Navigation.** A floating glass bar, 12px off the edges, radius 24px. The active item gets
a `--glass-strong` fill and a 1px `--line-strong` ring, not a shadow.

**Status.** A small glass chip with a coloured dot. Colour is allowed here, once.

## Mandatory signals

- A visible colour field behind at least one glass surface.
- A 1px light border on every glass panel.
- The specular top line.
- Large radii and generous padding.
- One solid accent object, usually the primary action.

## Forbidden

- Opaque cards. If it is not translucent, it is not this style.
- A flat grey or white background. Glass over nothing is just blur.
- Heavy black drop shadows; use a soft dark falloff.
- Inset, sunken wells as the main depth language. That is Inkwell.
- More than two blurred layers on screen, or blur on a scrolling list.

## Signature move

A full-bleed colour field with one large glass panel catching a specular streak. Put it on
the hero, not on every card.

## Accessibility

Text over glass must pass against the lightest point of the field behind it, not against the
average. Add a scrim under text: `rgba(10, 12, 20, 0.35)` inside the panel, or a gradient
from the panel edge. Provide a no-blur fallback for browsers without `backdrop-filter`:
`background: rgba(20, 24, 40, 0.88)`. Keep the accent for actions only, and never use
`--muted` for body copy.

## Performance

`backdrop-filter` repaints on scroll. Keep it to the nav, the hero panel and one card. Do
not put it on list rows, sticky headers or anything that moves.
