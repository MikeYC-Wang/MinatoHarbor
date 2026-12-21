# MinatoHarbor · 港町建設記録

> **Every contribution builds a harbor.**

[繁體中文](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

<div align="center">
<a href="https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-auto-animated.svg"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./profile-hud-dark.svg">
  <img width="100%" src="./profile-hud-light.svg" alt="Minato Harbor — Keelung, Taiwan">
</picture></a>
</div>

The embedded map is static for smoother scrolling. Watch the animation separately: [Morning Harbor](https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-light-animated.svg) · [Harbor Lights](https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-dark-animated.svg).

MinatoHarbor turns a year of GitHub activity into a Keelung harbor map. One date occupies one lot. The compass shows raw annual counts with independently normalized axes. Language rings show byte shares across eligible public repositories, excluding forks and archives by default. Both streaks cover the calendar window. Stars and repository totals include all owned public repositories.

## Generate and embed

Use Python 3.11+ and a public-read GitHub token supplied via `GH_PAT` or `GITHUB_TOKEN`. Set `HUD_USERNAME` to override the local account.

```sh
python -m pip install -r src/requirements.txt
python -m unittest discover -s tests
python src/generate_hud.py
```

On a fork, enable **MinatoHarbor Updater** and run it manually once. It uses the repository owner or the `HUD_USERNAME` Actions variable, runs daily at 16:00 UTC, and needs `contents: write`. If necessary, supply `GH_PAT` as an Actions secret for API reads only.

Customize [branding, buildings and animation](src/config.py), [morning colors](src/light.json) or [night colors](src/dark.json). Set `ANIMATED = False` for static output. See the [responsive profile snippet](README.md#github-profile-引用) for both themes and mobile layouts. The original `profile-hud.svg` still serves the dark desktop image.

[MIT](LICENSE) · Original SVG illustrations, no external image service.
