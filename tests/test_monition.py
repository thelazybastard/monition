from monition import monition
import sqlite3
import pytest

def test_monition_pass():
    app = monition.Monition(["list"], sqlite3.connect("./src/monition/database/monition_database.db").cursor())

