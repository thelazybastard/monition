from monition import monition
import sqlite3
import pytest

def test_monition():
    app = monition.Monition(["list"], sqlite3.connect("./src/monition/database/monition_database.db").cursor())

    assert app.command == "list"
    assert type(app.cursor) == sqlite3.Cursor

    app2 = monition.Monition(["remove"], sqlite3.connect("./src/monition/database/monition_database.db").cursor())

    assert app2.command == "remove"
    assert app2.query == ""



