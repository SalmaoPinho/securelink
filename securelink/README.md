# SecureLink Ltda - VPN e Mensageria Segura

Este projeto implementa uma infraestrutura de comunicação segura entre uma Sede e duas Filiais, utilizando VPN com autenticação mútua por certificados ECC e uma aplicação de mensagens com criptografia de ponta a ponta.

## Tecnologias Utilizadas
- **Docker & Docker Compose**: Orquestração do ambiente.
- **OpenSSL**: Infraestrutura de Chave Pública (PKI) com certificados ECC (P-256).
- **OpenVPN**: Túnel TLS 1.3 com cipher `CHACHA20-POLY1305`.
- **Python (Cryptography Hazmat)**: Troca de chaves ECDH (X25519) e cifragem ChaCha20-Poly1305.

## Como Executar

### 1. Iniciar o Ambiente
No diretório raiz (`securelink/`), execute:
```bash
docker-compose up --build
```
Isso irá construir as imagens, inicializar a CA, gerar os certificados e subir o servidor e os clientes VPN.

### 2. Verificar a Conectividade
Aguarde até que os clientes mostrem a mensagem `VPN conectada com sucesso!`. Você pode verificar os IPs atribuídos:
```bash
docker exec cliente_norte ip addr show tun0
```

### 3. Testar a Troca de Mensagens (App Python)
Em um terminal, abra o servidor de mensagens no **Cliente Norte**:
```bash
docker exec -it cliente_norte python3 /app/message_server.py
```

Em outro terminal, envie uma mensagem do **Cliente Sul**:
```bash
docker exec -it cliente_sul python3 /app/message_client.py
```
Quando solicitado, informe o IP da interface `tun0` do Cliente Norte (geralmente `10.8.0.6`) e a mensagem desejada.

## Estrutura de Arquivos
- `/ca`: Scripts e configuração para geração automática de certificados ECC.
- `/server`: Configuração do servidor OpenVPN com suporte a ChaCha20.
- `/client`: Configuração genérica do cliente OpenVPN.
- `/app`: Aplicação de mensagens demostrando o uso das primitivas criptográficas solicitadas.
