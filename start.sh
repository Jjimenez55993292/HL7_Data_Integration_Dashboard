#!/bin/sh
set -eu

PORT="${PORT:-8080}"
DATA_DIR="${DATA_DIR:-/data}"
DB_PATH="${DB_PATH:-$DATA_DIR/integration_demo.db}"

mkdir -p "$DATA_DIR"

export DATA_DIR
export DB_PATH

exec streamlit run app.py \
  --server.port="$PORT" \
  --server.address=0.0.0.0 \
  --server.headless=true \
  --browser.gatherUsageStats=false
