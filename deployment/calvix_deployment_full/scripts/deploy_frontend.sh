#!/usr/bin/env bash
set -e

echo "Starting Calvix frontend build..."
cd frontend
npm install
npm run build
