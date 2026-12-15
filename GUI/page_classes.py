from modules import client # my modules
from GUI import layouts
from PIL import Image
import time

# CONSTANTS
IMAGE_SIZE = (50,50)

class Page:
    def __init__(self, new_name, new_layout, new_windowclosed):
        self.__name = new_name
        self.__layout = new_layout
        self.__window = None
        self.__window_closed = new_windowclosed

    # GETTERS & SETTERS

    def get_name(self):
        return self.__name
    def get_layout(self):
        return self.__layout
    def get_window(self):
        return self.__window
    def get_window_closed(self):
        return self.__window_closed
    def set_window(self, new_window):
        self.__window = new_window

    # METHODS

    def run_events(self, current_user):
        """
        generic run_events method - this will not do anything and only exists as a template
        """
        pass

    def change_page(self, new_page_name):
        """
        method to change the current visible page
        """
        window = self.get_window()
        window[new_page_name].update(visible=True)
        window[self.get_name()].update(visible=False)
        return new_page_name # returns the name of the new page

class Connecting(Page):
    def __init__(self, new_name, new_layout, new_windowclosed):
        super().__init__(new_name, new_layout, new_windowclosed)
        self.__server_ip = None
        self.__port = None

    def get_server_ip(self):
        return self.__server_ip
    def get_port(self):
        return self.__port
    def set_server_ip(self, new_server_ip):
        self.__server_ip = new_server_ip
    def set_port(self, new_port):
        self.__port = new_port

    def run_events(self, current_user):
        """
        handles running the respective events for the Connecting page
        """
        window = self.get_window()
        window_closed = self.get_window_closed()

        while True:
            event, values = window.read(timeout=100)
            if event == window_closed:
                break
            else:
                try:
                    client_object = client.ChatClient(self.get_server_ip(), self.get_port(), window)
                    client_object.connect()
                    current_user.set_client_object(client_object)
                    return self.change_page("-SIGNUP-PAGE-"), current_user
                except ConnectionRefusedError:
                    pass

class SignUp(Page):
    def run_events(self, current_user):
        """
        function to handle running the respective events for the Sign Up page
        """
        window = self.get_window()
        window_closed = self.get_window_closed()
        client_object = current_user.get_client_object()
        while True:
            event, values = window.read()
            match event:
                case x if x == window_closed:
                    break
                case "-SIGN-UP-":
                    relevant_values = (values["-SIGNUP-USERNAME-"], values["-SIGNUP-EMAIL-"], values["-SIGNUP-PASSWORD-"], values["-SIGNUP-CONFIRMPASSWORD-"])
                    result = client_object.sign_up(relevant_values)
                    window["-SIGNUP-OUTPUT-"].update(result)
                    if result == "-SUCCESS-":
                        current_user.set_username(values["-SIGNUP-USERNAME-"])
                        return self.change_page("-CUSTOMISE-PAGE-"), current_user
                case "-LOGIN-FROM-SIGNUP-":
                    return self.change_page("-LOGIN-PAGE-"), current_user  # returns new page and current user
                case x if x in ("-VIEW-SIGNUP-PASSWORD-", "-VIEW-SIGNUP-CONFIRMPASSWORD-"):
                    show_password(event, window)

class LogIn(Page):
    def run_events(self, current_user):
        """
        function to handle running the respective events for the Log In page
        """
        window = self.get_window()
        window_closed = self.get_window_closed()
        client_object = current_user.get_client_object()
        while True:
            event, values = window.read()
            match event:
                case x if x == window_closed:
                    break
                case "-LOGIN-":
                    username = values["-LOGIN-USERNAME-"]
                    password = values["-LOGIN-PASSWORD-"]
                    result = client_object.log_in(username, password)
                    window["-LOGIN-OUTPUT-"].update(result)
                    if result == "-SUCCESS-":
                        current_user.set_username(values["-LOGIN-USERNAME-"])
                        return self.change_page("-HOME-PAGE-"), current_user
                case "-SIGNUP-FROM-LOGIN-":
                    return self.change_page("-SIGNUP-PAGE-"), current_user # returns new page name and current user
                case "-VIEW-LOGIN-PASSWORD-":
                    show_password(event, window)

