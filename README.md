# README Themes

A collection of GitHub profile README themes. Each theme lives in its own folder under [`themes/`](themes).

## Themes

| Theme | Preview | Description |
| --- | --- | --- |
| [Doomsday](themes/doomsday/README.md) | <img src="themes/doomsday/assets/banner.svg" width="320" alt="Doomsday theme banner"> | Dark, neon-green hero banner with animated hero art, section headers, tech-stack icons, project cards and stats. |
| [Arcane Academy](themes/arcane-academy/README.md) | <img src="themes/arcane-academy/assets/banner.svg" width="320" alt="Arcane Academy theme banner"> | Candlelit wizarding-school look: a moonlit lakeside castle, flickering candles on a stone ledge, gold serif lettering, jewel-toned icons and spell-themed section names. |

## Use a theme

### Automatic (Arcane Academy)

You write your details in one file and a GitHub Action builds the README, banner and icons for you.

1. Create a repository named after your username (for example `your-username/your-username`), if you don't have one.
2. Copy the contents of [`starter/`](starter) into it, including the `.github` folder.
3. Edit `profile.yml` with your name, tech, projects and links, then commit. Your profile appears about a minute later.

To change anything afterwards, edit `profile.yml`. The README is rebuilt on every change, and once a day to refresh your DEV posts. If you already had a README, it is kept as `README.backup.md`.

[`examples/full.yml`](examples/full.yml) shows every section in use. Good to know:

- **Tech icons:** use any name from [Simple Icons](https://simpleicons.org). If there is no logo, you get a tile with the first letters. To set the label or link yourself, write `{icon: go, name: Golang, url: https://go.dev}`.
- **Banner name:** the lettering covers Latin alphabets. For a name in another script, set `banner_name` to a Latin spelling.
- **Stats cards:** these need your own copy of [github-readme-stats](https://github.com/anuraghazra/github-readme-stats). Without one, the cards are left out.

### By hand (any theme)

1. Open the theme's folder and copy its `README.md`, plus its `assets/` folder if it has one.
2. Paste them into your `your-username/your-username` repository.
3. Replace the name, links, projects and stats with your own.

## Working on the generator

```
pip install -r requirements.txt
python build.py --root path/to/a/profile/repo
python -m unittest discover -s tests
```

A theme supports automatic builds when it has a `template/` folder: `theme.yml` (colours, fonts, themed wording), `README.md.j2` (layout), and the `banner.svg`, `icon.svg`, `divider.svg` and `footer.svg` artwork.
