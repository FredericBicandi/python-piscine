import sys


def check(number: int) -> None:
    if number % 2 == 0:
        print("I'm Even")
    else:
        print("I'm Odd")
    return


try:
    args = len(sys.argv)
    if args == 1:
        sys.exit(0)
    assert args == 2, "more than one argument is provided"
    try:
        number = int(sys.argv[1])
    except ValueError:
        raise AssertionError("argument is not an integer")
    check(number)
except AssertionError as e:
    print(f"AssertionError: {e}")
