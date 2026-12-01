# Inkwell

Warm paper and ink, one material, no hue accent. Every surface is either floating above
the page or pressed into it, and every shadow agrees with a light source at the top left.
Depth carries all the hierarchy, so the palette can stay almost empty.

This is neumorphism done carefully. Classic neumorphism failed because it made text and
controls the same value; Inkwell keeps text at ink-on-paper contrast and uses depth only
for state.

## Use it when

- The product is used for long stretches and should stay quiet: study tools, note apps,
  reading, personal dashboards, anything opened daily.
- You want the interface to feel made of one material rather than assembled from cards.
- The brand has no strong colour, or colour would compete with the content.

Avoid it for marketing pages, media apps, and anything that needs atmosphere. Warm grey
paper is a poor backdrop for video, music and nightlife.

## Tokens

```css
:root {
  --paper: #ebe7e0;
  --surface: #f3f0ea;
  --surface-hi: #fbf9f4;
  --ink: #1a1917;
  --ink-soft: #494641;
  --muted: #6c665c;
  --accent: #1a1917;
  --accent-ink: #fbf9f4;
  --line: rgba(26, 25, 23, 0.08);

  --r-sm: 12px;
  --r-md: 18px;
  --r-lg: 26px;
  --r-xl: 34px;

  --shadow-rest:
    0 1px 2px rgba(26, 25, 23, 0.05),
    0 10px 20px -12px rgba(26, 25, 23, 0.22),
    0 30px 50px -30px rgba(26, 25, 23, 0.26);
  --shadow-rest-sm:
    0 1px 2px rgba(26, 25, 23, 0.05),
    0 8px 14px -10px rgba(26, 25, 23, 0.22);
  --shadow-sink:
    inset 0 2px 5px rgba(26, 25, 23, 0.13),
    inset 0 -1px 0 rgba(255, 255, 255, 0.8);
  --shadow-sink-deep:
    inset 0 3px 8px rgba(26, 25, 23, 0.18),
    inset 0 -1px 0 rgba(255, 255, 255, 0.65);

  --font-display: "Geist", system-ui, sans-serif;
  --font-body: "Geist", system-ui, sans-serif;
  --font-mono: "Geist Mono", ui-monospace, monospace;
  --motion: cubic-bezier(0.34, 1.56, 0.64, 1);
}
```

The accent is the ink itself. Do not add a second colour; if a state needs attention, use
weight, a black fill, or a sunken well.

## Type

Geist for everything, Geist Mono for numbers, intervals, slugs and micro labels. Body 16px,
line height 1.45. Display numerals 82 to 104px, weight 500, tracking -0.06em. Micro labels
10 to 11px, uppercase, 0.14em tracking. Body copy at 15 to 19px; do not go below 13px for
anything a user reads.

## Depth

One rule, no exceptions: an element at rest has outer shadows only; an element that is
pressed, selected or inert has inner shadows only. Nothing carries both. That single rule
is what stops the material feeling confused.

Gradients do the lighting: `linear-gradient(180deg, var(--surface-hi), #e9e4db)` on a
surface, never a flat fill. Pressing swaps the outer shadow for `--shadow-sink` and adds
`translateY(1px) scale(.985)`.

## Components

**Button.** No border. Gradient from `--surface-hi` to a darker paper, `--shadow-rest-sm`,
radius 16 to 18px. On press, inner shadow and 1px down. The primary action is a black
gradient with light text and the same outer shadow, no inner highlight.

**Card.** Gradient 168deg, radius 26 to 34px, `--shadow-rest`. When a card becomes
reference rather than focus (the question after the answer is revealed), drop it to
`--shadow-rest-sm` and darken it slightly.

**Input.** A well: no border, `--shadow-sink`, 52 to 56px tall, 16px text. Focus adds a 2px
ink ring at 3px offset, never a colour change.

**Navigation.** Icon rail 78px, expanding to 236px on hover over 360ms on `--motion`.
Labels fade in with a 26ms stagger. The active item is a sunken well; it should travel
between items across page loads rather than reappear. On mobile, a floating dock at the
bottom with the same well.

**Status.** A sunken pill with muted text. If something is inert, sink it; if it is
pressable, float it. A dead control that looks raised is the worst thing this style can do.

**Chip.** Small, pill shaped, 24px tall, uppercase 11px. The one exception to the
monochrome rule is the answer chip: a black fill with paper text, used once per card.

## Mandatory signals

- The warm paper base, never pure white.
- A single light direction, top left, on every shadow.
- No 1px borders used as the main separator.
- At least one genuinely sunken element on the screen (well, input, active nav).
- A 3 to 5 percent grain over the background so large areas are not plastic.

## Forbidden

- A hue accent, or more than one black fill competing for attention.
- Pure `#fff` surfaces.
- Glass blur, translucency, or colour behind panels.
- Inner and outer shadows on the same element at rest.
- A raised-looking element that does nothing.

## Signature move

The sunken well, and the nav well that travels between icons. Use it once per screen, on
the thing the user is meant to act on.

## Accessibility

Ink on paper is about 13:1. `--muted` is for secondary labels at 12px and up, never for body
copy. Selection changes weight and fill, not only shadow. Focus is a 2px ink ring at 3px
offset. The grain sits under the content and never over text.

## Reference

`~/Projects/repeated-dsa` is built from this file: `static/css/base.css` for the material,
`static/css/pages.css` for the components, `mockup/` for the original specimen.
