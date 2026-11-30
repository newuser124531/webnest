#!/bin/sh
set -eu
cd "$(dirname "$0")"
IMAGE='ghcr.io/sailfishos-open/docker-sailfishos-builder-aarch64:5.2.0.15@sha256:3238a8434d0c678a3865ea38f2e55c78cca1d86e8deb9a07c0603cb314787008'
docker run --rm --platform linux/arm64 \
  -v "$PWD:/source" "$IMAGE" \
  buildrpm -s harbour-webnest.spec
