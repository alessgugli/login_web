import backend.database as database

db = database.Database()
input_username = input("Enter your username: ")
# Check if the username exists in the database
if db.check_username_exists(input_username):
    input_password = input("Enter your password: ")
    user = db.login(input_username, input_password)
    # Check if the login was successful
    if(user):
        print("Login successful!")
    else:
        print("Login failed!")
else:
    print("Username does not exist.")