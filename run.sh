#!/bin/bash

set -e

PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"

cd "$PROJECT_DIR"


echo " WebApp Deployment"

echo "[1/4] Checking Docker..."

if ! command -v docker &> /dev/null; then
    echo "Docker is not installed!"
    exit 1
fi

echo "[2/4] Checking Docker Compose..."

docker compose version

echo "[3/4] Building and starting application..."

docker compose up -d --build

echo "[4/4] Checking application status..."

docker compose ps

echo "Deployment completed!"
echo "Application URL: http://localhost:8080"
