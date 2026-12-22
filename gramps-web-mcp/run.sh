#!/usr/bin/env bash
set -euo pipefail

OPTIONS_FILE="/data/options.json"

export MCP_TRANSPORT="http"
export ASPNETCORE_URLS="http://0.0.0.0:8084"
export MCP_PATH="/mcp"

if [[ -f "${OPTIONS_FILE}" ]]; then
  GRAMPS_API_URL=$(jq -r '.gramps_api_url // empty' "${OPTIONS_FILE}")
  GRAMPS_TREE_ID=$(jq -r '.gramps_tree_id // empty' "${OPTIONS_FILE}")
  GRAMPS_USERNAME=$(jq -r '.gramps_username // empty' "${OPTIONS_FILE}")
  GRAMPS_PASSWORD=$(jq -r '.gramps_password // empty' "${OPTIONS_FILE}")
  GRAMPS_REFRESH_TOKEN=$(jq -r '.gramps_refresh_token // empty' "${OPTIONS_FILE}")
  GRAMPS_READ_ONLY=$(jq -r '.gramps_read_only // false' "${OPTIONS_FILE}")
  MCP_API_KEY=$(jq -r '.mcp_api_key // empty' "${OPTIONS_FILE}")
  MCP_STATELESS=$(jq -r '.mcp_stateless // true' "${OPTIONS_FILE}")
  GRAMPS_LOG_LEVEL=$(jq -r '.gramps_log_level // "Information"' "${OPTIONS_FILE}")

  [[ -n "${GRAMPS_API_URL}" ]] && export GRAMPS_API_URL
  [[ -n "${GRAMPS_TREE_ID}" ]] && export GRAMPS_TREE_ID
  [[ -n "${GRAMPS_USERNAME}" ]] && export GRAMPS_USERNAME
  [[ -n "${GRAMPS_PASSWORD}" ]] && export GRAMPS_PASSWORD
  [[ -n "${GRAMPS_REFRESH_TOKEN}" ]] && export GRAMPS_REFRESH_TOKEN
  [[ -n "${MCP_API_KEY}" ]] && export MCP_API_KEY

  export GRAMPS_READ_ONLY
  export MCP_STATELESS
  export GRAMPS_LOG_LEVEL
fi

if [[ -z "${GRAMPS_TREE_ID:-}" ]]; then
  echo "ERROR: gramps_tree_id must be set in add-on configuration."
  exit 1
fi

echo "=== Starting Gramps Web MCP (Home Assistant add-on) ==="
echo "GRAMPS_API_URL: ${GRAMPS_API_URL:-unset}"
echo "GRAMPS_TREE_ID: ${GRAMPS_TREE_ID}"
echo "ASPNETCORE_URLS: ${ASPNETCORE_URLS}"
echo "MCP_PATH: ${MCP_PATH}"

cd /app
exec dotnet /app/GrampsWeb.Mcp.dll