class Customise(Page):
    def run_events(self, current_user):
        """
        function to handle running the respective events for the Customise Profile page
        """
        window = self.get_window()
        window_closed = self.get_window_closed()
        username = current_user.get_username()
        window["-CUSTOMISE-USERNAME-"].update(username) # updates the username
        while True:
            event, values = window.read()
            match event:
                case x if x == window_closed:
                    break
                case "-SAVE-":
                    new_bio = values["-CUSTOMISE-BIO-"]
                    window["-CUSTOMISE-SHOWBIO-"].update(new_bio)
                case "-CONFIRM-":
                    return self.change_page("-HOME-PAGE-"), current_user
                case "-LOGIN-FROM-CUSTOMISE-":
                    return self.change_page("-LOGIN-PAGE-"), current_user
                case "-CUSTOMISE-PFP-":
                    new_pfp_raw = values["-CUSTOMISE-PFP-"]
                    new_pfp_image = Image.open(new_pfp_raw).resize(IMAGE_SIZE)
                    new_pfp_image.save("media\\pfp.png", format="png")
                    new_pfp_image.close()
                    new_pfp = "media\\pfp.png"
                    window["-SHOW-PFP-"].update(new_pfp)

class Home(Page):
    def run_events(self, current_user):
        """
        handles running the respective events for the Home page
        """
        window = self.get_window()
        window_closed = self.get_window_closed()
        client_object = current_user.get_client_object()
        current_chatroom_list = []
        client_object.get_chatrooms()
        selected_room_dict = {}
        friends_list = []
        members_list = []
        window["-CHATROOMS-TAB-"].select()
        window["-FRIENDS-TAB-"].select()
        window["-CONFIRM-TAB-"].update(visible=False)
        window["-USER-TAB-"].update(visible=False)

        while True:
            check_for_message(client_object, window)  # checks for a received message
            event, values = window.read(timeout=100, timeout_key="-TIMEOUT-")  # checks for events and times out if nothing in 100ms

            # handles the different event cases
            match event:
                case x if x == window_closed:
                    break

                case "-TIMEOUT-":
                    pass

                case "-CHATROOMS-":
                    client_object.get_friends() # asks for friends list
                    current_chatroom_list = values[event]["chatrooms"]
                    layouts.update_chatroom_column(window, current_chatroom_list)

                case "-FRIENDS-":
                    friends_list = values[event]["friends_list"]
                    pending_list = values[event]["pending_list"]
                    layouts.update_column(
                        window,
                        friends_list,
                        "-FRIENDS-COLUMN-",
                        "FRIEND",
                        "CLICKED",
                        layouts.create_new_friend
                    )
                    window["-FRIENDS-COLUMN-"].contents_changed()
                    layouts.update_column(
                        window,
                        pending_list,
                        "-REQUESTS-COLUMN-",
                        "REQUEST",
                        "PENDING-FRIEND",
                        layouts.create_new_request
                    )
                    window["-REQUESTS-COLUMN-"].contents_changed()
                    friends_tab_text = f"Friends ({str(len(friends_list))})"
                    requests_tab_text = f"Friend Requests ({str(len(pending_list))})"
                    window["-FRIENDS-TAB-"].update(friends_tab_text)
                    window["-REQUESTS-TAB-"].update(requests_tab_text)

                case "-DM-":
                    pass # just so it doesn't flag as an unknown message

                case x if x.split("-")[1] == "CLICKED":
                    user_index = int(event.split("-")[2])
                    user_clicked = friends_list[user_index][0]
                    current_user.set_dm_recipient(user_clicked)
                    return self.change_page("-DM-PAGE-"), current_user

                case x if x.split("-")[1] == "ROOM":
                    room_index = int(event.split("-")[2])
                    selected_room_dict = current_chatroom_list[room_index]

                    window["-CONFIRM-ROOM-NAME-"].update(selected_room_dict["name"])
                    window["-CONFIRM-HOST-NAME-"].update("Host: " + selected_room_dict["host"])

                    members_list = selected_room_dict["members"]
                    window["-CONFIRM-NUM-MEMBERS-"].update("Members: " + str(len(members_list)))
                    layouts.update_column(
                        window,
                        members_list,
                        "-MEMBERS-FRAME-",
                        "FRAME",
                        "MEMBER",
                        layouts.create_new_member
                    )

                    window["-CONFIRM-TAB-"].update(visible=True)
                    window["-CHATROOMS-TAB-"].update(visible=False)

                case x if x.split("-")[1] == "MEMBER":
                    member_index = int(event.split("-")[2])
                    member_clicked = members_list[member_index]
                    window["-OPEN-USERNAME-"].update(member_clicked)
                    window["-USER-TAB-"].update(visible=True)
                    window["-FRIENDS-TAB-"].update(visible=False)
                    window["-REQUESTS-TAB-"].update(visible=False)
                    # if they are already friends, show the "remove friend" button instead
                    if member_clicked in [friend_tuple[0] for friend_tuple in friends_list]:
                        window["-ADD-FRIEND-"].update(visible=False)
                        window["-REMOVE-FRIEND-"].update(visible=True)
                    else:
                        window["-REMOVE-FRIEND-"].update(visible=False)
                        window["-ADD-FRIEND-"].update(visible=True)

                case x if x.split("-")[1] == "ACCEPT":
                    new_friend = event.split("-")[2]
                    client_object.accept_request(new_friend)
                    window["-FRIENDS-TAB-"].select()

                case "-INFO-BACK-":
                    window["-FRIENDS-TAB-"].update(visible=True)
                    window["-REQUESTS-TAB-"].update(visible=True)
                    window["-USER-TAB-"].update(visible=False)
                    window["-FRIENDS-TAB-"].select()

                case "-ADD-FRIEND-":
                    friend = window["-OPEN-USERNAME-"].get()
                    client_object.add_friend(friend)
                    window["-FRIENDS-TAB-"].select()
                    window["-USER-TAB-"].update(visible=False)

                case "-REMOVE-FRIEND-":
                    friend = window["-OPEN-USERNAME-"].get()
                    client_object.remove_friend(friend)
                    window["-FRIENDS-TAB-"].select()
                    window["-USER-TAB-"].update(visible=False)

                case x if x.split("-")[1] in ("DECLINE", "REMOVE"): # must come after "-REMOVE-FRIEND-"
                    friend = event.split("-")[2]
                    client_object.remove_friend(friend)

                case "-BLOCK-":
                    username = window["-OPEN-USERNAME-"].get()
                    client_object.block_user(username)
                    window["-FRIENDS-TAB-"].select()
                    window["-USER-TAB-"].update(visible=False)

                case x if x.split("-")[1] == "BLOCK": # must come after case "-BLOCK-"
                    user = event.split("-")[2]
                    client_object.block_user(user)

                case "-TO-ROOM-":
                    window["-CHATROOMS-TAB-"].update(visible=True)
                    window["-CONFIRM-TAB-"].update(visible=False)
                    current_user.set_current_room_id(selected_room_dict["id"])
                    return self.change_page("-MESSAGING-PAGE-"), current_user

                case "-TO-CHATROOMS-TAB-":
                    window["-CHATROOMS-TAB-"].update(visible=True)
                    window["-CONFIRM-TAB-"].update(visible=False)

                case _:
                    print("unknown event")
                    print(event, values)

