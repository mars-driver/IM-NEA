import PySimpleGUI as sg # library for GUI
import time

# CONSTANTS

APP_NAME_SIZE = 40
MAIN_FONT = "Default font"
TITLE_SIZE = 30
SUBTITLE_SIZE = 20
SUBSUBTITLE_SIZE = 15
INPUT_OUTPUT_SIZE = 28
MAIN_BUTTON_SIZE = 20
MAIN_BUTTON_TEXT = 12
FRAME_TITLE_SIZE = 12
FRAME_BORDER_SIZE = 5
SIGNUP_FRAME_SIZE = (250,200)
LOGIN_FRAME_SIZE = (500,200)
CUSTOMISE_FRAME_SIZE = (250,250)
DUAL_COLUMN_SIZE = (350, 350)
MAIN_FRAME_SIZE = (1300,750)
DUAL_FRAME_BUTTON_SIZE = (27,1)
TEXTBOX_SIZE = (30,7)
ROOM_DETAILS_SIZE = (250,1)
MESSAGING_PAGE_SIZE = (700,400)
MESSAGE_SENDER_SIZE = 15
MESSAGE_SIZE = 12
TIME_SIZE = 8
MESSAGE_PADDING = 5
PROMPTBOX_SIZE = (15,1)
DESCRIPTION_SIZE = 10
ROOM_FRAME_SIZE = (120,75)
INITIAL_METADATA = 0
ICON_SIZE = 4
BACK_BUTTON_SIZE = 3
BACKGROUND_COLOUR = "grey94"
TAB_COLOUR = "grey85"
APP_THEME = "gray gray gray"

sg.theme(APP_THEME)  # sets theme

# LAYOUTS

SIGNUP_LAYOUT = [
    [sg.Push(), sg.Frame("", [
        [sg.Text("Already have an account?", font=(MAIN_FONT, MAIN_BUTTON_TEXT))],
        [sg.Button("log in here", font=(MAIN_FONT, MAIN_BUTTON_TEXT), size=MAIN_BUTTON_SIZE, key="-LOGIN-FROM-SIGNUP-")],
    ], border_width=False)],
    [sg.Text("")],
    [sg.Push(), sg.Text("Sign Up", font=(MAIN_FONT, TITLE_SIZE)), sg.Push()],
    [sg.Push(), sg.Frame("", [[sg.Push(), sg.Frame("", [
        [sg.VPush()],
        [sg.Text("enter username:")],
        [sg.Input(key="-SIGNUP-USERNAME-")],
        [sg.Text("enter email address:")],
        [sg.Input(key="-SIGNUP-EMAIL-")],
        [sg.VPush()]
    ], size=SIGNUP_FRAME_SIZE, border_width=False), sg.Frame("", [
        [sg.VPush()],
        [sg.Text("enter password:")],
        [sg.Input(password_char="*", size=INPUT_OUTPUT_SIZE, key="-SIGNUP-PASSWORD-"),
         sg.Button("", image_filename="media\\eye_open.png", image_subsample=ICON_SIZE, metadata=INITIAL_METADATA,
                   key="-VIEW-SIGNUP-PASSWORD-")],
        [sg.Text("confirm password:")],
        [sg.Input(password_char="*", size=INPUT_OUTPUT_SIZE, key="-SIGNUP-CONFIRMPASSWORD-"),
         sg.Button("", image_filename="media\\eye_open.png", image_subsample=ICON_SIZE, metadata=INITIAL_METADATA,
                   key="-VIEW-SIGNUP-CONFIRMPASSWORD-")],
        [sg.VPush()],
    ], size=SIGNUP_FRAME_SIZE, border_width=False), sg.Push()],
    [sg.Text(key="-SIGNUP-OUTPUT-")],
    [sg.Push(), sg.Button("sign up", font=(MAIN_FONT, SUBTITLE_SIZE), key="-SIGN-UP-")],
    ], border_width=False), sg.Push()]
]

