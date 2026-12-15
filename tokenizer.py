def tokenizer(text):
    tokens = []
    i = 0
    while i < len(text):
        # whitespace - skips tabs and space
        if text[i] == " " or text[i] == "\t":
            i += 1
        # text is digit or '.'
        elif text[i].isdigit() or text[i] == ".":
            seen_dot = False
            start = i
            # לולאה למען הכנסת מספרים עשרוניים או בעלי 2 ספרות ויותר
            while (i < len(text)) and (text[i] == '.' or text[i].isdigit()):
                if text[i] == '.':
                    if seen_dot:
                        raise ValueError("two dots in a number is not acceptable")
                    seen_dot = True
                i += 1
            tokens.append(("number", text[start:i]))
        # text has to be an operand or sograim
        else:
            operators = "+-*/^%$&@~!#"
            sograim = "()"
            #text is sograim
            if text[i] in sograim:
                if text[i] == "(":
                    tokens.append(("openSograim", text[i]))
                else:
                    tokens.append(("closeSograim", text[i]))
                i += 1
            #text is an operator 
            elif text[i] in operators:
                if text[i] == '-':
                    if len(tokens)==0:
                        tokens.append(("unari_minus", text[i]))
                    elif tokens[-1][0] == "unari_minus" or tokens[-1][0] == "openSograim":
                        tokens.append(("unari_minus", text[i]))
                    elif tokens[-1][0] == "number" or tokens[-1][0] == "closeSograim" or tokens[-1][1] =='!' or tokens[-1][1] =='#':
                        tokens.append(("subtraction_minus", text[i]))
                    else:
                        tokens.append(("sign_minus", text[i]))

                else:
                    tokens.append(("operator", text[i]))
                i += 1
            #text is not valid 
            else:
                raise ValueError(f"Unkown character: {text[i]}")


    return tokens


def main():
    while True: 
        x = input("enter a bitui: ")
        if x == "q":
            break
        arr = tokenizer(x)
        print(arr)


if __name__ == "__main__":
    main()

