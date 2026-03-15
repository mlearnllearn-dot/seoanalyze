#!/usr/bin/env bash

# Start the FastAPI server (development)
# Usage: ./start.sh

set -e

# Activate virtualenv if available
if [ -f "env/bin/activate" ]; then
  # shellcheck source=/dev/null
  source "env/bin/activate"
fi

# Optional: set ALLOWED_ORIGINS for production dev
# export ALLOWED_ORIGINS="https://example.com"

uvicorn main:app --reload --host 0.0.0.0 --port 8000
