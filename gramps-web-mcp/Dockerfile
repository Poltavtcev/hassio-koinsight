ARG GRAMPS_MCP_VERSION=2.12.1

FROM ghcr.io/scormave/gramps-web-mcp:${GRAMPS_MCP_VERSION} AS upstream

FROM mcr.microsoft.com/dotnet/aspnet:10.0

RUN apt-get update \
  && apt-get install -y --no-install-recommends jq \
  && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY --from=upstream /app /app

ENV MCP_TRANSPORT=http
ENV ASPNETCORE_URLS=http://0.0.0.0:8084
ENV MCP_PATH=/mcp

COPY run.sh /run.sh
RUN chmod +x /run.sh

ENTRYPOINT ["/run.sh"]
