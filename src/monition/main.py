import sys

def main() -> None:
    arg = sys.argv[1:]
    
def validate_args(arg):
    if len(arg) == 2 and arg[0].lower().strip() == "remove":
        return True

    if arg[0] in ["list", "add", "notioff", "notion"]:
        return True

    return False

