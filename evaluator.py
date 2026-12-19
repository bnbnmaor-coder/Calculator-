from operators import operators
from tokenizer import tokenize

def apply_top (numbers,ops):
        if not len(numbers)>1:
            raise ValueError("Syntax error")
        y = numbers.pop()
        x = numbers.pop()
        op = ops.pop()
        result  = operators[op].action(x,y)
        numbers.append(result)


def evaluate(tokens):
    numbers= []  #numbers stack
    ops = []     #operators stack
    i=0
    
    while i != len(tokens):
        kind = tokens[i][0]
        symbol = tokens[i][1]

        if kind == 'number':
            numbers.append(float(symbol))
            i += 1

        elif kind == 'openSograim':
            ops.append(symbol) 
            i += 1

        elif kind == 'closeSograim'  :
            if ops[-1] == '(':
                raise ValueError("There cannot be parentheses with nothing inside")
            while ops and ops[-1] != '(':
                apply_top(numbers,ops)
            if not ops:
                raise ValueError("There cannot be a close parentheses without an open one")  
            ops.pop()
            i += 1

        else:         
            while ops and operators[ops[-1]].priority >= operators[symbol].priority:
                apply_top(numbers, ops)
            ops.append(symbol)
            i += 1

    while ops: 
        if ops[-1] == '(':
            raise ValueError("There cannot be a open parentheses without a close one")  
        apply_top(numbers, ops)
                    
    if not len(numbers) == 1:
        raise ValueError("Syntax error")


    return numbers[0]


def main():
    for expr in ["(3 + 4) * 2", "2 * (3 + 4)", "((2 + 3) * 4)", "3 + 4)", "(3 + 4", "()", "3 4", "", "3 *"]:
        try:
            print(expr, "->", evaluate(tokenize(expr)))
        except ValueError as e:
            print(expr, "-> Error:", e)
    
if __name__ == "__main__":
    main()

