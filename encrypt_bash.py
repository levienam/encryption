#!/usr/bin/env python3
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os, base64

# Lire le script Bash original
with open("infinite.sh", "rb") as f:   # ton script bash
    plaintext = f.read()

# Générer clé et nonce
key = AESGCM.generate_key(bit_length=256)   # clé AES-256
aesgcm = AESGCM(key)
nonce = os.urandom(12)                      # nonce de 12 octets

# Chiffrement
ciphertext = aesgcm.encrypt(nonce, plaintext, None)

# Sauvegarder paquet (clé + nonce + code chiffré)
package = base64.b64encode(key + nonce + ciphertext)
with open("infinite.enc", "wb") as f:
    f.write(package)

print("Script Bash chiffré sauvegardé dans un fichier .enc")