CUSTOMISE_PROFILE_LAYOUT = [
    [sg.Push(), sg.Frame("", [
        [sg.Text("Already have an account?", font=(MAIN_FONT, MAIN_BUTTON_TEXT))],
        [sg.Button("log in here", font=(MAIN_FONT, MAIN_BUTTON_TEXT), size=MAIN_BUTTON_SIZE, key="-LOGIN-FROM-CUSTOMISE-")],
    ], border_width=False)],
    [sg.Text("")],
    [sg.Push(), sg.Text("Customise Profile", font=(MAIN_FONT, TITLE_SIZE)), sg.Push()],
    [sg.Text("")],
    [sg.Push(), sg.Frame("", [
        [sg.Text("Profile Preview:")],
        [sg.Frame("", [
            [sg.Image("media\\no_pfp.png", key="-SHOW-PFP-"), sg.Frame("", [
                [sg.Text("example_username", # placeholder for username
                         size=INPUT_OUTPUT_SIZE, key="-CUSTOMISE-USERNAME-")],
                [sg.Text("• Online", size=INPUT_OUTPUT_SIZE)]
            ], border_width=False)],
            [sg.Text("Bio:")],
            [sg.Text(key="-CUSTOMISE-SHOWBIO-", size=TEXTBOX_SIZE, background_color="#ffffff")]
        ])]], size=CUSTOMISE_FRAME_SIZE, border_width=False), sg.Frame("", [
        [sg.Text("Upload profile picture")],
        [sg.FileBrowse(button_text="choose file", file_types=(('PNG Image', '.png'),('JPEG Image', '.jpg')),
                       size=DUAL_FRAME_BUTTON_SIZE, enable_events=True, key="-CUSTOMISE-PFP-")],
        [sg.Text("Write bio")],
        [sg.Multiline(default_text="Start typing...", key="-CUSTOMISE-BIO-", size=TEXTBOX_SIZE, background_color="#ffffff")],
        [sg.Button("save", key="-SAVE-")]
    ], size=CUSTOMISE_FRAME_SIZE, border_width=False), sg.Push()],
    [sg.Push(), sg.Button("Confirm", font=(MAIN_FONT, SUBTITLE_SIZE), key="-CONFIRM-"), sg.Push()]
]

LOGIN_LAYOUT = [
    [sg.Push(), sg.Frame("", [
        [sg.Push(), sg.Text("Don't have an account?", font=(MAIN_FONT, MAIN_BUTTON_TEXT)), sg.Push()],
        [sg.Button("sign up here", font=(MAIN_FONT, MAIN_BUTTON_TEXT), size=MAIN_BUTTON_SIZE, k ="-SIGNUP-FROM-LOGIN-")]
    ], border_width=False)],
    [sg.Push(), sg.Text("Log In", font=(MAIN_FONT, TITLE_SIZE)), sg.Push()],
    [sg.Text("")],
    [sg.Push(),
     sg.Frame("", [
        [sg.Text("enter username:")],
        [sg.Input(expand_x=True, key="-LOGIN-USERNAME-"),],
        [sg.Text("")],
        [sg.Text("enter password:")],
        [sg.Input(password_char="*", expand_x=True, key="-LOGIN-PASSWORD-"),
         sg.Button("",
                   image_filename="media\\eye_open.png",
                   image_subsample=ICON_SIZE,
                   metadata=INITIAL_METADATA,
                   key="-VIEW-LOGIN-PASSWORD-")],
        [sg.Button("forgot password", key="-RECOVERY-FROM-LOGIN-")],
        [sg.Text(key="-LOGIN-OUTPUT-")],
    ], size=LOGIN_FRAME_SIZE, border_width=False),
     sg.Push()],
    [sg.Push(), sg.Button("log in", font=(MAIN_FONT, SUBTITLE_SIZE), key="-LOGIN-"), sg.Push()],
    [sg.Text("")]
]

