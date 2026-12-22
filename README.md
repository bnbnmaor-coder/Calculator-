# Calculator

A calculator that receives an expression as a string and calculates the result.
It is written in pure Python: no `eval`, and no external libraries
(only the built-in `pow` is used).

## Requirements

- Python 3.14
- pytest (install pytest), only needed for running the tests

## Usage

```
python main.py
enter a bitui: 3+4*2
3+4*2 = 11.0
enter a bitui: -2^2
-2^2 = -4.0
enter a bitui: (3+4
(3+4 -> Error: There cannot be a open parentheses without a close one
enter a bitui: quit
```
Type `quit` to exit. Invalid input prints an error message and the program
keeps running.

## Supported operators

`+` = adition
`-` = subtraction
`*` = multiplication
`/` = division
`^` = power
`%` = modulo
`$` = maximum
`&` = minimum
`@` = average
`~` = negation
`!` = factorial
`#` = digit sum

## Project structure

File - Responsibility;

`tokenizer.py` - Splits the text into tokens and classifies each minus;
`operators.py` - One table with the priority, position and action of every operator;
`evaluator.py` - Calculates the tokens using two stacks (operands and operators);
`main.py` - Entry point and input loop;
`tests/test_calculator.py` - Automatic tests;

## Running the tests

```
python -m pytest
```

The tests suite has 48 tests: 5 invalid inputs, 8 edge cases, 15 simple
expressions and 20 complex expressions.

## Design decisions

- **A single operators table.** Priority, position (prefix, infix, postfix)
  and the action of every operator are in one dictionary. Adding an
  operator means adding one line, without changing the tokenizer or the
  evaluator (Open/Closed principle - SOLID).
- **Separation of responsibilities.** The tokenizer only splits text, the
  evaluator only calculates, and `main.py` only handles input and output
  (Single Responsibility principle - SOLID).
- **Parentheses as a table entry.** `(` is stored in the table with the
  lowest priority, so the evaluator stops on it without a special case.
- **Errors are `ValueError`.** Every invalid input raises `ValueError` with
  a clear message, and `main.py` catches it, so the program never crashes.

## Known limitations

- Numbers must start and end with a digit: `.5` and `5.` are errors.
- `0^0`, `0^-1` (base=0 ,power<0), `-1^0.5` (base<0 ,1>power>-1) : are errors.
- `#` accepts only positive numbers, and numbers too large or too small to
  be written without an exponent(e) are rejected.
- Results are `float`, so `3+4*2` prints `11.0`.
