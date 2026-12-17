from dataclasses import dataclass
import math
@dataclass
class operator:
    priority:int
    num_operands:int
    position:str
    action:callable





def modulu(x,y):
    return x%y

def max(x,y):
    if x > y :
        return x
    return y

def min(x,y):
    if x < y :
            return x
    return y

def average(x,y):
    return (x+y)/2

def tilda():
    pass

def factorial(x):
    num = x
    result = 1
    while(num!=0):
        result *= num
        num -= 1
    return result

def digit_sum(x):
    pass
       
operators = {"+":operator(priority=1,num_operands=2,position="infix",action=(lambda x,y: x+y)),
          "-":operator(priority=1,num_operands=2,position="infix",action=(lambda x,y: x-y)),
          "*":operator(priority=2,num_operands=2,position="infix",action=(lambda x,y: x*y)),
          "/":operator(priority=2,num_operands=2,position="infix",action=(lambda x,y: x/y)),
          "^":operator(priority=3,num_operands=2,position="infix",action=(lambda x,y: pow(x,y))),
          "%":operator(priority=4,num_operands=2,position="infix",action=modulu),
          "&":operator(priority=5,num_operands=2,position="infix",action=max),
          "&":operator(priority=5,num_operands=2,position="infix",action=min),
          "@":operator(priority=5,num_operands=2,position="infix",action=average),
          "~":operator(priority=6,num_operands=2,position="prefix",action=tilda),
          "!":operator(priority=6,num_operands=1,position="postfix",action=factorial),
          "#":operator(priority=6,num_operands=1,position="postfix",action=digit_sum)}


print(operators["+"].action(3, 4))   # 7




