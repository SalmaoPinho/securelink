from cryptography.hazmat.primitives.asymmetric import x25519

def generate_ecdh_key_pair():
    """Gera um par de chaves X25519 para troca de chaves ECDH."""
    private_key = x25519.X25519PrivateKey.generate()
    public_key = private_key.public_key()
    return private_key, public_key

def derive_ecdh_shared_secret(private_key, peer_public_key):
    """
    Computa o segredo compartilhado usando a chave privada local e a chave pública do par.
    """
    return private_key.exchange(peer_public_key)
