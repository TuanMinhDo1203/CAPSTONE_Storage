#!/usr/bin/env bash
set -euo pipefail
umask 077
cd /ABSOLUTE/PATH/unofficial-overleaf-mcp-server
exec node build/index.js