HOME_LAYOUT = [
    [sg.VPush()],
    [ # two centralised columns (frames)
        sg.Push(),
        # column 1 - Friends List
        sg.Frame("", [
            [sg.Text("Friends List:", font=(MAIN_FONT, TITLE_SIZE))],
            [sg.TabGroup([
                [sg.Tab("Friends", [ # friends list
                    [sg.Column([], size=DUAL_COLUMN_SIZE, scrollable=True, vertical_scroll_only=True, key="-FRIENDS-COLUMN-")]
                ], key="-FRIENDS-TAB-")],
                [sg.Tab("Friend Requests", [ # pending requests
                    [sg.Column([], size=DUAL_COLUMN_SIZE, scrollable=True, vertical_scroll_only=True, key="-REQUESTS-COLUMN-")]
                ], key="-REQUESTS-TAB-")],
                [sg.Tab("", [ # user info
                    [sg.Text(font=(MAIN_FONT, SUBSUBTITLE_SIZE), key="-OPEN-USERNAME-")],
                    [
                        sg.Button("add friend", expand_x=True, key="-ADD-FRIEND-"),
                        sg.Button("remove friend", expand_x=True, visible=False, key="-REMOVE-FRIEND-") # hidden unless already friends
                    ],
                    [sg.Button("block", expand_x=True, key="-BLOCK-")],
                    [sg.Button("unblock", expand_x=True, visible=False, key="-UNBLOCK-")],
                    [sg.VPush()],
                    [sg.Button("back", expand_x=True, key="-INFO-BACK-")]
                ], visible=False, key="-USER-TAB-")]
            ],
                selected_background_color = TAB_COLOUR,
                background_color=BACKGROUND_COLOUR,
                tab_background_color=BACKGROUND_COLOUR,
                tab_border_width=False
            )],
        ], size=DUAL_COLUMN_SIZE, border_width=FRAME_BORDER_SIZE),
        # column 2 - Chat Rooms
        sg.Frame("", [
            [sg.Text("Open chat rooms:", font= (MAIN_FONT, TITLE_SIZE))],
            [sg.Frame("", [[sg.TabGroup([
                [sg.Tab("", [
                    #[sg.Text("No open rooms! Click below to open a new room", visible=False, key="-NO-ROOMS-")],
                    #[sg.Button("Create new room", font=(MAIN_FONT, MAIN_BUTTON_SIZE), expand_x=True, k="-NEW-ROOM-")],
                    [sg.Column([[
                        sg.Column([], key="-CHATCOLUMN-A-"),
                        sg.Column([], key="-CHATCOLUMN-B-"),
                        sg.Column([], key="-CHATCOLUMN-C-")
                    ]], expand_x=True, expand_y=True, scrollable=True, vertical_scroll_only=True, key="-CHATROOM-COLUMN-")]
                ], key="-CHATROOMS-TAB-")],
                [sg.Tab("", [[sg.Frame("", [
                    [sg.Push(), sg.Text(font=(MAIN_FONT, SUBTITLE_SIZE), key="-CONFIRM-ROOM-NAME-"), sg.Push()],
                    [sg.Frame("", [
                        [sg.VPush()],
                        [sg.Text(font=(MAIN_FONT, SUBSUBTITLE_SIZE), key="-CONFIRM-HOST-NAME-"), sg.Push()],
                        [sg.Text(font=(MAIN_FONT, SUBSUBTITLE_SIZE), key="-CONFIRM-NUM-MEMBERS-"), sg.Push()],
                        [sg.Button(
                            "",
                            image_filename="media\\back.png",
                            border_width=False,
                            key="-TO-CHATROOMS-TAB-"),
                        sg.Button(
                            "join",
                            font=(MAIN_FONT, SUBTITLE_SIZE),
                            size=(6,1),
                            border_width=5,
                            key="-TO-ROOM-")]], size=ROOM_DETAILS_SIZE, expand_y=True, border_width=False),
                    sg.Frame("", [
                        [sg.Text("Current members:", font=(MAIN_FONT, SUBSUBTITLE_SIZE))],
                        [sg.Frame("", [], expand_x=True, expand_y=True, border_width=False, key="-MEMBERS-FRAME-")]
                    ], expand_y=True)]], expand_y=True)]], visible=False, key="-CONFIRM-TAB-")]],
                expand_y=True,
                selected_background_color = BACKGROUND_COLOUR,
                background_color=BACKGROUND_COLOUR,
                border_width=False,
                tab_border_width=False)]], border_width=False, expand_y=True)]
        ], expand_x=True, expand_y=True, border_width=FRAME_BORDER_SIZE),
        sg.Push()],
    [sg.VPush()]
]

