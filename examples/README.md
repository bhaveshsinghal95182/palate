# Palate examples

The same screen, the Today page from `repeated-dsa` at 390x844, in all six styles. Same
markup, same data, only the style layer changed.

![Six styles](gallery.png)

- [Inkwell](inkwell-today.png) — warm paper, ink, pressed wells
- [Glasshouse](glasshouse-today.png) — frosted glass over a colour field
- [Blueprint](blueprint-today.png) — drafting paper, hairlines, mono
- [Ember](ember-today.png) — charcoal and amber glow
- [Newsprint](newsprint-today.png) — cream paper, serif, rules
- [Clay](clay-today.png) — pastel, puffy, soft

## Inkwell in more states

| Review front | Review back |
|---|---|
| ![Front](inkwell-review-front.png) | ![Back](inkwell-review-back.png) |

![Desktop rail](inkwell-desktop.png)

## How the shots were made

The app's markup and base stylesheet stayed untouched. Each style is one override sheet in
`styles/`, applied by setting `data-style="<name>"` on `<html>`. The sheet does two things:
it sets the token contract, and it overrides the few component rules the tokens cannot
express, such as a translucent panel, a square corner, a serif figure or a puffed shadow.

That is the layering `SKILL.md` asks for, and it is the cheapest way to prove a style
before committing a codebase to it. The sheets are tied to this app's class names, so treat
them as worked examples rather than drop-in CSS.

The Inkwell review and desktop shots come from `mockup/` in the `repeated-dsa` repo; the
Today shots were rendered from the running app with a demo database.
