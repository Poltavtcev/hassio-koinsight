#!/usr/bin/env bash
set -euo pipefail

OPTIONS_FILE="/data/options.json"

export SDASH_PORT=8787
export SDASH_DATA=/data

if [[ -f "${OPTIONS_FILE}" ]]; then
  SDASH_KEY=$(jq -r '.sdash_key // empty' "${OPTIONS_FILE}")
  SDASH_WEATHER_TTL=$(jq -r '.sdash_weather_ttl // 1800' "${OPTIONS_FILE}")
  SDASH_LOG=$(jq -r '.sdash_log // "INFO"' "${OPTIONS_FILE}")

  export SDASH_KEY
  export SDASH_WEATHER_TTL
  export SDASH_LOG
fi

if [[ -z "${SDASH_KEY:-}" ]] || [[ ${#SDASH_KEY} -lt 12 ]]; then
  echo "ERROR: sdash_key must be set in add-on configuration and be at least 12 characters long."
  exit 1
fi

mkdir -p /data

echo "=== Starting Sleep Dashboard (Home Assistant add-on) ==="
echo "SDASH_PORT: ${SDASH_PORT}"
echo "SDASH_WEATHER_TTL: ${SDASH_WEATHER_TTL:-1800}"
echo "SDASH_LOG: ${SDASH_LOG:-INFO}"

cd /app
exec python3 -m sleepdash
