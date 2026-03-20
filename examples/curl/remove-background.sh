#!/usr/bin/env bash
set -euo pipefail

if [[ -z "${RECRAFT_API_TOKEN:-}" ]]; then
  echo "Set RECRAFT_API_TOKEN before running this script." >&2
  exit 1
fi

INPUT_FILE="${1:-input.png}"

curl --silent --show-error \
  --request POST "https://external.api.recraft.ai/v1/images/removeBackground" \
  --header "Authorization: Bearer ${RECRAFT_API_TOKEN}" \
  --form "file=@${INPUT_FILE}" \
  --form "response_format=url"
