# Clay

Soft, pressed shapes on a pale field. Everything looks moulded from the same piece of clay:
large radii, a light inner top edge and a coloured outer shadow below. Friendly without
being childish, which is a narrow line.

## Use it when

- The product should lower the stakes: wellness, habits, kids, social, onboarding, simple
  consumer tools.
- The interface is mostly one decision per screen and can afford generous padding.
- A little playfulness is on brand and the audience is not at work.

Avoid it for data-dense tools, admin surfaces, finance and anything where softness reads as
unreliability. Also avoid it when the user has said the shadows feel confused: Clay puts an
inner and an outer shadow on the same element on purpose, which is exactly the thing Inkwell
forbids.

## Tokens

```css
:root {
  --paper: #eef2f9;
  --surface: #f8fafd;
  --surface-hi: #ffffff;
  --ink: #252a36;
  --ink-soft: #4b5261;
  --muted: #5f6b7f;
  --accent: #6f5bd6;
  --accent-ink: #ffffff;
  --accent-2: #ff9b8a;
  --line: rgba(37, 42, 54, 0.08);

  --r-sm: 18px;
  --r-md: 26px;
  --r-lg: 34px;
  --r-xl: 44px;

  --puff:
    inset 0 6px 12px rgba(255, 255, 255, 0.9),
    inset 0 -6px 12px rgba(37, 42, 54, 0.08),
    0 18px 30px -18px rgba(37, 42, 54, 0.35);
  --puff-sm:
    inset 0 3px 6px rgba(255, 255, 255, 0.85),
    inset 0 -3px 6px rgba(37, 42, 54, 0.07),
    0 10px 18px -12px rgba(37, 42, 54, 0.3);
  --shadow-rest: var(--puff-sm);
  --shadow-sink: inset 0 8px 16px rgba(37, 42, 54, 0.12), inset 0 -3px 6px rgba(255, 255, 255, 0.6);

  --font-display: "Geist", system-ui, sans-serif;
  --font-body: "Geist", system-ui, sans-serif;
  --motion: cubic-bezier(0.34, 1.56, 0.64, 1);
}
```

Two pastels are allowed: one primary, one for a secondary state. More than two and it turns
into a toy box.

## Type

Geist, or a rounded grotesque if the brand has one. Display 34 to 56px, weight 600, tracking
-0.02em. Body 16px, line height 1.5. Labels 12px, weight 600, no uppercase; soft styles
should not shout. Avoid very light weights, they vanish against pastel.

## Clay

The material is the shadow, so get it right once and reuse it:

```css
.clay {
  border-radius: var(--r-lg);
  background: linear-gradient(180deg, var(--surface-hi), var(--surface));
  box-shadow: var(--puff);
}
```

The top inset is a wide, soft white, not a 1px highlight. The bottom outer shadow is
coloured, not black: take the accent and drop its alpha rather than using grey. A black
shadow under pastel looks dirty.

## Components

**Button.** Radius 26px, `--puff-sm`, bold label. Pressing swaps to `--shadow-sink` and
moves down 2px, like a thumb into dough. The primary uses the accent fill and a coloured
shadow at 30 percent alpha.

**Card.** Radius 34px, `--puff`, padding 24px. Cards should feel thick: 20px or more of
padding, and never a 1px border.

**Input.** A pressed well inside the card: `--shadow-sink`, radius 20px, 52px tall. The
placeholder is `--muted`, the value `--ink`.

**Navigation.** A floating dock or a rounded tab bar, radius 28px, `--puff-sm`, with the
active item as a raised accent-tinted pill. Icons can be filled rather than stroked.

**Status.** A soft pill tinted with the state colour at 15 percent, text at full strength.
No borders, no dots if a word will do.

## Mandatory signals

- Radii of 24px or more on every surface.
- The puffy double shadow: light inner top, coloured outer bottom, on the same element.
- Pale, low-contrast backgrounds.
- At least one accent-tinted shadow.
- Generous padding; nothing touches an edge.

## Forbidden

- Sharp or 8px corners.
- Black, pure white, or heavy grey shadows.
- Flat surfaces with no inner light.
- Dense tables and 12px text.
- Hairline borders as separators.

## Signature move

A large clay card with an accent-tinted shadow and one raised, thumb-sized primary button.
Once per screen; if every card puffs, the page looks inflated.

## Accessibility

Dark text on pastel, never white on pastel. `#252a36` on `#eef2f9` is about 12:1; the muted
grey is for 12px labels only. The soft shadows cannot be the only state signal, so pair the
pressed state with a 2px move and a fill change. Focus is a 2px accent ring at 3px offset,
which is the one hard edge in the system.
