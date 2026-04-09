#!/bin/bash
set -e

# CLIENT_NAME deve ser passado como variável de ambiente
if [ -z "$CLIENT_NAME" ]; then
  echo "ERRO: CLIENT_NAME não definido."
  exit 1
fi

# Aguardar os certificados serem gerados pela CA
while [ ! -f /etc/openvpn/certs/${CLIENT_NAME}.cert.pem ]; do
  echo "Aguardando certificado para $CLIENT_NAME..."
  sleep 5
done

# Copiar os certificados para nomes fixos esperados pelo client.conf
cp /etc/openvpn/certs/${CLIENT_NAME}.cert.pem /etc/openvpn/certs/client.cert.pem
cp /etc/openvpn/certs/${CLIENT_NAME}.key.pem /etc/openvpn/certs/client.key.pem

# Criar dispositivo TUN
mkdir -p /dev/net
if [ ! -c /dev/net/tun ]; then
    mknod /dev/net/tun c 10 200
fi

# Iniciar OpenVPN em background
openvpn --config /etc/openvpn/client.conf &

# Aguardar a interface tun0 subir
until ip addr show dev tun0 > /dev/null 2>&1; do
  echo "Aguardando interface tun0 para $CLIENT_NAME..."
  sleep 2
done

echo "VPN conectada com sucesso em $CLIENT_NAME!"

# Manter o contêiner vivo ou iniciar a app Python aqui se necessário
tail -f /dev/null
