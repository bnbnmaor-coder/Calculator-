from operators import operators
from tokenizer import tokenize

def apply_top (numbers,ops):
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
        else:         
            while ops and operators[ops[-1]].priority >= operators[symbol].priority:
                apply_top(numbers, ops)
            ops.append(symbol)
            i += 1

    while ops: 
        apply_top(numbers, ops)
                    



    return numbers[0]


def main():
    print(evaluate(tokenize("3 + 4 * 2")))   # 11.0
    print(evaluate(tokenize("8 / 4 / 2")))   # 1.0
    print(evaluate(tokenize("8 - 3")))       # 5.0
    print(evaluate(tokenize("2 * 3 + 4")))   # 10.0
if __name__ == "__main__":
    main()

