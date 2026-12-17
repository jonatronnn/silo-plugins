#!/usr/bin/env python3
"""Merge every plugin catalog listed in sources.txt into catalog.json."""
import json
import sys
import urllib.request


def main():
    plugins, seen = [], set()
    for line in open("sources.txt"):
        url = line.strip()
        if not url or url.startswith("#"):
            continue
        with urllib.request.urlopen(url, timeout=30) as res:
            index = json.load(res)
        for entry in index.get("plugins", []):
            plugin_id = entry["manifest"]["plugin_id"]
            if plugin_id in seen:
                sys.exit(f"{plugin_id} is listed by more than one source")
            seen.add(plugin_id)
            plugins.append(entry)
    plugins.sort(key=lambda e: e["manifest"]["plugin_id"])
    with open("catalog.json", "w") as out:
        json.dump({"plugins": plugins}, out, indent=2)
        out.write("\n")
    print(f"catalog.json lists {len(plugins)} plugin(s)")


if __name__ == "__main__":
    main()
