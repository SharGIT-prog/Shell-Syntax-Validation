# Importing lex
import ply.lex as lex

# List of token names. This is always required
tokens = (
    'DECLARE',
    'DASH_A',
    'ID',
    'EQUALS',
    'LPAREN',
    'RPAREN',
    'LBRACKET',
    'RBRACKET',
    'DOLLAR_LBRACE',
    'RBRACE',
    'DOLLAR',
    'STRING',
    'NUMBER',
)

# Regular expression rules for simple tokens
t_DECLARE = r'declare'
t_DASH_A = r'-a'
t_EQUALS = r'='
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_LBRACKET = r'\['
t_RBRACKET = r'\]'
t_DOLLAR_LBRACE = r'\$\{'
t_RBRACE = r'\}'
t_DOLLAR = r'\$'

# A regular expression rule with some action code
def t_STRING(t):
    r'\"([^\\\n]|(\\.))*?\"|\'([^\\\n]|(\\.))*?\''
    return t

def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t

def t_ID(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    if t.value == 'declare':
        t.type = 'DECLARE'
    return t

# A string containing ignored characters (spaces and tabs)
t_ignore = ' \t'

# Error handling rule
def t_error(t):
    print(f"Illegal character '{t.value[0]}' at line {t.lineno}")
    t.lexer.skip(1)

# Building the lexer
lexer = lex.lex()
