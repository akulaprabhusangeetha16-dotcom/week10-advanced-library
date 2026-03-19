from src.my_advanced_lib.core.context_managers import SafeFileHandler


def test_file_handler():
    filename = "test.txt"

    with SafeFileHandler(filename, "w") as f:
        f.write("hello")

    with open(filename, "r") as f:
        content = f.read()

    assert content == "hello"