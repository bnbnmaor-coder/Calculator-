from dataclasses import dataclass
from typing import Callable


@dataclass
class Operator:
    priority: int
    num_operands: int
    position: str
    action: Callable


def divide(x, y):
    if y == 0:
        raise ValueError("Cannot divide by zero")
    return x/y


def power(x, y):
    if x == 0 and y <= 0:
        raise ValueError("undefined power")
    if x < 0 and y != int(y):
        raise ValueError(
            "cannot use a fraction as the power of a negative number")
    try:
        return pow(x, y)
    # number is too large
    except OverflowError:
        raise ValueError("result of power is too large")


def modulu(x, y):
    if y == 0:
        raise ValueError("Cannot modulu by zero")
    return x % y


def maximum(x, y):
    if x > y:
        return x
    return y


def minimum(x, y):
    if x < y:
        return x
    return y


def average(x, y):
    return (x+y)/2


def tilda(x):
    return x * (-1)


def factorial(x):
    # atseret on a negative number '-2!' - invalid
    if x < 0:
        raise ValueError("atseret(!) cannot be negative")
    # atseret on a decimal number 'o.5!' - invalid
    if x != int(x):
        raise ValueError("Atseret must not be on a decimal number")
    x = int(x)
    num = x
    result = 1
    while (num != 0):
        result *= num
        num -= 1
    return result


def digit_sum(x):
    # number is negative '-3#' - invalid
    if x <= 0:
        raise ValueError("# works only on positive numbers")
    # Convert number to string
    s = str(x)
    # number is too big or too small
    if "e" in s:
        raise ValueError("number is too large or too small to sum")
    total = 0

    for ch in s:
        if ch.isdigit():
            total += int(ch)

    return total


operators = {"neg": Operator(priority=2, num_operands=1, position="unari",
                             action=(lambda x: -x)),
             "(": Operator(priority=0, num_operands=0, position="open",
                           action=None),
             "+": Operator(priority=1, num_operands=2, position="infix",
                           action=(lambda x, y: x+y)),
             "-": Operator(priority=1, num_operands=2, position="infix",
                           action=(lambda x, y: x-y)),
             "*": Operator(priority=2, num_operands=2, position="infix",
                           action=(lambda x, y: x*y)),
             "/": Operator(priority=2, num_operands=2, position="infix",
                           action=divide),
             "^": Operator(priority=3, num_operands=2, position="infix",
                           action=power),
             "%": Operator(priority=4, num_operands=2, position="infix",
                           action=modulu),
             "$": Operator(priority=5, num_operands=2, position="infix",
                           action=maximum),
             "&": Operator(priority=5, num_operands=2, position="infix",
                           action=minimum),
             "@": Operator(priority=5, num_operands=2, position="infix",
                           action=average),
             "~": Operator(priority=6, num_operands=1, position="prefix",
                           action=tilda),
             "!": Operator(priority=6, num_operands=1, position="postfix",
                           action=factorial),
             "#": Operator(priority=6, num_operands=1, position="postfix",
                           action=digit_sum)}
