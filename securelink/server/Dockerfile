FROM alpine:latest
RUN apk add --no-cache openvpn bash
WORKDIR /etc/openvpn
COPY server.conf .
COPY scripts/ scripts/
RUN chmod +x scripts/*.sh
ENTRYPOINT ["/bin/bash", "scripts/entrypoint.sh"]
