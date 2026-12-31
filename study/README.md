# I read 10,000 READMEs

The counting behind [the section in the main README](../README.md). The numbers are in [`results.json`](results.json).

## What was read

- **Repos:** the 10,000 most-starred public repos on GitHub, down to 6,442 stars, on 30 and 31 December 2026. 9,788 had a README the script could find.
- **Profiles:** the profile README (`name/name`) of the 1,000 most-followed personal accounts. 479 had one.

## What was found

| 10,000 repos | |
| :-- | --: |
| Words in total | 18,357,698 |
| Words in a typical README (median) | 865 |
| Have a picture near the top | 70% |
| Have badges | 65% |
| Have a table | 35% |
| Use collapsible sections | 13% |
| Adapt to dark mode | 12% |

| 1,000 developers | |
| :-- | --: |
| No profile README | 521 |
| Open with "hi", "hello", "hey" or 👋 | 242 |
| Use a github-readme-stats card | 110 |
| Have a game you can play | 1 |

## How it was counted

Pattern matching on the README text, so treat these as good estimates. Dark mode means `prefers-color-scheme` appears in the README itself, which misses pictures that adapt on their own. Greetings are matched in the first 600 characters, mostly in English. The one playable profile is [Charles-Chrismann](https://github.com/Charles-Chrismann), found by looking for links that open an issue and checking them by hand, so a game built another way could have been missed.

## Run it again

[`fetch.py`](fetch.py) needs Python and a signed-in [GitHub CLI](https://cli.github.com/):

```sh
python fetch.py out/
```
