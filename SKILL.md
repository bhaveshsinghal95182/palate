---
name: palate
description: "Restyle a UI into one named visual style from a fixed set (Inkwell, Glasshouse, Blueprint, Ember, Newsprint, Clay), or recommend one for a product and then implement it all the way through. Use whenever the user wants a UI to look different, asks for a design direction or look and feel, says a page feels flat, generic, ugly or like every other dashboard, wants a theme, restyle, redesign or visual pass, asks what style a product should have, or names any of these styles. Also use before building a new interface, so the style is chosen once and applied consistently instead of drifting screen by screen."
---

# Palate

A style is a set of decisions made once: light, material, type, depth, colour, motion.
The failure mode is not picking the wrong style, it is applying half of one, so the old
material shows through in the corners. Six styles, one at a time, all the way through.

## The six

| Style | Material | Feels like | Use for |
|---|---|---|---|
| **Inkwell** | warm paper, ink, pressed wells | calm, precise, tactile | focused tools, study, writing, dashboards used daily |
| **Glasshouse** | frosted glass over a colour field | atmospheric, premium, social | consumer apps, media, launches, nightlife |
| **Blueprint** | drafting paper, hairlines | exact, technical, trustworthy | devtools, infrastructure, docs, data |
| **Ember** | charcoal and amber glow | warm, nocturnal, cinematic | creative tools, video, gaming, night dashboards |
| **Newsprint** | cream paper, serif, rules | editorial, confident, human | publishing, portfolios, long reads |
| **Clay** | pastel, puffy, soft | friendly, playful, low-stakes | wellness, kids, social, onboarding |

## Choosing

If the user named a style, use it and skip this section.

If the choice is open, recommend one and show the table. One line each, no essay. Picks by
job: a tool used daily for hours wants Inkwell; atmosphere and first impressions want
Glasshouse; precision and trust want Blueprint; night use and creative work want Ember;
when the words are the product, Newsprint; when the product should feel gentle, Clay.
Also ask the two facts that change the answer: light or dark, and dense or spacious.

Never mix two styles. If the request is "glassmorphism but soft like clay", pick the one
that carries the job and say which signal you kept. A glass card in a neumorphic page
reads as a mistake, not a blend.

If the user wants something outside the six, build it with the same token contract, add it
as `references/<name>.md`, and put it in the table. Do not invent a seventh silently.

## Applying a style

1. **Read the style file.** It carries tokens, component rules, mandatory signals and
   forbidden ones. Read only the file you need.
2. **Audit before touching anything.** List every component and every state: default,
   hover, active, selected, disabled, focus, empty, error, loading. Empty and error are
   where a style falls apart, because nobody designs them first.
3. **Tokens first.** Write the token block. Every component reads variables, never
   literals. Restyling component by component before the tokens exist is how leftover
   colours survive.
4. **Pass in this order:** foundation (paper, ink, type) → surfaces (cards, panels) →
   controls (buttons, inputs, chips) → navigation → states → motion.
5. **Strip the old style.** Removing the previous signature matters more than adding the
   new one. A hairline border left in Inkwell, an opaque card left in Glasshouse, a 24px
   radius left in Blueprint, a shadow left in Newsprint, a gradient left in Clay. Grep for
   the old values after the pass.
6. **One signature per screen.** The signature move is the thing people remember. Using
   it on every element turns it into noise. Choose the one place it earns.
7. **Verify.** Screenshot at 390px and 1440px. Run the contrast script on every text and
   background pair. Check 44px targets, a visible focus ring, and reduced motion.
8. **Report.** The style, the signature move, what was removed, and the contrast ratios.
   Three lines, not an essay.

## The token contract

Every style defines the same names, so a component can move between styles without being
rewritten:

```css
--paper --surface --surface-hi
--ink --ink-soft --muted
--accent --accent-ink
--line
--r-sm --r-md --r-lg
--shadow-rest --shadow-sink
--font-display --font-body
--motion
```

`--shadow-sink` may be `none` in styles that have no depth (Blueprint, Newsprint). That is
a decision, not an omission.

## Every style keeps

- Body text at 4.5:1 against its real background, large text at 3:1. Test the pair, not the
  intention.
- 44px touch targets, and a focus ring that belongs to the style rather than the browser
  default.
- One layout that survives 390px. A style that only works at 1440px is a poster.
- `prefers-reduced-motion` respected on every transition that moves something.
- State never carried by shadow alone. Pair it with weight, colour, position or an icon.

## Files

- `references/inkwell.md` — the default, and the reference implementation.
- `references/glasshouse.md`
- `references/blueprint.md`
- `references/ember.md`
- `references/newsprint.md`
- `references/clay.md`
- `scripts/contrast.py` — WCAG ratios for hex pairs.
- `examples/` — the same screen in all six styles, plus the override CSS used for the shots.

The working Inkwell implementation is `~/Projects/repeated-dsa` (`static/css/base.css`,
`static/css/pages.css`, `mockup/`). Read it when the target is Inkwell and you want the
exact values that already shipped.
