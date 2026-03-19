from src.my_advanced_lib.core.decorators import timer


@timer
def hello():
    print("Hello World")


hello()