class Messaging(Page):
    def run_events(self, current_user):
        """
        procedure to handle running the respective events for the Messaging page
        """
        window = self.get_window()
        window_closed = self.get_window_closed()
        client_object = current_user.get_client_object()
        current_date = None
        text_output = "-TEXT-OUTPUT-"
        layouts.clear_screen(window, text_output) # clears the screen of any old messages
        client_object.get_room_details()

        while True:
            check_for_message(client_object, window) # checks for a received message
            event, values = window.read(timeout=100, timeout_key="-TIMEOUT-")  # checks for events and times out if nothing in 100ms

            match event:
                case x if x == window_closed:
                    break

                case "-TIMEOUT-":
                    pass

                case "-ROOM-DETAILS-":
                    room_details = values[event]["room_dict"]
                    room_name = room_details["name"]
                    window["-ROOM-NAME-"].update(room_name)
                    current_date = layouts.update_screen(
                        {"message_type": "-WELCOME-", "room_name": room_name, "members": room_details["members"]},
                        window, current_date)

                case x if x in ("-TEXT-", "-JOIN-", "-DISCONNECT-"):
                    message_dict = values[event]
                    current_date = layouts.update_screen(message_dict, window, current_date)

                case "-LEAVE-ROOM-":
                    client_object.leave_room()
                    return self.change_page("-HOME-PAGE-"), current_user

                case "-SEND-MESSAGE-":
                    message = values["-MESSAGE-"]
                    if message != "":
                        window["-MESSAGE-"].update("")
                        message_dict = {
                            "message_type": "-SENT-",
                            "content": message,
                            "time_sent": time.time()
                        }
                        client_object.send_text(message_dict)
                        current_date = layouts.update_screen(message_dict, window, current_date)
                    else:
                        print("cannot send an empty string")

                case _:
                    print("unknown event")
                    print(event, values[event])

