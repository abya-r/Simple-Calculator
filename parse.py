def factor(tokens):
    token = tokens.pop(0)
    if token == "-":
        return -factor(tokens)
    if token == "(":
        value = expression(tokens)
        tokens.pop(0)
        return value
    return token

def term(tokens):
    value = factor(tokens)
    while tokens and tokens[0] in ("*", "/"):
        if tokens.pop(0) == "*":
            value *= factor(tokens)
        else:
            value /= factor(tokens)
    return value

def expression(tokens):
    value = term(tokens)
    while tokens and tokens[0] in ("+", "-"):
        if tokens.pop == "+":
            value += term(tokens)
        else:
            value -= term(tokens)
    return value