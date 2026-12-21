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
    signs = []   #sign_minus stack
    sign_count = 0
    i=0
    
    while i != len(tokens):
        kind = tokens[i][0]
        symbol = tokens[i][1]

        if kind == 'number':
            if sign_count % 2 == 1:
                numbers.append(float(symbol)*-1)
            else:
                numbers.append(float(symbol))
            resolve_prefix(numbers,ops)
            sign_count = 0
            i += 1

        elif kind == 'openSograim':
            signs.append(sign_count%2)
            sign_count = 0 
            ops.append(symbol) 
            i += 1

        elif kind == 'closeSograim'  :
            if sign_count != 0:
                raise ValueError("minus cannot come at the end")
            if i>0 and tokens[i-1][0] == 'openSograim':
                raise ValueError("There cannot be parentheses with nothing inside")
            while ops and ops[-1] != '(':
                apply_top(numbers,ops)
            if not ops:
                raise ValueError("There cannot be a close parentheses without an open one")  
            ops.pop()
            if signs.pop() % 2 == 1:
                numbers[-1] = -numbers[-1]
            resolve_prefix(numbers,ops)
            i += 1

        elif kind == 'sign_minus':
            sign_count += 1
            i += 1

        elif kind == 'unary_minus':
            ops.append("neg")
            i += 1
        else:
            if sign_count != 0:
                raise ValueError("minus cannot come before a operator")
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
    if sign_count != 0:
        raise ValueError("minus cannot come at the end")
    while ops: 
        if ops[-1] == '(':
            raise ValueError("There cannot be a open parentheses without a close one")  
        apply_top(numbers, ops)
                    
    if not len(numbers) == 1:
        raise ValueError("Syntax error")


    return numbers[0]


def main():
    for expr in ["-2^2", "--2^2", "(-2^2)", "-5-3*5", "-2*3", "2^-2", "-(3+4)", "-", "-3!", "-123#"]:
    #expr =  input("enter a bitui: ")
        try:
            print(expr, "->", evaluate(tokenize(expr)))
        except ValueError as e:
            print(expr, "-> Error:", e)
    
if __name__ == "__main__":
    main()

