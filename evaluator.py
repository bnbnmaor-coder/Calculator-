from operators import operators
from tokenizer import tokenize

def resolve_prefix(numbers, ops):
    if ops and operators[ops[-1]].position == "prefix":
        apply_top(numbers, ops)

def apply_top (numbers,ops):
        op = ops.pop()
        count = operators[op].num_operands
        if len(numbers) < count:
            raise ValueError("Syntax error")
        else:
            if count==2:
                y = numbers.pop()
                x = numbers.pop()
                result  = operators[op].action(x,y)
                numbers.append(result)
            elif count == 1 :
                x = numbers.pop() 
                result = operators[op].action(x)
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
            resolve_prefix(numbers,ops)
            i += 1

        elif kind == 'openSograim':
            ops.append(symbol) 
            i += 1

        elif kind == 'closeSograim'  :
            if i>0 and tokens[i-1][0] == 'openSograim':
                raise ValueError("There cannot be parentheses with nothing inside")
            while ops and ops[-1] != '(':
                apply_top(numbers,ops)
            if not ops:
                raise ValueError("There cannot be a close parentheses without an open one")  
            ops.pop()
            resolve_prefix(numbers,ops)
            i += 1

        else:
            position = operators[symbol].position
            if position == "postfix":
                ops.append(symbol)
                apply_top(numbers,ops)  

            elif position == "prefix":
                if ops and operators[ops[-1]].position == "prefix":
                    raise ValueError("A tilde cannot follow another tilde")
                ops.append(symbol)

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
    for expr in ["~3", "~(3+4)", "2 + ~3", "~~3", "~", "2 * ~3", "~3!", "2 ^ ~3"]:
    #expr =  input("enter a bitui: ")
        try:
            print(expr, "->", evaluate(tokenize(expr)))
        except ValueError as e:
            print(expr, "-> Error:", e)
    
if __name__ == "__main__":
    main()

