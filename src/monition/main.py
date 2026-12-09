import sys
import sqlite3

from monition import monition

def main() -> None:
    arg = sys.argv[1:]

    if not validate_args(arg):
        print("Invalid usage! Refer to documentation")
        sys.exit(1)

    try:
        connection = sqlite3.connect("./src/monition/database/monition_database.db")
        cursor = connection.cursor()
    except Exception:
        print("UNABLE TO OPEN DATABASE! TRY AGAIN LATER!")
        sys.exit(1)

    
    app = monition.Monition(arg, cursor)


    
def validate_args(arg):
    if not arg:
        return False

    if len(arg) == 2 and arg[0].lower().strip() == "remove":
        return True

    if arg[0] in ["list", "add", "notioff", "notion"]:
        return True

    return False

