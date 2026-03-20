#!/usr/bin/env bash
set -euo pipefail

if [[ -z "${RECRAFT_API_TOKEN:-}" ]]; then
  echo "Set RECRAFT_API_TOKEN before running this script." >&2
  exit 1
fi

curl --silent --show-error \
  --request GET "https://external.api.recraft.ai/v1/users/me" \
  --header "Authorization: Bearer ${RECRAFT_API_TOKEN}"
