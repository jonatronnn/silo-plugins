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
| [GrabNext](https://github.com/jonatronnn/silo-plugin-grabnext) | Has Sonarr grab the next season when you near the end of the current one. |

## How it works

Each plugin keeps its own code and releases in its own repo, and its release
workflow writes that repo's `catalog.json`. The **Update catalog** workflow
here reads every address in `sources.txt` each hour and merges them into this
repo's `catalog.json`.

To add a plugin, add its `catalog.json` address to `sources.txt` and a row to
the table above.
