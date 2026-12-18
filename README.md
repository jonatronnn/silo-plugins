# Silo plugins

The catalog of my plugins for [Silo](https://github.com/Silo-Server/silo-server).

## Add it to Silo

In Silo, go to **Settings > Plugins > Add repository** and paste:

```
https://raw.githubusercontent.com/jonatronnn/silo-plugins/main/catalog.json
```

Every plugin listed here then shows up in Silo's plugin catalog, and Silo
offers new releases as updates.

## Plugins

| Plugin | What it does |
| --- | --- |
| [Extra Ratings](https://github.com/jonatronnn/silo-extra-ratings) | Adds Metacritic, Letterboxd and Trakt ratings to movies and shows. |
| [GrabNext](https://github.com/jonatronnn/silo-grabnext) | Has Sonarr grab the next season when you near the end of the current one. |

## Userscript

[**Silo Rating Icons**](https://github.com/jonatronnn/silo-rating-icons)
swaps the plain-text ratings in the Silo web player ("IMDb 8.5", "RT 93%")
for each site's logo, and adds the ratings past Silo's three-per-title limit,
including the Metacritic, Letterboxd and Trakt scores from Extra Ratings. It
has a settings panel for icon style and size per rating, plus optional badges
(Certified Fresh, Verified Hot, Metacritic Must-See, IMDb Top 250 rank).

It runs in your browser, not in Silo, so it isn't in the catalog. Install
[Tampermonkey](https://www.tampermonkey.net), then open
[silo-rating-icons.user.js](https://raw.githubusercontent.com/jonatronnn/silo-rating-icons/main/silo-rating-icons.user.js)
and click **Install**. It updates itself. It only changes the web player, not
the Android, Apple or Roku apps.

## How it works

Each plugin keeps its own code and releases in its own repo, and its release
workflow writes that repo's `catalog.json`. The **Update catalog** workflow
here reads every address in `sources.txt` each hour and merges them into this
repo's `catalog.json`.

To add a plugin, add its `catalog.json` address to `sources.txt` and a row to
the table above.
