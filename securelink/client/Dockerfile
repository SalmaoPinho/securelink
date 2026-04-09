FROM alpine:latest
RUN apk add --no-cache openvpn bash python3 py3-pip py3-cryptography
WORKDIR /etc/openvpn
COPY client.conf .
COPY scripts/ scripts/
RUN chmod +x scripts/*.sh
ENTRYPOINT ["/bin/bash", "scripts/entrypoint.sh"]
