FROM alpine:latest
RUN apk add --no-cache openssl bash
WORKDIR /ca
COPY openssl.cnf .
COPY scripts/ scripts/
RUN chmod +x scripts/*.sh
ENTRYPOINT ["/bin/bash", "scripts/init_ca.sh"]
