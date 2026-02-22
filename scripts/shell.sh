#!/bin/bash

# Get directory where this script lives
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Project root is one level up from scripts/
PROJECT_ROOT="$( dirname "$SCRIPT_DIR" )"

docker run --rm -it \
  --shm-size=4g \
  --cpuset-cpus="0-3" \
  -v "$PROJECT_ROOT":/app \
  ray-dev bash