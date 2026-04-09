import os
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305

def encrypt_chacha20_poly1305(key, plaintext, associated_data=None):
    """
    Cifra uma mensagem usando ChaCha20-Poly1305.
    Retorna o (nonce, texto_cifrado).
    """
    chacha = ChaCha20Poly1305(key)
    nonce = os.urandom(12)  # Nonce de 96 bits conforme RFC 8439
    ciphertext = chacha.encrypt(nonce, plaintext, associated_data)
    return nonce, ciphertext

def decrypt_chacha20_poly1305(key, nonce, ciphertext, associated_data=None):
    """
    Decifra uma mensagem usando ChaCha20-Poly1305.
    Retorna o plaintext ou levanta uma exceção se a autenticação falhar.
    """
    chacha = ChaCha20Poly1305(key)
    return chacha.decrypt(nonce, ciphertext, associated_data)
