def VerifyLogin(username, password):
    # This function verifies the login credentials
    # For demonstration purposes, we will use a hardcoded username and password
    valid_username = "admin"
    valid_password = "password123"

    if username == valid_username and password == valid_password:
        return True
    else:
        return False
    
print(VerifyLogin("admin", "password123"))  # This should return True