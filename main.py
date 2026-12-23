import database

db = database.Database()
user = db.login('giulia_bianchi', 'hash_pass_02')
if(user):
    print("Login successful!")
else:
    print("Login failed!")