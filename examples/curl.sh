#!/usr/bin/env bash
set -euo pipefail

# 1) Read the committed window sample (no token required)
curl -fsSL https://raw.githubusercontent.com/Openspace-ea/AOE-Orbit-Data/main/data/latest.json | head -c 600
echo

# 2) Query the SpaceMapper AOE API with YOUR OWN token from SpaceMapper (see docs/access.md)
: "${SPACEMAPPER_TOKEN:?export SPACEMAPPER_TOKEN first}"
curl -fsSL \
  -H "Authorization: Bearer ${SPACEMAPPER_TOKEN}" \
  "https://spacemapper.cn/cgi/orbital/aoe/list?channel=KY&lastUpdate=7&format=json" | head -c 600
echo
