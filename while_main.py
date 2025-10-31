from lexer import lexer
from parser import parser

while True:
    data = input("Enter your input: ")
    lexer.input(data)
    parsed = parser.parse(data)
    if parsed:
        print("Accepted")
        print("Parsed Output:", parsed)
