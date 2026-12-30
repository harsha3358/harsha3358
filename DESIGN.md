# How this profile works

Every graphic in the README is an SVG drawn by code in [`bloodline/`](bloodline), written in the [Blood language](https://blood-lang.org/). GitHub shows README SVGs as plain images with no JavaScript, so all motion is CSS inside each file.

## The design: Golden Hour

The page is one evening. It opens at sunset and gets darker as you scroll, so the violet project cards and contribution city arrive after dark. The sun in each heading moves along the horizon and becomes a moon.

- **The hero** spells HARSHA in blocks. Each letter is seven numbers, one per row. The reflection is the same drawing mirrored across its sloping base with one matrix.
- **How I build** follows one made-up row of messy data until it answers a question.
- **The tools** are four constellations.
- **Project cards** each play a six-second demo. The demos are illustrations, not recordings.
- **Phones** get their own layouts (`-sm.svg`), except the project cards, which stack in one column.
- **Reduced motion** is respected: animation stops for visitors who ask for that.

## The code

| File | Draws |
| :-- | :-- |
| `theme.blood` | Night colours, text, wires, flowing dots and the SVG wrapper |
| `dusk.blood` | Sunset colours and the section headings |
| `hero.blood` | The block city, sun and water |
| `about.blood` | The tiles and the metro line |
| `story.blood` | One row of data, start to finish |
| `projects.blood` | Project demos |
| `tools.blood` | The constellations |
| `stats.blood` | The contribution city |
| `night.blood` | The midnight contact scene |

## Draw it yourself

Install [Blood](https://blood-lang.org/) 0.0.28, then from `bloodline/`:

```sh
blood run bloodline.main              # every static graphic
sh stats.sh                           # fetch public activity (needs the GitHub CLI)
blood run bloodline.main -- stats     # the contribution city
blood test
```

The contribution city is redrawn daily by [`stats.yml`](.github/workflows/stats.yml).

## Ideas from

[github-profile-3d-contrib](https://github.com/yoshi389111/github-profile-3d-contrib) for the 3D calendar, [simonw](https://github.com/simonw/simonw) for the self-updating page, and [Platane/snk](https://github.com/Platane/snk), which draws the snake. All drawing code here was written for this profile.
