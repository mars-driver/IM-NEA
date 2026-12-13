from chacha20poly1305 import ChaCha20Poly1305
import ecdsa
from hashlib import sha256, pbkdf2_hmac
from secrets import token_hex # module to generate cryptographically secure numbers
import hmac
from os import urandom

# CONSTANTS
CURVE = ecdsa.SECP256k1 # y^2 = x^3 - 7
CONNECTION_SALT = 'client-server'.encode() # common string to salt key generation
NUM_ITERATIONS = 500_000

with open("encryption\\server_public_key.txt") as file:
    SERVER_PUBLIC_KEY = file.readline()

SERVER_PUBLIC_KEY = bytes.fromhex(SERVER_PUBLIC_KEY)
SERVER_PUBLIC_KEY = ecdsa.VerifyingKey.from_string(SERVER_PUBLIC_KEY, curve=CURVE)

def generate_new_keys():
    """
    A function to generate a new pair of encryption keys for this session
    """
    client_private = ecdsa.SigningKey.generate(CURVE)
    client_public = client_private.verifying_key
    return client_private, client_public

def verify_server(signature, client_public_key, server_public_key):
    """
    A procedure to verify the server - will raise BadSignatureError if verification fails
    """
    both_keys = key_to_string(client_public_key) + key_to_string(server_public_key) # concatenates the public keys
    SERVER_PUBLIC_KEY.verify(signature, both_keys) # returns True if the verification passes, and throws an error if it fails

def compute_shared_key(client_private_key, server_public_key):
    """
    A function which computes the shared key (should be identical to the server key)
    """
    client_ecdh = ecdsa.ECDH(CURVE, client_private_key, server_public_key)
    client_secret = client_ecdh.generate_sharedsecret_bytes()
    client_key = hmac.new(CONNECTION_SALT, client_secret, sha256).digest()
    return client_key

def generate_cipher(client_private_key, server_public_key):
    """
    A function which uses the shared key to calculate the encryption cipher (identical to server cipher)
    """
    encryption_key = compute_shared_key(client_private_key, server_public_key)
    encryption_cipher = ChaCha20Poly1305(encryption_key)
    return encryption_cipher

def encrypt_message(message_bytes, encryption_cipher):
    """
    A function to encrypt messages using the encryption cipher
    Takes the message in bytes and the cipher to use as parameters
    Returns the encrypted message
    """
    n_once = urandom(12)  # always different random for each message sent
    encrypted_message = encryption_cipher.encrypt(n_once, message_bytes)
    encrypted_message = n_once + encrypted_message
    return encrypted_message

def decrypt_message(encrypted_message, encryption_cipher):
    """
    A function to decrypt messages using the encryption cipher
    Takes an encrypted message and the cipher used as parameters
    Returns the decrypted message in bytes
    """
    n_once = encrypted_message[:12]
    message = encrypted_message[12:]
    message_bytes = encryption_cipher.decrypt(n_once, message)
    return message_bytes

def key_to_string(key):
    """
    A function to convert a VerifyingKey (public key) object to a string
    """
    return key.to_string()

def string_to_key(key_string):
    """
    A function to convert a string into a VerifyingKey (public key) object
    """
    return ecdsa.VerifyingKey.from_string(key_string, curve=CURVE)

def generate_salt():
    """
    generates a random number of length 8
    """
    len_salt = 8
    new_salt = token_hex(len_salt)
    return new_salt

def generate_e2e_key_pair(password, salt):
    """
    derives private key from password & salt and returns private key object and public key string
    """
    derived_key = pbkdf2_hmac("sha256", password.encode(), salt.encode(), NUM_ITERATIONS)
    private_key_object = ecdsa.SigningKey.from_string(derived_key, CURVE)
    public_key_object = private_key_object.verifying_key
    return private_key_object, key_to_string(public_key_object)

def create_signature(private_key, challenge):
    """
    A function which uses the random challenge sent by the server to create a signature
    """
    return private_key.sign_deterministic(challenge)