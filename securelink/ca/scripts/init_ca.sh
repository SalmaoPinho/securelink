#!/bin/bash
set -e

mkdir -p pki/{certs,crl,newcerts,private}
touch pki/index.txt
echo 1000 > pki/serial

# 1. Gerar CA Raiz (Curva P-256)
if [ ! -f pki/private/ca.key.pem ]; then
    echo "Gerando Root CA..."
    openssl ecparam -name prime256v1 -genkey -noout -out pki/private/ca.key.pem
    openssl req -config openssl.cnf -key pki/private/ca.key.pem \
        -new -x509 -days 7300 -sha256 -extensions v3_ca \
        -out pki/certs/ca.cert.pem \
        -subj "/CN=SecureLink Root CA"
fi

# Função para emitir certificados
issue_cert() {
    local name=$1
    local type=$2 # server_cert ou client_cert
    
    echo "Emitindo certificado para: $name ($type)"
    
    # Gerar chave ECC
    openssl ecparam -name prime256v1 -genkey -noout -out pki/private/$name.key.pem
    
    # Gerar CSR
    openssl req -config openssl.cnf \
        -key pki/private/$name.key.pem \
        -new -sha256 -out pki/certs/$name.csr.pem \
        -subj "/CN=$name"
    
    # Assinar CSR com a CA
    openssl ca -config openssl.cnf -batch \
        -extensions $type -days 365 -notext -md sha256 \
        -in pki/certs/$name.csr.pem \
        -out pki/certs/$name.cert.pem
}

# 2. Emitir certificados necessários
issue_cert "vpn_server" "server_cert"
issue_cert "cliente_norte" "client_cert"
issue_cert "cliente_sul" "client_cert"

# Copiar resultados para o volume compartilhado (se houver) ou manter no diretório
echo "Finalizado: Certificados gerados com sucesso."
tail -f /dev/null
