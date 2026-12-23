import sqlite3

class Database:
    def __init__(self):
        self.connection = sqlite3.connect('users.db')
        self.cursor = self.connection.cursor()

    def login(self, username, password):
        self.cursor.execute("SELECT * FROM user WHERE user=? AND password=?", (username, password))
        return self.cursor.fetchone()
