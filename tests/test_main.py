from monition import main

def test_validate_args_pass():
    assert main.validate_args(["list"]) == True
    assert main.validate_args(["add"]) == True
    assert main.validate_args(["remove", "foo"]) == True
    assert main.validate_args(["notioff"]) == True
    assert main.validate_args(["notion"]) == True

def test_validate_args_fail():
    assert main.validate_args(["foo"]) == False
    assert main.validate_args(["I AM EVIL MALICIOUS HORRIBLE DEVIOUS HACKER"]) == False
    assert main.validate_args(["bar"]) == False
    assert main.validate_args(["delete foo bar foobar"]) == False
    assert main.validate_args([]) == False
