import socket
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives import serialization
from crypto.ecdh import generate_ecdh_key_pair, derive_ecdh_shared_secret
from crypto.kdf import derive_key_hkdf
from crypto.chacha20 import decrypt_chacha20_poly1305

def run_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('0.0.0.0', 9999))
    server_socket.listen(5)
    print("Servidor de mensagens aguardando conexão em 0.0.0.0:9999...")

    while True:
        client_conn, addr = server_socket.accept()
        print(f"Conexão recebida de {addr}")
        
        try:
            # 1. Gerar par de chaves ECDH do servidor
            priv_key, pub_key = generate_ecdh_key_pair()
            pub_bytes = pub_key.public_bytes(
                encoding=serialization.Encoding.Raw,
                format=serialization.PublicFormat.Raw
            )

            # 2. Receber chave pública do cliente
            client_pub_bytes = client_conn.recv(32)
            client_pub_key = x25519.X25519PublicKey.from_public_bytes(client_pub_bytes)

            # 3. Enviar chave pública do servidor para o cliente
            client_conn.send(pub_bytes)

            # 4. Derivar segredo compartilhado (ECDH + HKDF)
            shared_secret = derive_ecdh_shared_secret(priv_key, client_pub_key)
            chacha_key = derive_key_hkdf(shared_secret, info=b"SecureLink Protocol")

            # 5. Receber mensagem cifrada (Nonce[12] + Ciphertext[...])
            data = client_conn.recv(4096)
            nonce = data[:12]
            ciphertext = data[12:]

            # 6. Decifrar a mensagem
            plaintext = decrypt_chacha20_poly1305(chacha_key, nonce, ciphertext)
            print(f"Mensagem recebida e decifrada: {plaintext.decode()}")

        except Exception as e:
            print(f"Erro ao processar mensagem: {e}")
        finally:
            client_conn.close()

if __name__ == "__main__":
    run_server()
