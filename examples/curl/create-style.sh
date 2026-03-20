#!/usr/bin/env bash
set -euo pipefail

if [[ -z "${RECRAFT_API_TOKEN:-}" ]]; then
  echo "Set RECRAFT_API_TOKEN before running this script." >&2
  exit 1
fi

REFERENCE_ONE="${1:-reference-1.png}"

curl --silent --show-error \
  --request POST "https://external.api.recraft.ai/v1/styles" \
  --header "Authorization: Bearer ${RECRAFT_API_TOKEN}" \
  --form "style=digital_illustration" \
  --form "file1=@${REFERENCE_ONE}"
