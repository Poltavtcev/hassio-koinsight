# https://developers.home-assistant.io/docs/add-ons/configuration#add-on-dockerfile
#
# Upstream: https://github.com/crosspoint-reader/crosspoint-sync
# Image publishes linux/amd64 + linux/arm64 (matches HA aarch64 / amd64).
ARG CROSSPOINT_SYNC_VERSION=0.5.1

FROM ghcr.io/crosspoint-reader/crosspoint-sync:${CROSSPOINT_SYNC_VERSION}

LABEL org.opencontainers.image.title="Home Assistant Add-on: CrossPoint Sync"
LABEL org.opencontainers.image.description="CrossPoint Sync server from GHCR — Rebuild the add-on to pull a newer upstream image."
LABEL org.opencontainers.image.source="https://github.com/Poltavtcev/hassio-koinsight"
LABEL org.opencontainers.image.licenses="MIT"

USER root

RUN apk add --no-cache bash jq curl su-exec

COPY run.sh /run.sh
RUN chmod +x /run.sh

ENTRYPOINT ["/run.sh"]
