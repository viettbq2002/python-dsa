# decorator is the function that extends behavior of another function

from functools import wraps


def add_sprinkles(func):
    def wrapper():
        print("**You add sprinkles**")
        func()

    return wrapper


def add_sprinkles_with_type(type):
    def decorator(func):
        @wraps(func)
        def wrapper():
            print(f"You add {type} sprinkles")
            func()

        return wrapper

    return decorator


@add_sprinkles_with_type("chocolate")
def get_ice_cream():
    print("here is your ice cream 🍧")


def authorize(func):
    def wrapper():
        print("You are authorized")
        func()

    return wrapper
