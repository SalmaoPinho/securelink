import socket
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives import serialization
from crypto.ecdh import generate_ecdh_key_pair, derive_ecdh_shared_secret
from crypto.kdf import derive_key_hkdf
from crypto.chacha20 import encrypt_chacha20_poly1305

def send_message(target_host, message):
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((target_host, 9999))
        print(f"Conectado ao servidor em {target_host}")

        # 1. Gerar par de chaves ECDH do cliente
        priv_key, pub_key = generate_ecdh_key_pair()
        pub_bytes = pub_key.public_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PublicFormat.Raw
        )

        # 2. Enviar chave pública do cliente
        client_socket.send(pub_bytes)

        # 3. Receber chave pública do servidor
        server_pub_bytes = client_socket.recv(32)
        server_pub_key = x25519.X25519PublicKey.from_public_bytes(server_pub_bytes)

        # 4. Derivar segredo compartilhado (ECDH + HKDF)
        shared_secret = derive_ecdh_shared_secret(priv_key, server_pub_key)
        chacha_key = derive_key_hkdf(shared_secret, info=b"SecureLink Protocol")

        # 5. Cifrar mensagem (ChaCha20-Poly1305)
        nonce, ciphertext = encrypt_chacha20_poly1305(chacha_key, message.encode())

        # 6. Enviar (Nonce + Texto Cifrado)
        client_socket.send(nonce + ciphertext)
        print("Mensagem enviada com sucesso.")

    except Exception as e:
        print(f"Erro no envio: {e}")
    finally:
        client_socket.close()

if __name__ == "__main__":
    target = input("Endereço do destinatário (ex: 10.8.0.x): ")
    msg = input("Mensagem para enviar: ")
    send_message(target, msg)
