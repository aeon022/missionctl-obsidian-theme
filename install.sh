#!/bin/bash
# Installiert das Theme in alle in Obsidian registrierten Vaults (nicht aktiviert).
set -euo pipefail
cd "$(dirname "$0")"
python3 -c "import json,os;[print(v['path']) for v in json.load(open(os.path.expanduser('~/Library/Application Support/obsidian/obsidian.json')))['vaults'].values()]" |
while IFS= read -r v; do
  d="$v/.obsidian/themes/missionctl"; mkdir -p "$d"; cp theme.css manifest.json "$d/"
  # nightshift = missionctl + gedämpfter Nachtmodus
  d="$v/.obsidian/themes/nightshift"; mkdir -p "$d"; cat theme.css nightshift/overrides.css > "$d/theme.css"; cp nightshift/manifest.json "$d/"; echo "→ $v"
done
echo "Aktivieren: Einstellungen → Darstellung → Themes → missionctl oder nightshift"
