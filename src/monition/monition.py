import sqlite3

class CannotSaveToDatabaseDoSomething(Exception):
    pass

class Monition:
    def __init__(self, args, cursor):
        self.command = args[0].lower().strip()
        self.query = "" if len(args) == 1 else args[1].lower().strip()
        self.cursor = cursor

    