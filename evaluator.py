from operators import operators


def resolve_prefix(numbers, ops):
    """Apply pending prefix operators on top of the stack.
        Args:
            numbers stack,operators stack
    """
    if ops and operators[ops[-1]].position == "prefix":
        apply_top(numbers, ops)


def apply_top(numbers, ops):
    """Apply the operator on top of the stack on its operands.
        Args:
            numbers stack,operators stack
    """
    op = ops.pop()
    count = operators[op].num_operands
    if len(numbers) < count:
        raise ValueError("Syntax error")
    else:
        if count == 2:
            y = numbers.pop()
            x = numbers.pop()
            result = operators[op].action(x, y)
            numbers.append(result)
        elif count == 1:
            x = numbers.pop()
            result = operators[op].action(x)
            numbers.append(result)


def evaluate(tokens):
    """Calculate the result of a tokenized expression.
        Args:
            tokens: A list of (kind, value) tuples, as returned by tokenize.
        Returns:
            The result of the calculation.
        Raises:
            ValueError: minus at the end of the expression,
            parentheses with nothing inside,
            an extra open or close parentheses,
            minus before an operator,
            two tildes in a row,
            and when an operator fails, such as division by zero.
    """
    numbers = []  # numbers stack
    ops = []  # operators stack
    signs = []  # sign_minus stack
    sign_count = 0
    i = 0

    while i != len(tokens):
        kind = tokens[i][0]
        symbol = tokens[i][1]
        # text is a number
        if kind == 'number':
            if sign_count % 2 == 1:
                numbers.append(float(symbol)*-1)
            else:
                numbers.append(float(symbol))
            resolve_prefix(numbers, ops)
            sign_count = 0
            i += 1
        # text is a '('
        elif kind == 'openSograim':
            signs.append(sign_count % 2)
            sign_count = 0
            ops.append(symbol)
            i += 1
        # text is a ')'
        elif kind == 'closeSograim':
            # too many minuses in the parentheses
            if sign_count != 0:
                raise ValueError("minus cannot come at the end")
            # empty parenteses '()'
            if i > 0 and tokens[i-1][0] == 'openSograim':
                raise ValueError(
                    "There cannot be parentheses with nothing inside")
            # calculate whats inside the parentheses
            while ops and ops[-1] != '(':
                apply_top(numbers, ops)
            # an extra close parentheses
            if not ops:
                raise ValueError(
                    "There cannot be a close parentheses without an open one")
            ops.pop()
            # handle minuses sequence
            if signs.pop() % 2 == 1:
                numbers[-1] = -numbers[-1]
            resolve_prefix(numbers, ops)
            i += 1

        # sign minus
        elif kind == 'sign_minus':
            sign_count += 1
            i += 1
        # unary minus
        elif kind == 'unary_minus':
            ops.append("neg")
            i += 1
        # operator : '+-*/^%$&@~!#'
        else:
            # sign minus that came before a operator
            if sign_count != 0:
                raise ValueError("minus cannot come before a operator")
            position = operators[symbol].position
            if position == "postfix":
                ops.append(symbol)
                apply_top(numbers, ops)

            elif position == "prefix":
                # two tildas in a row
                if ops and operators[ops[-1]].position == "prefix":
                    raise ValueError("A tilde cannot follow another tilde")
                ops.append(symbol)
            # infix:
            else:
                while (ops and
                       operators[ops[-1]].priority
                       >= operators[symbol].priority):
                    apply_top(numbers, ops)
                ops.append(symbol)
            i += 1
    # extra minuses after the calculation is over
    if sign_count != 0:
        raise ValueError("minus cannot come at the end")
    # after going through all tokens, complete calculation:
    while ops:
        if ops[-1] == '(':
            raise ValueError(
                "There cannot be a open parentheses without a close one")
        apply_top(numbers, ops)
    # at the end there must be only one number in `numbers` (the result)
    if not len(numbers) == 1:
        raise ValueError("Syntax error")

    return numbers[0]