class DirectMessage(Page):
    def run_events(self, current_user):
        """
        procedure to handle running the respective events for the Direct aliMessaging page
        """
        window = self.get_window()
        window_closed = self.get_window_closed()
        client_object = current_user.get_client_object()
        text_output = "-DM-TEXT-OUTPUT-"
        encryption_cipher = None
        current_date = None

        # displays the room info on the window
        layouts.clear_screen(window, text_output)  # clears the screen of any old messages
        recipient = current_user.get_dm_recipient()
        window["-DM-USERNAME-"].update(recipient)

        client_object.get_messages(recipient)

        while True:
            check_for_message(client_object, window) # checks for a received message
            event, values = window.read(timeout=100, timeout_key="-TIMEOUT-")  # checks for events and times out if nothing in 100ms

            # handles the different event cases
            match event:
                case x if x == window_closed:
                    break

                case "-TIMEOUT-":
                    pass

                case "-MESSAGES-":
                    recipient_public_key_string = bytes.fromhex(values[event]["public_key"])
                    encryption_cipher = client_object.generate_cipher(recipient_public_key_string)
                    messages = values[event]["messages"]
                    for message_dict in messages:
                        message_dict["content"] = client.decrypt_message(message_dict["content"], encryption_cipher)
                        if message_dict["sender"] == current_user.get_username():
                            message_dict["message_type"] = "-SENT-"
                        else:
                            message_dict["message_type"] = "-TEXT-"
                        current_date = layouts.update_screen(message_dict, window, current_date)

                case "-DM-":
                    message_dict = values[event]
                    sender = message_dict["sender"]
                    if sender == current_user.get_dm_recipient():
                        message_dict["content"] = client.decrypt_message(message_dict["content"], encryption_cipher)
                        message_dict["message_type"] = "-TEXT-"
                        current_date = layouts.update_screen(message_dict, window, current_date)
                        client_object.read_messages(sender)

                case "-DM-LEAVE-ROOM-":
                    current_user.set_dm_recipient(None)
                    return self.change_page("-HOME-PAGE-"), current_user

                case x if x in ("-SEND-MESSAGE-", "-DM-SEND-MESSAGE-"):
                    message = values["-DM-MESSAGE-"]
                    if message != "":
                        window["-DM-MESSAGE-"].update("")
                        client_object.send_dm({"content": message}, recipient, encryption_cipher)
                        message_layout_dict = {
                            "message_type": "-SENT-",
                            "content": message,
                            "time_sent": time.time(),
                            "read_receipt": 0
                        }
                        current_date = layouts.update_screen(message_layout_dict, window, current_date)

                case _:
                    print("unknown event")
                    print(event, values[event])

def check_for_message(client_object, window):
    """
    checks for a new incoming message from the server and turns it into an event
    """
    message_dict = client_object.receive()
    if message_dict is not None:
        message_type = message_dict["message_type"]
        window.write_event_value(message_type, message_dict)

def show_password(event, window):
    """
    procedure to make change password visibility (makes visible if hidden, or hides if visible)
    """
    switch = (window[event].metadata + 1) % 2  # keeps track of whether button is on or off
    element = event[5::]  # gets the name of the element (removes "-VIEW")
    char = ("*", "")[switch]  # switches between which one to show
    icon = ("media\\eye_open.png", "media\\eye_shut.png")[switch] # switches between icons
    window[element].update(password_char=char)
    window[event].update(image_filename=icon, image_subsample=4)
    window[event].metadata = switch