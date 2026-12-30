# How this profile works

Every graphic in the README is an SVG drawn by code in [`bloodline/`](bloodline), written in the [Blood language](https://blood-lang.org/). GitHub shows README SVGs as plain images with no JavaScript, so all motion is CSS inside each file.

## The design

- **Colour carries meaning.** Violet is AI, cyan is data and pink marks peaks, on deep navy.
- **The 3D core** is about 250 dots. Each one only slides sideways, eased like a cosine, while its brightness follows its depth. Together they read as a rotating sphere.
- **The pipeline and the skyline** are isometric blocks from one helper, `prism`, and one tower routine.
- **Project cards** each play a six-second demo of what the product does. The demos are illustrations, not recordings.
- **Phones** get their own layouts (`-sm.svg`), except the project cards, which stack in one column.
- **Reduced motion** is respected: animation stops for visitors who ask for that.

## The code

| File | Draws |
| :-- | :-- |
| `theme.blood` | Colours, text, wires, flowing dots and the SVG wrapper |
| `hero.blood` | The rotating core and its data feeds |
| `about.blood` | The model card |
| `iso.blood` | 3D blocks and the pipeline |
| `projects.blood` | Project demos |
| `tools.blood` | The moving logo wall |
| `stats.blood` | The contribution skyline |

## Draw it yourself

Install [Blood](https://blood-lang.org/) 0.0.28, then from `bloodline/`:

```sh
blood run bloodline.main              # every static graphic
sh stats.sh                           # fetch public activity (needs the GitHub CLI)
blood run bloodline.main -- stats     # the skyline
blood test
```

The skyline is redrawn daily by [`stats.yml`](.github/workflows/stats.yml).

## Ideas from

[github-profile-3d-contrib](https://github.com/yoshi389111/github-profile-3d-contrib) for the 3D calendar, [Andrew6rant](https://github.com/Andrew6rant/Andrew6rant) for the terminal feel, [simonw](https://github.com/simonw/simonw) for the self-updating page, [lowlighter/metrics](https://github.com/lowlighter/metrics) for dense data panels, [readme-typing-svg](https://github.com/DenverCoder1/readme-typing-svg) for text that arrives line by line, and [Platane/snk](https://github.com/Platane/snk), which draws the snake. All drawing code here was written for this profile.
