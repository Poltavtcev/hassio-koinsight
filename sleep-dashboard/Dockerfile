FROM python:3.12-alpine

ARG SLEEP_DASHBOARD_REPO=https://github.com/Okalash/sleep-dashboard.git
ARG SLEEP_DASHBOARD_VERSION=0.1.1

RUN apk add --no-cache git bash jq curl \
  && git clone --depth 1 --branch "v${SLEEP_DASHBOARD_VERSION}" "${SLEEP_DASHBOARD_REPO}" /tmp/repo \
  && mkdir -p /app /data \
  && cp -r /tmp/repo/server/sleepdash /app/sleepdash \
  && cp /tmp/repo/server/requirements.txt /app/requirements.txt \
  && rm -rf /tmp/repo \
  && pip install --no-cache-dir -r /app/requirements.txt

WORKDIR /app

ENV SDASH_PORT=8787
ENV SDASH_DATA=/data

COPY run.sh /run.sh
RUN chmod +x /run.sh

ENTRYPOINT ["/run.sh"]
