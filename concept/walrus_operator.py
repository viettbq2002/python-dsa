# Example 1 using with loop
# without walrus operator
def enter_something():
    line = input("Enter: ")
    while line != "exit":
        print(f"You typed: {line}")
        line = input("Enter: ")


def enter_something_2():
    while (line := input("Enter: ")) != "exit":
        print(f"You typed: {line}")


# Example 2  Using in an if condition
# Before
def with_if_condition():
    value = len(s := "Hello world")
    if value > 5:
        print(f"string '{s}' has {value} characters")


def with_if_condition_2():
    if (value := len(s := "Hello world")) > 5:
        print(f"string '{s}' has {value} characters")

