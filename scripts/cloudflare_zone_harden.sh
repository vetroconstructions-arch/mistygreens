#!/usr/bin/env bash
# scripts/cloudflare_zone_harden.sh
# Programmatically configures Cloudflare zone settings for paranjapetownship.com
# using the documented Cloudflare REST API v4.
#
# Required environment variables:
#   CLOUDFLARE_API_TOKEN   Token with Zone:Edit, DNS:Edit, Bot Management:Edit, Dynamic Redirect:Edit
#   CLOUDFLARE_ZONE_ID     Zone ID for paranjapetownship.com
#
# Optional:
#   ADD_EMAIL_DENY_RECORDS=1   Also add SPF (v=spf1 -all) & DMARC (p=reject) if you do NOT send email from this domain.
#
# Usage:
#   export CLOUDFLARE_API_TOKEN="your_token"
#   export CLOUDFLARE_ZONE_ID="your_zone_id"
#   bash scripts/cloudflare_zone_harden.sh

set -euo pipefail

: "${CLOUDFLARE_API_TOKEN:?Error: set CLOUDFLARE_API_TOKEN first}"
: "${CLOUDFLARE_ZONE_ID:?Error: set CLOUDFLARE_ZONE_ID first}"

API="https://api.cloudflare.com/client/v4"
AUTH_HEADER="Authorization: Bearer ${CLOUDFLARE_API_TOKEN}"

echo "==> 1. Verifying Cloudflare API token..."
curl -fsS -H "${AUTH_HEADER}" "${API}/user/tokens/verify" | python3 -c "import sys,json; d=json.load(sys.stdin); print('  Token status:', d.get('result',{}).get('status'), 'success=', d.get('success'))"

echo "==> 2. Disabling Cloudflare Managed robots.txt (Bot Management)..."
curl -sS -X PUT -H "${AUTH_HEADER}" -H "Content-Type: application/json" \
  "${API}/zones/${CLOUDFLARE_ZONE_ID}/bot_management" \
  --data '{"enable_js":false,"is_robots_txt_managed":false}' | \
  python3 -c "import sys,json; d=json.load(sys.stdin); print('  bot_management success=', d.get('success'), 'errors=', d.get('errors'))"

echo "==> 3. Enabling DNSSEC..."
curl -sS -X PATCH -H "${AUTH_HEADER}" -H "Content-Type: application/json" \
  "${API}/zones/${CLOUDFLARE_ZONE_ID}/dnssec" \
  --data '{"status":"active"}' | \
  python3 -c "import sys,json; d=json.load(sys.stdin); r=d.get('result',{}); print('  dnssec success=', d.get('success'), 'status=', r.get('status'), 'ds=', r.get('ds'), 'errors=', d.get('errors'))"

echo "==> 4. Ensuring single-hop Redirect Rule: paranjapetownship.com/* -> https://www.paranjapetownship.com/*"
curl -sS -X PUT -H "${AUTH_HEADER}" -H "Content-Type: application/json" \
  "${API}/zones/${CLOUDFLARE_ZONE_ID}/rulesets/phases/http_request_dynamic_redirect/entrypoint" \
  --data '{
    "rules": [
      {
        "action": "redirect",
        "action_parameters": {
          "from_value": {
            "status_code": 301,
            "target_url": {
              "expression": "concat(\"https://www.paranjapetownship.com\", http.request.uri.path)"
            },
            "preserve_query_string": true
          }
        },
        "expression": "(http.host eq \"paranjapetownship.com\")",
        "description": "Single-hop canonical 301 redirect from apex to www",
        "enabled": true
      }
    ]
  }' | \
  python3 -c "import sys,json; d=json.load(sys.stdin); print('  redirect_rule success=', d.get('success'), 'errors=', d.get('errors'))"

if [[ "${ADD_EMAIL_DENY_RECORDS:-0}" == "1" ]]; then
  echo "==> 5. Adding anti-spoofing SPF & DMARC TXT records..."
  curl -sS -X POST -H "${AUTH_HEADER}" -H "Content-Type: application/json" \
    "${API}/zones/${CLOUDFLARE_ZONE_ID}/dns_records" \
    --data '{"type":"TXT","name":"paranjapetownship.com","content":"v=spf1 -all","ttl":3600}' | \
    python3 -c "import sys,json; d=json.load(sys.stdin); print('  SPF success=', d.get('success'), 'errors=', d.get('errors'))"
  curl -sS -X POST -H "${AUTH_HEADER}" -H "Content-Type: application/json" \
    "${API}/zones/${CLOUDFLARE_ZONE_ID}/dns_records" \
    --data '{"type":"TXT","name":"_dmarc.paranjapetownship.com","content":"v=DMARC1; p=reject;","ttl":3600}' | \
    python3 -c "import sys,json; d=json.load(sys.stdin); print('  DMARC success=', d.get('success'), 'errors=', d.get('errors'))"
else
  echo "==> 5. Skipped SPF/DMARC (set ADD_EMAIL_DENY_RECORDS=1 if you do not send email from @paranjapetownship.com)."
fi

echo "==> 6. Verifying live robots.txt (first 25 lines)..."
curl -fsS "https://www.paranjapetownship.com/robots.txt" | head -n 25 || true
echo "==> Done."
