import secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding

def sym_aes(msg):
    key = secrets.token_bytes(32)
    nounce = secrets.token_bytes(12)
    aes = AESGCM(key)

    ciphertxt = nounce + aes.encrypt(nounce, msg.encode(), None)
    plaintxt = aes.decrypt(ciphertxt[:12], ciphertxt[12:], None)
    return key.hex(), ciphertxt.hex(), plaintxt.decode()

def asym_rsa(msg):
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public_key = private_key.public_key()
    ciphertxt = public_key.encrypt(
        msg.encode(),
        padding.OAEP(
                mgf = padding.MGF1(algorithm=hashes.SHA256()),
                algorithm= hashes.SHA256(),
                label=None
                )   
    )
    plaintxt = private_key.decrypt(
        ciphertxt,
        padding.OAEP(
                mgf = padding.MGF1(algorithm=hashes.SHA256()),
                algorithm= hashes.SHA256(),
                label=None
                )   
    )
    return ciphertxt.hex(), plaintxt.decode()

if __name__ == "__main__":
    print(asym_rsa("Hello World!"))