MESSAGING_LAYOUT = [
    [sg.VPush()],
    [sg.Push(), sg.Frame("", [
        [
            sg.Button("", image_filename="media\\back.png", image_subsample=BACK_BUTTON_SIZE, key="-LEAVE-ROOM-"),
            sg.Text("", font=(MAIN_FONT, TITLE_SIZE), key="-ROOM-NAME-"),
            sg.Push(),
            sg.Text("", key="-MEMBERS-")
        ],
        [sg.Multiline(
            reroute_cprint=True,
            expand_x=True,
            expand_y=True,
            autoscroll=True,
            background_color=BACKGROUND_COLOUR,
            border_width=False,
            disabled=True,
            key="-TEXT-OUTPUT-")],
        [
            sg.Text("Type message here:", size=PROMPTBOX_SIZE),
            sg.Input(size=PROMPTBOX_SIZE, key="-MESSAGE-", expand_x=True),
            sg.Button("send", bind_return_key=True, key="-SEND-MESSAGE-"), sg.Push()
        ],
    ], size=MESSAGING_PAGE_SIZE, border_width=1), sg.Push()],
    [sg.VPush()]
]

DM_LAYOUT = [
    [sg.VPush()],
    [sg.Push(), sg.Frame("", [
        [
            sg.Button("", image_filename="media\\back.png", image_subsample=BACK_BUTTON_SIZE, key="-DM-LEAVE-ROOM-"),
            sg.Text("", font=(MAIN_FONT, TITLE_SIZE), key="-DM-USERNAME-"),
            sg.Push(),
        ],
        [sg.Multiline(
            expand_x=True,
            expand_y=True,
            autoscroll=True,
            background_color=BACKGROUND_COLOUR,
            border_width=False,
            disabled=True,
            key="-DM-TEXT-OUTPUT-")],
        [
            sg.Text("Type message here:", size=PROMPTBOX_SIZE),
            sg.Input(size=PROMPTBOX_SIZE, key="-DM-MESSAGE-", expand_x=True),
            sg.Button("send", bind_return_key=True, key="-DM-SEND-MESSAGE-"), sg.Push()
        ],
    ], size=MESSAGING_PAGE_SIZE, border_width=1), sg.Push()],
    [sg.VPush()]
]

CONNECTING_LAYOUT = [
    [sg.Push(), sg.Text("Connecting...", font=(MAIN_FONT, TITLE_SIZE)), sg.Push()],
    [sg.Text("Please wait.")],
]

def create_main_layout(page_tabs):
    """
    new function so the main layout is created in the layouts file,
    and then the page tabs is created
    and the function is called before the main program in gui.py
    """
    layout = [
        [sg.Push(), sg.Frame("", [
    [sg.Text("")],
        [sg.Text("", font=(MAIN_FONT, APP_NAME_SIZE))], #app name
        [sg.Text("")],
        [sg.Push(),
        sg.TabGroup(
            page_tabs,
            selected_background_color = BACKGROUND_COLOUR,
            background_color = BACKGROUND_COLOUR,
            border_width=False,
            tab_border_width=False
        ), sg.Push()],
        ], border_width=False, size=MAIN_FRAME_SIZE), sg.Push()]
    ]
    return layout

def create_new_friend(username, frame_key, button_key, status_index, status_key, unread_key):
    """
    creates a new frame containing the friend's username and status
    """
    status = ("offline", "• online")[status_index]
    status_colour = "grey" if status_index == 0 else "black"
    menu_layout = ["", [f"remove friend::-REMOVE-{username}-", f"block::-BLOCK-{username}-"]]
    new_layout = [[sg.Frame("", [
        [sg.VPush()],
        [sg.Button(
            button_text=f"{username}",
            font=(MAIN_FONT, FRAME_TITLE_SIZE),
            tooltip="Click to chat!",
            right_click_menu=menu_layout,
            border_width=False,
            key=button_key,
        ), sg.Text("",
            key=unread_key
        ), sg.Push(), sg.Text(
            status,
            font=(MAIN_FONT, DESCRIPTION_SIZE),
            text_color=status_colour,
            key=status_key)],
        [sg.VPush()]
    ], expand_x=True, key=frame_key)]]
    return new_layout

def create_new_request(username, frame_key, text_key):
    """
    creates a new frame containing the username of the incoming request
    """
    new_layout = [[sg.Frame("", [
            [sg.VPush()],
        [sg.Text(username, font=(MAIN_FONT, FRAME_TITLE_SIZE), key=text_key)],
        [sg.Button(
            button_text="accept",
            font=(MAIN_FONT, FRAME_TITLE_SIZE),
            key=f"-ACCEPT-{username}-"
        ), sg.Button(
            button_text="decline",
            font=(MAIN_FONT, FRAME_TITLE_SIZE),
            key=f"-DECLINE-{username}-"
        )],
        [sg.VPush()]
    ], expand_x=True, key=frame_key)]]
    return new_layout

