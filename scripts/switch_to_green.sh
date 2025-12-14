#!/usr/bin/env bash
set -e

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT_DIR"

cp nginx/upstreams/green.conf nginx/upstreams/active.conf
docker exec ml-lb nginx -s reload

curl -fsS http://localhost:8092/health
echo
