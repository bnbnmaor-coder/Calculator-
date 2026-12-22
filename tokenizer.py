def tokenize(text):
    """Split a math expression into a list of classified tokens.
    Args:
        A math expression as string("3 + 4 * 2").
    Returns:
        A list of (kind, value) tuples. The kind is one of: number,
        operator, openSograim, closeSograim, unary_minus, sign_minus
        or subtraction_minus.
    Raises:
        ValueError: contains an unknown character,
            or contains an unacceptable number such as ".5", "5." or "1.2.3".
    """
    tokens = []
    i = 0
    operators = "+-*/^%$&@~!#"
    sograim = "()"
    while i < len(text):
        # whitespace - skips tabs and space
        if text[i] == " " or text[i] == "\t":
            i += 1
        # text is digit or '.'
        elif text[i].isdigit() or text[i] == ".":
            # בדיקה אם המספר מתחיל בנקודה
            if text[i] == '.':
                raise ValueError(
                    "number cannot start with a dot, change to: 0.__")

            seen_dot = False
            start = i
            # לולאה למען הכנסת מספרים עשרוניים או בעלי 2 ספרות ויותר

            while (i < len(text)) and (text[i] == '.' or text[i].isdigit()):
                if text[i] == '.':
                    # בדיקה אם נקודה הופיע כבר- למנוע פעמיים נקודה במספר
                    if seen_dot:
                        raise ValueError(
                            "two dots in a number is not acceptable")
                    seen_dot = True
                i += 1
            # בדיקה אם מספר נגמר בנקודה
            if not text[i-1].isdigit():
                raise ValueError("number cannot end with a dot")

            tokens.append(("number", text[start:i]))
        # text has to be an operator or sograim
        else:
            # text is sograim
            if text[i] in sograim:
                if text[i] == "(":
                    tokens.append(("openSograim", text[i]))
                else:
                    tokens.append(("closeSograim", text[i]))
                i += 1
            # text is an operator
            elif text[i] in operators:
                if text[i] == '-':
                    if len(tokens) == 0:
                        tokens.append(("unary_minus", text[i]))
                    elif (tokens[-1][0] == "unary_minus"
                          or tokens[-1][0] == "openSograim"):
                        tokens.append(("unary_minus", text[i]))
                    elif (tokens[-1][0] == "number"
                          or tokens[-1][0] == "closeSograim"
                          or tokens[-1][1] == '!' or tokens[-1][1] == '#'):
                        tokens.append(("subtraction_minus", text[i]))
                    else:
                        tokens.append(("sign_minus", text[i]))

                else:
                    tokens.append(("operator", text[i]))
                i += 1
            # text is not valid
            else:
                raise ValueError(f"Unknown character: {text[i]}")

    return tokens
