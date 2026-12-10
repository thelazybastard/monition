import sys
import sqlite3
import re

from tabulate import tabulate

try:
    connection = sqlite3.connect("./database/monition_database.db")
    cursor = connection.cursor()
except sqlite3.OperationalError:
    print("UNABLE TO OPEN DATABASE! TRY AGAIN LATER!")
    sys.exit(1)


def main() -> None:
    arg = sys.argv[1:]

    if not validate_args(arg):
        print("Invalid usage! Refer to documentation")
        sys.exit(1)

    check_database()

    match arg[0]:
        case "list":  
            print(retrieve_subscriptions())
        case "add":
            try:
                add_subscription(arg[1])
            except ValueError as e:
                print(e)
                sys.exit(1)
        case "remove":
            remove_subs(arg[1])
        case "purge":
            purge_subs()


def validate_args(arg):
    if not arg:
        return False

    argument = arg[0].lower().strip()
    arg_len = len(arg) == 2
    if (arg_len and argument == "remove") or (arg_len and argument == "add") or argument in ["list", "add", "purge"]:
        return True

    return False

def check_database():
    cursor.execute("CREATE TABLE IF NOT EXISTS monition(subscription TEXT, due INTEGER, price REAL)")
    connection.commit()

def retrieve_subscriptions():
    headers = ["subscription", "due", "price"]
    fields = [list(subscription) for subscription in cursor.execute("SELECT * FROM monition").fetchall()]
    return tabulate(fields, headers, tablefmt="grid")

def add_subscription(sub):
    due = input("When is it due? (YYYY-DD-MM): ")
    price = input("Price: ")

    check_due = re.match(r"^\d\d\d\d-\d\d-\d\d$", due)
    check_price = re.match(r"^\$\d?\d\d.\d\d$", price)
    
    if not (check_due and check_price):
        raise ValueError("INVALID USE OF ADDING SUBSCRIPTION MORON")

    cursor.execute("INSERT INTO monition VALUES(?, ?, ?)", (sub, due, price))
    connection.commit()

def remove_subs(sub):
    cursor.execute("DELETE FROM monition WHERE subscription = ?", (sub,))
    connection.commit()

def purge_subs():
    if input("Are you sure? (press 'y'): ").lower().strip() == "y":
        cursor.execute("DROP TABLE monition")    
    else:
        print("abort deletion!")