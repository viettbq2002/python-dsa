import itertools
import string

DICT_URL = "files\wordlists-vn1k.txt"


def brute_force(original_password, charset, max_length):
    """
    Brute force with a given charset
    """
    for length in range(1, max_length + 1):
        for attempt in itertools.product(charset, repeat=length):
            attempt_password = "".join(attempt)
            print("Trying: " + attempt_password)
            if attempt_password == original_password:
                return attempt_password
    return None


def dictionary_attack(password):
    with open(DICT_URL, "r") as file:
        for line in file:
            print("try: " + line)
            if line.strip() == password:
                return password
    return None


def run_brute_force():
    password = "hello"
    charset = string.ascii_lowercase
    max_length = 5
    result = brute_force(password, charset, max_length)
    if result:
        print("Password found: " + result)
    else:
        print("Password not found")


def run_dictionary_acttack():
    original_password = input("Enter password to hack: ")
    find_password = dictionary_attack(original_password)
    if find_password is None:
        print("Cannot find password")
        return
    print("brutce force passwrod: " + find_password)
