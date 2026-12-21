from tokenizer import tokenize
from evaluator import evaluate

def main():
    while True:
        expr =  input("enter a bitui: ")
        if expr == 'quit':
            break
        try:
            print(expr, "=", evaluate(tokenize(expr)))
        except ValueError as e:
            print(expr, "-> Error:", e)
    
if __name__ == "__main__":
    main()

