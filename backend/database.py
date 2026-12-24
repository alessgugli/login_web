import sqlite3

class Database:
    def __init__(self):
        self.connection = sqlite3.connect('users.db', check_same_thread=False)
        self.cursor = self.connection.cursor()

    # Check if the username exists in the database
    def check_username_exists(self, username):
        self.cursor.execute("SELECT 1 FROM user WHERE user=?", (username,))
        return self.cursor.fetchone() 

    # Login method to check if the username and password match
    def login(self, username, password):
        self.cursor.execute("SELECT * FROM user WHERE user=? AND password=?", (username, password))
        return self.cursor.fetchone()
