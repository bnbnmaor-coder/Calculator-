import pytest
from tokenizer import tokenize
from evaluator import evaluate


def calc(expr):
    return evaluate(tokenize(expr))


# 5 בדיקות על קלטים לא תקינים
@pytest.mark.parametrize("expr", [
    "3^*2",     # סימנים במקום אסור
    "abc",      # מחרוזת אקראית
    "",         # קלט ריק
    " \t  ",    # רווחים וטאבים בלבד
    "2-+2",     # פלוס אינו סימן (לפי הדף)
])
def test_invalid(expr):
    with pytest.raises(ValueError):
        calc(expr)


# 8 בדיקות על מקרי קצה
@pytest.mark.parametrize("expr", [
    "(3+4",
    "3+4)",
    "2++2",
    "()",
    "8/0",
    "0^-1",
    "(-8)^0.5",
    "~~3",
])
def test_edge_cases(expr):
    with pytest.raises(ValueError):
        calc(expr)


# 15 בדיקות פשוטות
@pytest.mark.parametrize("expr, expected", [
    ("2+5*3", 17),
    ("7@3!", 6.5),
    ("7$2", 7),
    ("7&2", 2),
    ("2^3", 8),
    ("2^3^2", 64),
    ("8/4*2", 4),
    ("10%4", 2),
    ("~5", -5),
    ("5!", 120),
    ("123#", 6),
    ("2-3", -1),
    ("2--3", 5),
    ("-2^2", -4),
    ("2+-2", 0),
])
def test_simple(expr, expected):
    assert calc(expr) == expected


# 20 בדיקות מורכבות
@pytest.mark.parametrize("expr, expected", [
    ("2 + --(3+4) * 2^2 - 6/3", 28),
    ("((2+3)*4) - (6/2) + 5^2", 42),
    ("10 + 2*(3+4) - (8%3)^2", 20),
    ("2 + (-2)^2 * (3+1) + 0", 18),
    ("(2+3) * (4-1) + 7 $ 10", 25),
    ("100 / (5*(2+3)) + 3 ^ 2", 13),
    ("~(3 + 4) * 2 + 5! / 4", 16),
    ("2 * -(3 + 4) - -5 * 2", -4),
    ("(-2^2) + 3 * (4 - 1) + 1", 6),
    ("((1+2)*(3+4)) - (10 % 4) + 5", 24),
    ("20 / 4 / 5 + 2 ^ 3 ^ 2 - 60", 5),
    ("2 + 3 * 4 ^ 2 / 8 - (7 @ 3)", 3),
    ("123# + 5! - (4+2) * 3 + 1", 109),
    ("(((2+3))) * (10 - 8) ^ 2 + 1", 21),
    ("8 & (3 + 4) * 2 $ 5 - 1", 34),
    ("2 ^ -(1 + 1) * 8 + 10 - 0.5", 11.5),
    ("(10 - 2 * 3) ^ 2 / 4 + 7 % 4", 7),
    ("-3! + 10 * (2 - 1) + 20 / 5", 8),
    ("1.5 * 4 + (0.5 + 0.25) * 4 - 1", 8),
    ("99## + 2 * (3 ^ 2) - 18 / 3", 21),
])
def test_complex(expr, expected):
    assert calc(expr) == pytest.approx(expected)
