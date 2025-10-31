# Importing lex
import ply.lex as lex

# List of token names. This is always required
tokens = (
    'WHILE',
    'LBRACKET',
    'RBRACKET',
    'VAR',
    'LT',
    'NUMBER',
    'DO',
    'ECHO',
    'STRING',
    'DONE',
    'COLON',
    'SEMICOLON'
)

# Regular expression rules for simple tokens
t_WHILE = r'while'
t_LBRACKET = r'\['
t_RBRACKET = r'\]'
t_LT = r'-lt'
t_DO = r'do'
t_DONE = r'done'
t_ECHO = r'echo'
t_COLON = r':'
t_SEMICOLON = r';'

# A regular expression rule with some action code
def t_VAR(t):
    r'\$[a-zA-Z_][a-zA-Z0-9_]*'
    return t

def t_STRING(t):
    r'\"([^\\\n]|(\\.))*?\"'
    return t

def t_NUMBER(t):
    r'\d+'
    return t

# A string containing ignored characters (spaces and tabs)
t_ignore = ' \t'

# Error handling rule
def t_error(t):
    print(f"Illegal character '{t.value[0]}'")
    t.lexer.skip(1)

# Building the lexer
lexer = lex.lex()
