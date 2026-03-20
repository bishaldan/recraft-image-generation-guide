#!/usr/bin/env bash
set -euo pipefail

if [[ -z "${RECRAFT_API_TOKEN:-}" ]]; then
  echo "Set RECRAFT_API_TOKEN before running this script." >&2
  exit 1
fi

curl --silent --show-error \
  --request POST "https://external.api.recraft.ai/v1/images/generations" \
  --header "Authorization: Bearer ${RECRAFT_API_TOKEN}" \
  --header "Content-Type: application/json" \
  --data '{
    "prompt": "Minimal packaging design for a sparkling water can, clean studio lighting, premium consumer brand",
    "model": "recraftv4",
    "size": "1024x1024",
    "n": 1,
    "response_format": "url"
  }'
