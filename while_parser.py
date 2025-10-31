# Importing yacc
import ply.yacc as yacc
# Get the token map from the lexer
from lexer import tokens

def p_while_statement_standard(p):
    'while_statement : WHILE LBRACKET condition RBRACKET DO command DONE'
    p[0] = ('while_loop', p[3], p[6])

def p_while_statement_semicolon(p):
    'while_statement : WHILE LBRACKET condition RBRACKET SEMICOLON DO command SEMICOLON DONE'
    p[0] = ('while_loop_semicolon', p[3], p[7])

def p_while_statement_infinite(p):
    'while_statement : WHILE COLON SEMICOLON DO command DONE'
    p[0] = ('while_loop_infinite', 'true', p[5])

def p_while_statement_infinite_semicolon(p):
    'while_statement : WHILE COLON SEMICOLON DO command SEMICOLON DONE'
    p[0] = ('while_loop_infinite_semicolon', 'true', p[5])

def p_condition(p):
    'condition : VAR LT NUMBER'
    p[0] = ('condition', p[1], p[2], p[3])

def p_command(p):
    'command : ECHO STRING'
    p[0] = ('command', p[1], p[2])

# Error rule for syntax errors
def p_error(p):
    if p:
        print(f"Syntax error near token '{p.value}' at line {getattr(p, 'lineno', '?')}")
        print(f"Unexpected token type: {p.type}")
    else:
        print("Syntax error: Unexpected end of input (possibly missing 'done' or ']')")
    exit(1)

# Build the parser
parser = yacc.yacc()
