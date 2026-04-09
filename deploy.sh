
#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"
mkdir -p assets/specimens
if [ -f assets/antscan-broad-starter.csv ]; then
  python3 build_museum_dataset.py assets/antscan-broad-starter.csv assets/specimens assets/antscan-specimens.json
fi
printf "Ready to deploy. Upload antscan-museum.html and assets/ to a static host.
"
