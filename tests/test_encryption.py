from modules.encryption import *
import ecdsa
from hashlib import pbkdf2_hmac

server_private, server_public = generate_new_keys()
client_private, client_public = generate_new_keys()
password = "myPassw0rd!"
salt = generate_salt()

def test_generate_new_keys():
    private_key, public_key = generate_new_keys()
    assert public_key == private_key.verifying_key

def test_compute_shared_key():
    assert compute_shared_key(server_private, client_public) == compute_shared_key(client_private, server_public)

def test_encrypt_and_decrypt():
    message = "test".encode()
    encryption_cipher = generate_cipher(client_private, server_public)
    encrypted_message = encrypt_message(message, encryption_cipher)
    decrypted_message = decrypt_message(encrypted_message, encryption_cipher)
    assert isinstance(decrypted_message, bytearray)
    assert message == decrypted_message

def test_generate_salt():
    assert len(generate_salt()) == 16

def test_generate_e2e_key_pair():
    derived_key = pbkdf2_hmac("sha256", password.encode(), salt.encode(), NUM_ITERATIONS)
    private_key_object, public_key_string = generate_e2e_key_pair(password, salt)
    assert private_key_object == ecdsa.SigningKey.from_string(derived_key, CURVE)
    assert public_key_string == private_key_object.verifying_key.to_string()

def test_e2e_encryption():
    message = "test".encode()
    client_private_key, client_public_key_string = generate_e2e_key_pair(password, salt)
    client_public_key = string_to_key(client_public_key_string)
    client_cipher = generate_cipher(client_private_key, server_public)
    server_cipher = generate_cipher(server_private, client_public_key)
    encrypted_message = encrypt_message(message, client_cipher)
    decrypted_message = decrypt_message(encrypted_message, server_cipher)
    assert message == decrypted_message
