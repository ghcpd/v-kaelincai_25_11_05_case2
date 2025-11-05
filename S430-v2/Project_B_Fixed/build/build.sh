#!/usr/bin/env bash
# optional build pipeline: transpile modern JS to target browsers using Babel
set -e
cd "$(dirname "$0")"
npm install
# run transpile from build folder
npm run build

echo "Transpile complete. Check src/ for transpiled files"