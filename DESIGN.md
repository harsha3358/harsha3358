# How this profile works

Every graphic is an SVG drawn by code in [`bloodline/`](bloodline), written in the [Blood language](https://blood-lang.org/). GitHub shows README SVGs as plain images with no JavaScript, so all motion is CSS inside each file.

## The tricks

- **The torn README** is one drawing used twice, each copy clipped to one side of the same jagged line.
- **The game has no server.** You always move first and Gary always answers the same way, so only 233 positions can ever appear. Each one is a page in [`play/`](play) whose free squares link to the next page. A test follows every move you could make and checks that Gary never loses.
- **The chat has no server either.** Each answer is a page in [`talk/`](talk) that links to the next questions. A test checks that every answer can be reached and none is a dead end.
- **Gary** is one function, `gary(mood)`, with five moods. In the hero he changes face and line every 4.5 seconds.
- **The study** is real. See [how it was counted](study/README.md).
- **Project cards** each play a six-second demo. The demos are illustrations, not recordings.
- **Phones** get their own layouts (`-sm.svg`), except the project cards, which stack in one column.
- **Reduced motion** is respected: visitors who ask for less motion get still pictures.

## The code

| File | Draws |
| :-- | :-- |
| `toon.blood` | Gary, speech bubbles, headings and buttons |
| `hero.blood` | The README that gets torn in half |
| `review.blood` | The performance review |
| `study.blood` | 1,000 developers as dots |
| `comic.blood` | How I build, in five panels |
| `chase.blood` | Gary and the contribution snake |
| `laptop.blood` | The sticker laptop |
| `game.blood` | The game's rules, Gary's moves and all 233 pages |
| `talk.blood` | Everything Gary can say, and his chat pages |
| `projects.blood`, `stats.blood`, `theme.blood` | Project demos and the contribution city |

## Draw it yourself

Install [Blood](https://blood-lang.org/) 0.0.28, then from `bloodline/`:

```sh
blood run bloodline.main              # every graphic, game page and chat page
sh stats.sh                           # fetch public activity (needs the GitHub CLI)
blood run bloodline.main -- stats     # the contribution city
blood test
```

The contribution city is redrawn daily by [`stats.yml`](.github/workflows/stats.yml). The snake is drawn by [Platane/snk](https://github.com/Platane/snk), and the 3D calendar idea comes from [github-profile-3d-contrib](https://github.com/yoshi389111/github-profile-3d-contrib).