def create_new_member(username, frame_key, button_key):
    """
    creates a new frame containing the username of a chat member
    """
    new_layout = [[sg.Frame("", [
        [sg.VPush()],
        [sg.Button(
            button_text=f"{username}",
            font=(MAIN_FONT, FRAME_TITLE_SIZE),
            tooltip="Click for more info",
            border_width=False,
            key=button_key
        )],
        [sg.VPush()]
    ], expand_x=True, key=frame_key)]]
    return new_layout

def update_column(window, new_list, column_name, frame_keyword, text_keyword, func_create_new_row):
    """
    updates a container (eg. friends column or members list)
    """
    excess_frames = True
    counter = 0
    for i in range(len(new_list)): # updates a frame for each item in the list
        if column_name == "-FRIENDS-COLUMN-":
            username, status_index, num_unread = new_list[i]
            status_key = f"-STATUS-{i}-"
            unread_key = f"-UNREAD-{i}-"
        else:
            username = new_list[i]
            status_index, num_unread, status_colour, status_key, unread_key = None, None, None, None, None
        frame_key = f"-{frame_keyword}-{i}-"
        text_key = f"-{text_keyword}-{i}-"

        if window.key_is_good(frame_key): # if the frame exists, overwrite it
            counter += 1
            window[frame_key].update(visible=True)
            window[text_key].update(f"{username}")
            if column_name == "-FRIENDS-COLUMN-":
                status = ("offline", "• online")[status_index]
                status_colour = "grey" if status_index == 0 else "black"
                window[status_key].update(status, text_color=status_colour)
                if num_unread != 0: # if there are unread messages, show the number
                    window[unread_key].update(f"[{num_unread}]")
                    window[unread_key].update(visible=True)
                else: # if no unread messages, hide the number
                    window[unread_key].update(visible=False)
            else:
                window[text_key].update(f"{username}")
        else: # if not enough frames, create a new frame
            excess_frames = False
            if column_name == "-FRIENDS-COLUMN-":
                new_row = func_create_new_row(username, frame_key, text_key, status_index, status_key, unread_key)
                window.extend_layout(window[column_name], new_row)
                if num_unread != 0:  # if there are unread messages, show the number
                    window[unread_key].update(f"[{num_unread}]")
                    window[unread_key].update(visible=True)
                else:  # if no unread messages, hide the number
                    window[unread_key].update(visible=False)
            else:
                new_row = func_create_new_row(username, frame_key, text_key)
                window.extend_layout(window[column_name], new_row)

    while excess_frames: # if there are more frames than needed, hide the rest
        key = f"-{text_keyword}-{counter}-"
        if window.key_is_good(key):
            window[f"-{frame_keyword}-{counter}-"].update(visible=False)
            counter += 1
        else:
            excess_frames = False

def update_chatroom_column(window, chatroom_list):
    """
    takes list of chat rooms and updates the screen to display them
    """
    if len(chatroom_list) == 0: # if there are no rooms available
        window["-NO-ROOMS-"].update(visible=True)
    else:
        for i in range(len(chatroom_list)):
            members_text = f"Members: {str(len(chatroom_list[i]['members']))}"
            key = chatroom_list[i]['id']
            if window.key_is_good(key):
                window[f"-MEMBERS-{i}-"].update(members_text)
            else: # if element does not exist
                columns = ["-CHATCOLUMN-A-", "-CHATCOLUMN-B-", "-CHATCOLUMN-C-"]
                column_index = i % 3
                current_column = columns[column_index]
                new_layout = [[sg.Frame("", [
                [sg.VPush()],
                [sg.Button(
                    button_text=f"{chatroom_list[i]['name']}",
                    font=(MAIN_FONT, FRAME_TITLE_SIZE),
                    tooltip="Click to join!",
                    border_width=False,
                    k=f"-ROOM-{i}-"
                )],
                #[sg.Text(f"Host: {chatroom_list[i]['host']}", font=(MAIN_FONT, DESCRIPTION_SIZE), k=f"-HOST{i}-")],
                [sg.Text(members_text, font=(MAIN_FONT, DESCRIPTION_SIZE), k=f"-MEMBERS-{i}-")],
                [sg.VPush()]
                ], size=ROOM_FRAME_SIZE, key=chatroom_list[i]['id'])]]
                window.extend_layout(window[current_column], new_layout)
    window["-CHATROOM-COLUMN-"].contents_changed()

