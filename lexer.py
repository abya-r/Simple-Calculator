def tokenise(text):
    for symbol in "+-*/()":
        text = text.replace(symbol, f" {symbol} ") # adding spaces in order to use eval()
    tokens = []
    for t in text.split():
        if t in "+-*/()":
            tokens.append(t)
        else:
            tokens.append(float(t))
    return tokens
