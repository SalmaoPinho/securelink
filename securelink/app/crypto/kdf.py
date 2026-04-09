from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

def derive_key_hkdf(shared_secret, salt=None, info=None, length=32):
    """
    Deriva uma chave de alta entropia a partir de um segredo compartilhado usando HKDF-SHA256.
    """
    hkdf = HKDF(
        algorithm=hashes.SHA256(),
        length=length,
        salt=salt,
        info=info,
    )
    return hkdf.derive(shared_secret)
