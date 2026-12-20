import ast
import operator

def add (a: float, b: float) -> float:
    return a+b

def subtract (a: float, b: float) -> float:
    return a-b

def multiply (a: float, b: float) -> float:
    return a*b

def divide(a: float, b: float) -> float:
    if b==0:
        raise ZeroDivisionError("can't divide by zero")
    return a/b

# mapping ast binary operator node types to math functions

OPERATIONS = {
    ast.Add: add,
    ast.Sub: subtract,
    ast.Mult: multiply,
    ast.Div: divide,
}

UNARY_OPERATIONS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}

