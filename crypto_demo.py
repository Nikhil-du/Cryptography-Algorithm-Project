   
from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import hashlib

print("=========================================")
print("   CRYPTOGRAPHY ALGORITHMS DEMO PROJECT")
print("=========================================\n")

# ---------- PART 1: AES ENCRYPTION (Symmetric) ----------
print(">>> AES ENCRYPTION DEMO <<<\n")

aes_key = get_random_bytes(16)
cipher_aes = AES.new(aes_key, AES.MODE_CBC)

message = b"This is a secret message for AES encryption"
print("Original Message:", message.decode())

ciphertext = cipher_aes.encrypt(pad(message, AES.block_size))
print("Encrypted (bytes):", ciphertext)

decipher_aes = AES.new(aes_key, AES.MODE_CBC, iv=cipher_aes.iv)
decrypted = unpad(decipher_aes.decrypt(ciphertext), AES.block_size)
print("Decrypted Message:", decrypted.decode())
print("\n-----------------------------------------\n")

# ---------- PART 2: RSA ENCRYPTION (Asymmetric) ----------
print(">>> RSA ENCRYPTION DEMO <<<\n")

key = RSA.generate(2048)
public_key = key.publickey()
private_key = key

rsa_message = b"Secret message for RSA"
print("Original Message:", rsa_message.decode())

cipher_rsa = PKCS1_OAEP.new(public_key)
rsa_ciphertext = cipher_rsa.encrypt(rsa_message)
print("Encrypted (bytes):", rsa_ciphertext)

decipher_rsa = PKCS1_OAEP.new(private_key)
rsa_decrypted = decipher_rsa.decrypt(rsa_ciphertext)
print("Decrypted Message:", rsa_decrypted.decode())
print("\n-----------------------------------------\n")

# ---------- PART 3: SHA HASHING ----------
print(">>> SHA-256 HASHING DEMO <<<\n")

hash_message = "This message will be hashed using SHA-256"
sha_hash = hashlib.sha256(hash_message.encode()).hexdigest()

print("Original Message:", hash_message)
print("SHA-256 Hash:", sha_hash)
print("\n=========================================")
print("        DEMO COMPLETED SUCCESSFULLY")
print("=========================================")