#!/usr/bin/env bash
set -euo pipefail

OPTIONS_FILE="/data/options.json"

export PORT=8080
export LISTEN_ADDRESS="::"
export DATABASE_PATH="/data/crosspoint.db"

if [[ -f "${OPTIONS_FILE}" ]]; then
  REGISTRATION_DISABLED=$(jq -r '.registration_disabled // false' "${OPTIONS_FILE}")
  TOKEN_ENC_KEY=$(jq -r '.token_enc_key // empty' "${OPTIONS_FILE}")
  ALLOW_HTTP_LOCALHOST=$(jq -r '.allow_http_localhost // true' "${OPTIONS_FILE}")
  TRUST_PROXY=$(jq -r '.trust_proxy // false' "${OPTIONS_FILE}")
  GOOGLE_BOOKS_API_KEY=$(jq -r '.google_books_api_key // empty' "${OPTIONS_FILE}")

  export REGISTRATION_DISABLED
  export ALLOW_HTTP_LOCALHOST
  export TRUST_PROXY

  if [[ -n "${TOKEN_ENC_KEY}" ]]; then
    export TOKEN_ENC_KEY
  fi
  if [[ -n "${GOOGLE_BOOKS_API_KEY}" ]]; then
    export GOOGLE_BOOKS_API_KEY
  fi
fi

# Ensure /data exists and is owned by node
mkdir -p /data
chown -R node:node /data
chmod 775 /data

echo "=== Starting CrossPoint Sync (Home Assistant add-on) ==="
echo "PORT: ${PORT}"
echo "DATABASE_PATH: ${DATABASE_PATH}"
echo "REGISTRATION_DISABLED: ${REGISTRATION_DISABLED:-false}"

cd /app
exec su-exec node node dist/index.js
