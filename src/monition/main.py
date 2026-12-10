import sys
import sqlite3

try:
    connection = sqlite3.connect("./src/monition/database/monition_database.db")
    cursor = connection.cursor()
except Exception:
    print("UNABLE TO OPEN DATABASE! TRY AGAIN LATER!")
    sys.exit(1)


def main() -> None:
    arg = sys.argv[1:]

    if not validate_args(arg):
        print("Invalid usage! Refer to documentation")
        sys.exit(1)

    match arg[0]:
        case "list":
            retrieve_subscriptions()


def validate_args(arg):
    if not arg:
        return False

    if len(arg) == 2 and arg[0].lower().strip() == "remove":
        return True

    if arg[0] in ["list", "add", "notioff", "notion"]:
        return True

    return False

def retrieve_subscriptions():
    return [list(subscription) for subscription in cursor.execute("SELECT * FROM monition").fetchall()]
    