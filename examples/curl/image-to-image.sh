#!/usr/bin/env bash
set -euo pipefail

if [[ -z "${RECRAFT_API_TOKEN:-}" ]]; then
  echo "Set RECRAFT_API_TOKEN before running this script." >&2
  exit 1
fi

INPUT_FILE="${1:-input.png}"

curl --silent --show-error \
  --request POST "https://external.api.recraft.ai/v1/images/imageToImage" \
  --header "Authorization: Bearer ${RECRAFT_API_TOKEN}" \
  --form "image=@${INPUT_FILE}" \
  --form "prompt=Turn this into a clean winter product campaign shot" \
  --form "strength=0.25" \
  --form "model=recraftv3" \
  --form "response_format=url"
