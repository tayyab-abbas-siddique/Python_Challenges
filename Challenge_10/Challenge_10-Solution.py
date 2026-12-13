# Define a function to check the password
def check_password(password):

    # Compare the entered password
    if password == "python123":
        return "Access Granted"

    # Return this message if the password is incorrect
    return "Access Denied"


# Get a password from the user
user_password = input("Enter your password: ")

# Display the result
print(check_password(user_password))
