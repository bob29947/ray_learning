#!/bin/bash

docker run --rm -it \
  --shm-size=2g \
  -v "$(pwd)":/app \
  ray-dev bash