import socket
import cbor2
from modules import sign_up, encryption

class ChatClient:
    def __init__(self, host, port, window):
        self.__host = host
        self.__port = port
        self.__window = window
        self.__socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.__private_key = None
        self.__encryption_cipher = None
        self.__in_room = False

    # GETTERS & SETTERS

    def get_host(self):
        return self.__host
    def get_port(self):
        return self.__port
    def get_window(self):
        return self.__window
    def get_socket(self):
        return self.__socket
    def get_private_key(self):
        return self.__private_key
    def get_encryption_cipher(self):
        return self.__encryption_cipher
    def get_in_room(self):
        return self.__in_room
    def set_private_key(self, new_private_key):
        self.__private_key = new_private_key
    def set_encryption_cipher(self, new_cipher):
        self.__encryption_cipher = new_cipher
    def set_in_room(self, new_in_room):
        self.__in_room = new_in_room

    # METHODS

    def generate_cipher(self, recipient_public_key_string):
        """
        generates encryption cipher from stored private key and friend's public key (given)
        """
        recipient_public_key_object = encryption.string_to_key(recipient_public_key_string)
        private_key = self.get_private_key()
        cipher = encryption.generate_cipher(private_key, recipient_public_key_object)
        return cipher

    def send_text(self, message_dict): # replaces old send()
        """
        takes a message as an input from the user and sends it to the server
        """
        message_bytes = message_to_bytes("-TEXT-", message_dict)
        self.encrypt_and_send(message_bytes)

    def send_dm(self, message_dict, recipient, encryption_cipher): # replaces old send()
        """
        takes a message as an input from the user and sends it to the server
        """
        raw_message_content = cbor2.dumps(message_dict["content"])
        encrypted_message = encryption.encrypt_message(raw_message_content, encryption_cipher)
        message_dict["content"] = encrypted_message
        message_dict["recipient"] = recipient
        message_bytes = message_to_bytes("-DM-", message_dict)
        self.encrypt_and_send(message_bytes)

    def receive(self):
        """
        attempts to receive a new incoming message to decrypt and return, or returns None if no messages
        """
        self.__socket.settimeout(0.1)  # times out if no new message within 100ms
        try:
            message_dict = self.receive_and_decrypt()
        except TimeoutError:
            message_dict = None
        self.__socket.settimeout(None)  # sets back to no timeout before returning
        return message_dict

    def connect(self):
        """
        uses sockets to establish a connection
        """
        self.__socket.connect((self.__host, self.__port))
        client_private_key, client_public_key = encryption.generate_new_keys()

        assert self.__encryption_cipher is None
        message_bytes = message_to_bytes("-KEY-", {
            "client_public_key_string": encryption.key_to_string(client_public_key)
        })
        self.__socket.sendall(message_bytes)
        with self.__socket.makefile("rb") as f:
            server_keys_dict = cbor2.load(f)
        assert server_keys_dict["message_type"] == "-SERVER-KEYS-"
        server_public_key_string = server_keys_dict["server_public_key_string"]
        server_public_key = encryption.string_to_key(server_public_key_string)
        signature = server_keys_dict["signature"]
        encryption.verify_server(signature, client_public_key, server_public_key)
        encryption_cipher = encryption.generate_cipher(client_private_key, server_public_key)

        self.__encryption_cipher = encryption_cipher

    def encrypt_and_send(self, message_bytes):
        """
        Encrypts the given message and sends it across the socket
        """
        encrypted_message = encryption.encrypt_message(message_bytes, self.__encryption_cipher)
        with self.__socket.makefile("wb") as f:
            cbor2.dump(encrypted_message, f)

    def receive_and_decrypt(self):
        """
        Receives a new message from the given socket
        and decrypts it with the given cipher
        Returns the decrypted message dictionary
        """
        with self.__socket.makefile("rb") as f:
            encrypted_message = cbor2.load(f)
        message_dict = decrypt_message(encrypted_message, self.__encryption_cipher)
        return message_dict

    def set_current_room_id(self, new_room_id):
        """
        sends the server the room id of the new room just joined
        """
        self.__in_room = True
        message_bytes = message_to_bytes("-SET-ROOM-ID-", {"room_id": new_room_id})
        self.encrypt_and_send(message_bytes)

    def sign_up(self, values):
        """
        handles attempting a sign up, sending details to server, and returning response
        """
        values_dict, message = sign_up.sign_up(values)
        if values_dict:
            password = values_dict["password"]
            salt = encryption.generate_salt()
            private_key_object, public_key_string = encryption.generate_e2e_key_pair(password, salt)
            values_dict["salt"] = salt
            values_dict["public_key"] = public_key_string.hex()
            message_bytes = message_to_bytes("-SIGN-UP-", values_dict)
            self.encrypt_and_send(message_bytes)
            response_dict = self.receive_and_decrypt()
            assert response_dict["message_type"] == "-SIGN-UP-RESULT-"
            result = response_dict["outcome"]
            if result == "-SUCCESS-":
                self.set_private_key(private_key_object)
                return result
            if result == "-ERROR-":
                error_message = "Username already exists."
                return error_message
        else:
            return message

    def log_in(self, username, password):
        """
        sends login details to server,
        retrieves salt,
        hashing password and sends,
        receives and returns result
        """
        message_bytes = message_to_bytes("-LOG-IN-", {"username": username})
        self.encrypt_and_send(message_bytes)
        response_dict = self.receive_and_decrypt()
        message_type = response_dict["message_type"]

        if message_type == "-ERROR-":
            result = response_dict["outcome"]
            match result:
                case "-NOT-FOUND-":
                    error_message = "Username not found."
                case "-LOCKED-":
                    error_message = "Error. Account is locked."
                case _:
                    error_message = result
            return error_message

        salt = response_dict["salt"]
        private_key_object, _ = encryption.generate_e2e_key_pair(password, salt)
        challenge = response_dict["challenge"]
        signature = encryption.create_signature(private_key_object, challenge)
        message_bytes = message_to_bytes("-SIGNATURE-", {"signature": signature})
        self.encrypt_and_send(message_bytes)
        result_dict = self.receive_and_decrypt()
        assert result_dict["message_type"] == "-RESULT-"
        result = result_dict["result"]
        if result == "-SUCCESS-":
            self.set_private_key(private_key_object)
            return result
        else:
            return "Password incorrect."

    def get_room_details(self):
        """
        asks the server for the details for the current room, returns the response
        """
        message_bytes = message_to_bytes("-GET-ROOM-DETAILS-", {})
        self.encrypt_and_send(message_bytes)

    def get_chatrooms(self):
        """
        asks the server for a list of all the currently open chat rooms and returns the result
        """
        message_bytes = message_to_bytes("-GET-CHATROOMS-", {})
        self.encrypt_and_send(message_bytes)

    def get_friends(self):
        """
        asks the server for a list of all the current user's friends
        """
        message_bytes = message_to_bytes("-GET-FRIENDS-", {})
        self.encrypt_and_send(message_bytes)

    def get_messages(self, recipient):
        """
        asks the server for a list of all messages between the current user and the given username
        """
        message_bytes = message_to_bytes("-GET-MESSAGES-", {"recipient": recipient})
        self.encrypt_and_send(message_bytes)
        self.read_messages(recipient)

    def read_messages(self, recipient):
        """
        tells the server that the user has read all messages from the recipient
        """
        message_bytes = message_to_bytes("-READ-MESSAGES-", {"recipient": recipient})
        self.encrypt_and_send(message_bytes)

    def add_friend(self, new_friend):
        """
        tells server that current user has added given username as a friend
        """
        message_bytes = message_to_bytes("-ADD-FRIEND-", {"friend": new_friend})
        self.encrypt_and_send(message_bytes)

    def remove_friend(self, friend):
        """
        tells server that current user has removed given username as a friend
        """
        message_bytes = message_to_bytes("-REMOVE-FRIEND-", {"friend": friend})
        self.encrypt_and_send(message_bytes)

    def accept_request(self, new_friend):
        """
        tells server that current user has accepted friend request from given username
        """
        message_bytes = message_to_bytes("-ACCEPT-REQUEST-", {"friend": new_friend})
        self.encrypt_and_send(message_bytes)

    def block_user(self, username):
        """
        tells server that current user has blocked given username
        """
        message_bytes = message_to_bytes("-BLOCK-USER-", {"blocked_user": username})
        self.encrypt_and_send(message_bytes)

    def leave_room(self):
        """
        informs the server that the user has left the current room
        """
        self.set_in_room(False)
        message_bytes = message_to_bytes("-LEAVE-ROOM-", {})
        self.encrypt_and_send(message_bytes)

def message_to_bytes(message_type, values_dict):
    """
    A function which takes the message type and remaining items as parameters
    and returns the encoded equivalent in bytes
    """
    message_dict = {key: value for key,value in values_dict.items()}
    message_dict["message_type"] = message_type
    message_bytes = cbor2.dumps(message_dict)
    return message_bytes

def decrypt_message(encrypted_message, encryption_cipher):
    """
    decrypts the given encrypted message using the given encrypted cipher
    """
    message_bytes = encryption.decrypt_message(encrypted_message, encryption_cipher)
    message = cbor2.loads(message_bytes)
    return message