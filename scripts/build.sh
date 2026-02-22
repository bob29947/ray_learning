#!/bin/bash

#stop if any command fails
set -e

echo "Building Docker image..."
docker build -t ray-dev .
echo "Build complete."

#chmod +x [file name] to make it a command
