# Importing yacc
import ply.yacc as yacc

# Get the token map from the lexer
from lexer import tokens

def p_statement(p):
    '''statement : array_decl
                 | array_assign
                 | array_index_assign
                 | array_access'''
    p[0] = p[1]

def p_array_decl(p):
    'array_decl : DECLARE DASH_A ID'
    p[0] = ('array_declaration', p[3])

def p_array_assign(p):
    'array_assign : ID EQUALS LPAREN element_list RPAREN'
    p[0] = ('array_assignment', p[1], p[4])

def p_array_index_assign(p):
    'array_index_assign : ID LBRACKET index RBRACKET EQUALS value'
    index_val = p[3][1] if isinstance(p[3], tuple) else p[3]
    if isinstance(p[6], str):
        string_val = p[6].strip('"').strip("'")
    else:
        string_val = p[6]
    p[0] = ('array_index_assignment', p[1], index_val, string_val)

def p_value(p):
    '''value : STRING
             | NUMBER'''
    p[0] = p[1]

def p_array_access(p):
    'array_access : DOLLAR_LBRACE ID LBRACKET index RBRACKET RBRACE'
    index_val = p[4][1] if isinstance(p[4], tuple) else p[4]
    p[0] = ('array_access', p[2], index_val)

def p_element_list(p):
    '''element_list : element
                    | element element_list'''
    if len(p) == 2:
        p[0] = [p[1]]
    else:
        p[0] = [p[1]] + p[2]

def p_element(p):
    '''element : NUMBER
               | STRING
               | expression'''
    if isinstance(p[1], str):
        p[0] = p[1].strip('"').strip("'")
    elif isinstance(p[1], tuple):
        p[0] = str(p[1][1])
    else:
        p[0] = str(p[1])

def p_expression(p):
    '''expression : DOLLAR ID
                  | NUMBER
                  | STRING'''
    if len(p) == 3:
        p[0] = ('expression', p[2])
    else:
        if isinstance(p[1], str):
            p[0] = ('expression', p[1].strip('"').strip("'"))
        else:
            p[0] = ('expression', p[1])

def p_index(p):
    '''index : NUMBER
             | expression'''
    if isinstance(p[1], tuple):
        p[0] = p[1]
    else:
        p[0] = p[1]

# Error rule for syntax errors
def p_error(p):
    if p:
        print(f"Syntax error near token '{p.value}' at line {p.lineno}")
        print(f"Unexpected token type: {p.type}")
    else:
        print("Syntax error at end of input")
    exit(1)

# Build the parser
parser = yacc.yacc()
