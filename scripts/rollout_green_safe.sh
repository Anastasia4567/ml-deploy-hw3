#!/usr/bin/env bash
set -e

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT_DIR"

echo "Check green directly"
curl -fsS http://localhost:8082/health > /dev/null

echo "Switch traffic to green"
cp nginx/upstreams/green.conf nginx/upstreams/active.conf
docker exec ml-lb nginx -s reload

echo "Check LB after switch"
health=$(curl -fsS http://localhost:8092/health)
echo "$health"

echo "$health" | grep -q '"version":"v1.1.0"' || {
  echo "Green is not active, rollback"
  cp nginx/upstreams/blue.conf nginx/upstreams/active.conf
  docker exec ml-lb nginx -s reload
  exit 1
}

echo "Rollout ok"
