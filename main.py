from GUI import gui # my gui.py file

# CONSTANTS
HOMEHOST = "oasthouse.hopto.org"
MY_PORT = 13108

currenthost = HOMEHOST

gui.run_client(currenthost, MY_PORT)