#!/bin/bash
set -e

# Aguardar os certificados serem gerados pela CA
while [ ! -f /etc/openvpn/certs/vpn_server.cert.pem ]; do
  echo "Aguardando certificados da CA..."
  sleep 5
done

# Criar dispositivo TUN
mkdir -p /dev/net
if [ ! -c /dev/net/tun ]; then
    mknod /dev/net/tun c 10 200
fi

# Iniciar OpenVPN
openvpn --config /etc/openvpn/server.conf
