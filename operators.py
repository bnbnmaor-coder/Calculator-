from dataclasses import dataclass
from typing import Callable
@dataclass
class Operator:
    priority:int
    num_operands:int
    position:str
    action:callable


def divide(x,y):
    if y==0 :
        raise ValueError("Cannot divide by zero")
    return x/y

def power(x,y):
    if x==0 and y<=0:
        raise ValueError("undefined power")
    if x<0 and y!=int(y):
        raise ValueError("cannot use a fraction as the power of a negative number")
    return pow(x,y)

def modulu(x,y):
    if y==0 :
        raise ValueError("Cannot modulu by zero")
    return x%y

def maximum(x,y):
    if x > y :
        return x
    return y

def minimum(x,y):
    if x < y :
            return x
    return y

def average(x,y):
    return (x+y)/2

def tilda(x):
    return x * (-1)

def factorial(x):
    if x<0 :
        raise ValueError("atseret(!) cannot be negative")
    if x != int(x):
        raise ValueError("Atseret must not be on a decimal number")
    x=int(x)
    num = x
    result = 1
    while(num!=0):
        result *= num
        num -= 1
    return result

def digit_sum(x):
    # Convert number to string
    s = str(x)
    total = 0

    # Loop through each character, convert 
    # to digit, and add to sum
    for ch in s:
        if ch.isdigit():
            total += int(ch)

    return total
       
operators = {"neg":Operator(priority=2,num_operands=1,position="unari",action=(lambda x: -x)),
          "(":Operator(priority=0,num_operands=0,position="open",action=None),
          "+":Operator(priority=1,num_operands=2,position="infix",action=(lambda x,y: x+y)),
          "-":Operator(priority=1,num_operands=2,position="infix",action=(lambda x,y: x-y)),
          "*":Operator(priority=2,num_operands=2,position="infix",action=(lambda x,y: x*y)),
          "/":Operator(priority=2,num_operands=2,position="infix",action=divide),
          "^":Operator(priority=3,num_operands=2,position="infix",action=power),
          "%":Operator(priority=4,num_operands=2,position="infix",action=modulu),
          "$":Operator(priority=5,num_operands=2,position="infix",action=maximum),
          "&":Operator(priority=5,num_operands=2,position="infix",action=minimum),
          "@":Operator(priority=5,num_operands=2,position="infix",action=average),
          "~":Operator(priority=6,num_operands=1,position="prefix",action=tilda),
          "!":Operator(priority=6,num_operands=1,position="postfix",action=factorial),
          "#":Operator(priority=6,num_operands=1,position="postfix",action=digit_sum)}






def main():
    try:
        print(operators["+"].action(3, 4))   # 7
        print(operators["$"].action(3, 7))   # מקסימום 7
        print(operators["&"].action(3, 7))   # 3 מינימום
        print(operators["@"].action(4, 2))   # 3 ממוצע
        print(operators["%"].action(7, 3))   # 1 מודולו
        print(operators["!"].action(5))      # 120 עצרת
        print(operators["#"].action(99))     # 18
        print(operators["#"].action(18))     # 9
        print(operators["#"].action(2.3))    # 5
        print(operators["~"].action(---5))    # 5
        print(operators["!"].action(5))     # 120
        print(operators["!"].action(0))     # 1
        print(operators["/"].action(6, 3))   # 2.0
        print(operators["%"].action(7, 0))   # שגיאה
    
    except ValueError as e:
        print(f"Error caught: {e}")



if __name__ == "__main__":
    main()



