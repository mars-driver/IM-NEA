from GUI import gui # my gui.py file

# CONSTANTS
HOMEHOST = "oasthouse.hopto.org"
SCHOOLHOST = "10.56.83.181"
CAFEHOST = "10.56.81.167"
CHROMEHOST = "10.97.161.172"
LOCALHOST = "127.0.0.1"
GRANNYHOST = "192.168.1.138"
MARSHOST = "10.58.50.14"
MY_PORT = 13108

currenthost = CHROMEHOST

# test data

class Account:
    def __init__(self, new_username, new_hashed_password, new_salt, new_locked):
        self.username = new_username
        self.hashed_password = new_hashed_password
        self.salt = new_salt
        self.locked = new_locked

gui.GUI_main(currenthost, MY_PORT)

# accounts info for testing:
# existinguser1, correctPassw0rd!
# janeSmith123, super_Secure123, LOCKED
# marsjdriver, Tp1tmlltwfmiatsnwy!mb

# todo: add dm notification, update login to challenge instead of password (dont need to store hash?)