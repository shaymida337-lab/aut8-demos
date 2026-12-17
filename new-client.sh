#!/usr/bin/env bash
# Create the Cloudflare Pages project for a client folder that already exists in clients/<slug>/ (client.json [+ img/]).
# Runs from the AUT8 cloud environment (the Cloudflare token is injected by the network proxy; never stored here).
# Usage: ./new-client.sh <slug> [custom-domain]
set -euo pipefail
SLUG="$1"; DOMAIN="${2:-}"; P="c-$SLUG"
[ -f "clients/$SLUG/client.json" ] || { echo "missing clients/$SLUG/client.json"; exit 1; }
python3 build.py "clients/$SLUG" >/dev/null   # local sanity build
A=$(curl -s https://api.cloudflare.com/client/v4/accounts | python3 -c "import json,sys;print(json.load(sys.stdin)['result'][0]['id'])")
API=https://api.cloudflare.com/client/v4/accounts/$A/pages/projects
curl -s -X POST $API -H 'Content-Type: application/json' -d "{\"name\":\"$P\",\"production_branch\":\"client-kit\",\"build_config\":{\"build_command\":\"python3 build.py clients/$SLUG\",\"destination_dir\":\"clients/$SLUG/site\",\"root_dir\":\"\"},\"source\":{\"type\":\"github\",\"config\":{\"owner\":\"shaymida337-lab\",\"repo_name\":\"aut8-demos\",\"production_branch\":\"client-kit\",\"pr_comments_enabled\":false,\"deployments_enabled\":true,\"production_deployments_enabled\":true,\"preview_deployment_setting\":\"none\",\"path_includes\":[\"clients/$SLUG/*\",\"build.py\"]}}}" | python3 -c "import json,sys;d=json.load(sys.stdin);print('project',d['success'],d['errors'])"
curl -s -X POST "$API/$P/deployments" -F branch=client-kit | python3 -c "import json,sys;d=json.load(sys.stdin);print('first build',d['success'],d['errors'])"
if [ -n "$DOMAIN" ]; then
  curl -s -X POST "$API/$P/domains" -H 'Content-Type: application/json' -d "{\"name\":\"$DOMAIN\"}" | python3 -c "import json,sys;d=json.load(sys.stdin);print('domain',d['success'],d['errors'],(d.get('result') or {}).get('status'))"
  echo "Client DNS: CNAME ${DOMAIN%%.*} -> $P.pages.dev (SSL is issued automatically once DNS resolves)"
fi
echo "Live in ~1 min: https://$P.pages.dev/"
