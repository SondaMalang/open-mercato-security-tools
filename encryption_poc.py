import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

def test_field_level_encryption():
    logging.info("--- Starting AES-GCM Encryption POC ---")
    key = AESGCM.generate_key(bit_length=256)
    aesgcm = AESGCM(key)
    nonce = os.urandom(12) 
    customer_email = b"sensitive.user@example.com"
    
    ciphertext = aesgcm.encrypt(nonce, customer_email, None)
    logging.info(f"Ciphertext (stored in DB): {ciphertext.hex()}")
    
    decrypted_data = aesgcm.decrypt(nonce, ciphertext, None)
    assert customer_email == decrypted_data
    logging.info("PASS: AES-GCM Encryption/Decryption cycle validated.")

if __name__ == "__main__":
    test_field_level_encryption()
    