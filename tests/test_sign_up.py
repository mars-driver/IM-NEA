from modules import sign_up

def test_valid_new_username():
    assert sign_up.valid_new_username("johnsmith") == True
    assert sign_up.valid_new_username("newaccount") == True
    assert sign_up.valid_new_username("newUser123") == True
    assert sign_up.valid_new_username("john.smith") == False
    assert sign_up.valid_new_username("john smith") == False
    assert sign_up.valid_new_username("john_smith") == False
    assert sign_up.valid_new_username("") == False

def test_valid_email():
    assert sign_up.valid_email("john.smith@gmail.com") == True
    assert sign_up.valid_email("john.smithgmail.com") == False
    assert sign_up.valid_email("john.smith@gmailcom") == False
    assert sign_up.valid_email("john.smith@") == False
    assert sign_up.valid_email("@gmail.com") == False
    assert sign_up.valid_email("@") == False
    assert sign_up.valid_email("@.") == False

def test_valid_password():
    assert sign_up.valid_password("myPassword123!") == True
    assert sign_up.valid_password("n0tVerySecure!") == True
    assert sign_up.valid_password("Guy_Number_3") == True
    assert sign_up.valid_password("9Charas!!") == True
    assert sign_up.valid_password("8Chars!!") == True
    assert sign_up.valid_password("7Chars!") == False
    assert sign_up.valid_password("pswrd") == False
    assert sign_up.valid_password("invalidpassword") == False
    assert sign_up.valid_password("pswrd!") == False
    assert sign_up.valid_password("psw0rd") == False
    assert sign_up.valid_password("Pswrd") == False
    assert sign_up.valid_password("myPassword") == False
    assert sign_up.valid_password("myPassword123") == False
    assert sign_up.valid_password("mypassword123!") == False
    assert sign_up.valid_password("myPassword!") == False
    assert sign_up.valid_password("PASSWORD123!") == False
    assert sign_up.valid_password("Pass1!") == False
