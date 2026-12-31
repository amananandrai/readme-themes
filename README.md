# README Themes

A collection of GitHub profile README themes. Each theme lives in its own folder under [`themes/`](themes).

## Themes

| Theme | Preview | Description |
| --- | --- | --- |
| [Doomsday](themes/doomsday/README.md) | <img src="themes/doomsday/assets/banner.svg" width="320" alt="Doomsday theme banner"> | Dark, neon-green hero banner with animated hero art, section headers, tech-stack icons, project cards and stats. |
| [Arcane Academy](themes/arcane-academy/README.md) | <img src="themes/arcane-academy/assets/banner.svg" width="320" alt="Arcane Academy theme banner"> | Candlelit wizarding-school look: a moonlit lakeside castle, flickering candles on a stone ledge, gold serif lettering, jewel-toned icons and spell-themed section names. |
| [Wayfarer's Road](themes/wayfarers-road/README.md) | <img src="themes/wayfarers-road/assets/banner.svg" width="320" alt="Wayfarer's Road theme banner"> | Epic-fantasy journey at sunset: snowy peaks, a ruined watchtower, a river village and a traveller's camp with a crackling fire. |
| [Primeval Valley](themes/primeval-valley/README.md) | <img src="themes/primeval-valley/assets/banner.svg" width="320" alt="Primeval Valley theme banner"> | Dinosaur expedition at dawn: long-necks in a misty lake, a smoking volcano, gliding pterosaurs and a nest of eggs. |

## Use a theme

There are two ways to use a theme. Both give you the same look, so pick whichever suits you.

| | Static | Automatic |
| --- | --- | --- |
| How it works | Copy the files and edit the README yourself | Fill in one settings file and a GitHub Action builds the rest |
| Themes | All | All (Doomsday needs v1.1, Wayfarer's Road and Primeval Valley need v1.2) |
| Your name in the banner | Edit the banner image yourself | Added for you |
| Best for | Full control over every line | Quick setup and easy updates |

### Option 1: Static

1. Open the theme's folder and copy its `README.md`, plus its `assets/` folder if it has one.
2. Paste them into the repository named after your username (for example `your-username/your-username`). GitHub shows that README on your profile.
3. Replace the name, links, projects and stats with your own.

### Option 2: Automatic

1. Create a repository named after your username (for example `your-username/your-username`), if you don't have one.
2. Copy the contents of [`starter/`](starter) into it, including the `.github` folder.
3. Edit `profile.yml`: set `theme` to `arcane-academy`, `doomsday`, `wayfarers-road` or `primeval-valley`, and add your name, tech, projects and links, then commit. Your profile appears about a minute later.

To change anything afterwards, edit `profile.yml`. The README is rebuilt on every change, and once a day to refresh your DEV posts. If you already had a README, it is kept as `README.backup.md`.

[`examples/full.yml`](examples/full.yml) shows every section in use. Good to know:

- **Tech icons:** use any name from [Simple Icons](https://simpleicons.org). If there is no logo, you get a tile with the first letters. To set the label or link yourself, write `{icon: go, name: Golang, url: https://go.dev}`.
- **Hero picture:** `hero` adds your own picture or GIF below the banner. The automatic Doomsday theme doesn't include the hero animation from the static version.
- **Banner name:** the lettering covers Latin alphabets. For a name in another script, set `banner_name` to a Latin spelling.
- **Stats cards:** these need your own copy of [github-readme-stats](https://github.com/anuraghazra/github-readme-stats). Without one, the cards are left out.

## Working on the generator

```
pip install -r requirements.txt
python build.py --root path/to/a/profile/repo
python -m unittest discover -s tests
```

A theme supports automatic builds when it has a `template/` folder: `theme.yml` (colours, fonts, themed wording), `README.md.j2` (layout), and the `banner.svg`, `icon.svg`, `divider.svg` and `footer.svg` artwork. It can also have a `sections/` folder of heading icons.

## License

Released under the [MIT License](LICENSE). Some included material isn't covered by it:

- **Fonts:** Cinzel, EB Garamond, Orbitron, JetBrains Mono, Almendra, Saira Stencil One and Courier Prime are under the SIL Open Font License. Their license files are in each theme's `template/fonts/` folder.
- **Technology logos:** these are trademarks of their owners.
- **Doomsday hero image:** the characters it depicts belong to their owners. Replace it with your own artwork if you reuse the theme.
