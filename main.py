from lexer import tokenise
from parse import Parser

def calculate(text):
    tokens = tokenise(text)
    return expression(tokens)

def main():
    print("Calculator. Type 'q' to quit.")
    while True:
        text = input("> ")
        if text == "q" or text == "Q":
            break
        print(calculate(text))

if __name__ == "__main__":
    main()
