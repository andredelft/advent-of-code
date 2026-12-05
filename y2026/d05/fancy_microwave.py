from lib.math import get_highest_power
import re


def append(n: int, a: str):
    return 10 * n + int(a)


def multiply(n: int, a: str):
    return n * int(a)


def divide(n: int, a: str):
    return n // int(a)


def replace(n: int, a: str, b: str):
    return int(str(n).replace(a, b))


def octal(n: int, highest_power=None):
    if highest_power == None:
        highest_power = get_highest_power(n, 8)

    if highest_power == 0:
        return n

    for a in range(1, 9):
        factor = a * 8**highest_power

        if factor > n:
            return (a - 1) * 10**highest_power + octal(
                n - ((a - 1) * 8**highest_power), highest_power=highest_power - 1
            )


def backspace(n: int):
    return int(str(n)[:-1] or 0)


def press_button(n: int, button: str):
    if m := re.match(r"\[(\d)\]", button):
        value = append(n, *m.groups())
    elif m := re.match(r"\[\*(\d)\]", button):
        value = multiply(n, *m.groups())
    elif m := re.match(r"\[/(\d)\]", button):
        value = divide(n, *m.groups())
    elif m := re.match(r"\[(\d)->(\d)\]", button):
        value = replace(n, *m.groups())
    elif button == "[oct]":
        value = octal(n)
    elif button == "[bksp]":
        value = backspace(n)
    else:
        raise ValueError(f"Button {button} not recognized")

    if value >= 10000:
        return n

    return value
