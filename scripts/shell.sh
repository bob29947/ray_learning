#!/bin/bash

docker run --rm -it \
  --shm-size=4g \
  -v "$(pwd)":/app \
  ray-dev bash