def update_screen(message_dict, window, current_date):
    """
    procedure to handle updating the display with the most recent messages
    """
    message_type = message_dict["message_type"]

    match message_type:

        case "-TEXT-":  # A message sent from a user to a chat room
            sender = message_dict["sender"]
            content = message_dict["content"] + " "
            time_sent = float(message_dict["time_sent"])
            time_sent_string = "(" + get_time_string(time_sent) + ")"
            date_sent = get_date(time_sent)
            if date_sent != current_date:
                sg.cprint(date_sent, font=(MAIN_FONT, MESSAGE_SIZE), justification="center")
                current_date = date_sent
            sg.cprint(sender, font=(MAIN_FONT, MESSAGE_SENDER_SIZE))
            sg.cprint(content, font=(MAIN_FONT, MESSAGE_SIZE), end="")
            sg.cprint(time_sent_string, font=(MAIN_FONT, TIME_SIZE))
            sg.cprint()

        case "-SENT-":
            sender = "You" + "  "
            content = " " + message_dict["content"] + "   "
            time_sent = float(message_dict["time_sent"])
            time_sent_string = "(" + get_time_string(time_sent) + ")"
            date_sent = get_date(time_sent)
            if date_sent != current_date:
                sg.cprint(date_sent, font=(MAIN_FONT, MESSAGE_SIZE), justification="center")
                current_date = date_sent
            justification = "right"
            sg.cprint(sender, font=(MAIN_FONT, MESSAGE_SENDER_SIZE), justification=justification)
            sg.cprint(time_sent_string, font=(MAIN_FONT, TIME_SIZE), justification=justification, end="")
            sg.cprint(content, font=(MAIN_FONT, MESSAGE_SIZE), justification=justification)
            if message_dict.get("read_receipt") is not None:
                read_receipt_index = message_dict["read_receipt"]
                read_receipt = ("[delivered]    ", "[read]    ")[read_receipt_index]
                sg.cprint(read_receipt, font=(MAIN_FONT, TIME_SIZE), justification=justification)
            sg.cprint()

        case "-JOIN-":  # A message sent by the server when a user joins the chat room
            user = message_dict["user"]
            message = f"{user} joined the chat."
            sg.cprint(message, font=(MAIN_FONT, MESSAGE_SIZE))
            sg.cprint()

            num_members = len(message_dict["members"])
            window["-MEMBERS-"].update("Members: " + str(num_members))

        case "-DISCONNECT-":  # A message sent by the server when a user leaves the chat room
            user = message_dict["user"]
            message = f"{user} has left the chat."
            sg.cprint(message, font=(MAIN_FONT, MESSAGE_SIZE))
            sg.cprint()

            num_members = len(message_dict["members"])
            window["-MEMBERS-"].update("Members: " + str(num_members))

        case "-WELCOME-":
            room_name = message_dict["room_name"]
            message = f"Welcome to {room_name}!"
            sg.cprint(message, font=(MAIN_FONT, MESSAGE_SIZE))
            sg.cprint()

            num_members = len(message_dict["members"])
            window["-MEMBERS-"].update("Members: " + str(num_members))

        case _:
            print("Error: unknown message in update_screen")
            print("message:", message_dict)

    return current_date

def clear_screen(window, text_output):
    """
    sets the message box to be empty and sets the output destination to the correct location
    """
    sg.cprint_set_output_destination(window, text_output)
    window[text_output].update("")

def get_time_string(epoch_time: float):
    """
    translates an epoch time into the local time in the form hh:mm
    """
    time_struct = time.localtime(epoch_time)
    hour, minute = time_struct.tm_hour, time_struct.tm_min
    if hour < 10:
        hour = "0" + str(hour)
    if minute < 10:
        minute = "0" + str(minute)
    time_sent = f"{hour}:{minute}"
    return time_sent

def get_date(epoch_time: float):
    """
    translates an epoch time into the date in the dd.mm.yy
    """
    time_struct = time.localtime(epoch_time)
    date = time.strftime("%d.%m.%Y", time_struct)
    return date