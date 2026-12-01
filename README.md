# Palate

Six visual styles for a UI, applied one at a time. Name one, or let the agent recommend one
for the product, and it applies the whole system rather than a coat of paint: tokens, type,
depth, components, states and motion.

![Six styles](examples/gallery.png)

| Style | Material | Use for |
|---|---|---|
| **Inkwell** | warm paper, ink, pressed wells | focused tools, study, writing, daily dashboards |
| **Glasshouse** | frosted glass over a colour field | consumer apps, media, launches, nightlife |
| **Blueprint** | drafting paper, hairlines, mono | devtools, infrastructure, docs, data |
| **Ember** | charcoal and amber glow | creative tools, video, gaming, night dashboards |
| **Newsprint** | cream paper, serif, rules | publishing, portfolios, long reads |
| **Clay** | pastel, puffy, soft | wellness, kids, social, onboarding |

The same screen in every style is in [`examples/`](examples/README.md), with the override CSS
that produced the shots.

## Install

Clone it where your harness reads skills. The whole repo is the skill, so `SKILL.md` sits at
the root.

```bash
git clone https://github.com/bhaveshsinghal95182/palate.git ~/.agents/skills/palate
ln -s ~/.agents/skills/palate ~/.claude/skills/palate   # Claude Code
```

If you keep a checkout elsewhere, symlink it into the skills folder instead.

## Use

- `Use palate: Ember on this dashboard.`
- `Which palate style fits a reading app?`
- `This page feels flat. Restyle it.`
- `Apply Glasshouse to the settings screen.`

With no style named, the agent shows the table, recommends one from the job, and asks the
two facts that change the answer: light or dark, dense or spacious.

## What it enforces

- One style per surface. A glass card in a neumorphic page is a mistake, not a blend.
- The token contract first, components second. Leftover colours and radii are how a restyle
  reads as half done.
- Empty, error, loading and disabled states get the style too.
- One signature move per screen, not one per component.
- 4.5:1 body text, 44px targets, a visible focus ring, reduced motion, and a layout that
  survives 390px.

`scripts/contrast.py` checks every foreground and background pair and exits non-zero when one
fails, so the accessibility floor is a command rather than a promise.

## Layout

```
SKILL.md              the skill the agent reads
references/           one file per style: tokens, components, mandatory and forbidden moves
scripts/contrast.py   WCAG contrast for hex pairs
examples/             the gallery, the shots, and the override CSS used to make them
```
