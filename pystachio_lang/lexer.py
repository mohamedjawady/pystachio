import ply.lex as lex

tokens = (
    'NUMBER',
    'STRING',
    'PLUS',
    'MINUS',
    'TIMES',
    'DIVIDE',
    'LPAREN',
    'RPAREN',
    'LBRACE',
    'RBRACE',
    'SEMI',
    'ID',
    'EQUALS',
    'GT',
    'LT',
    'EQ',
    'NEQ',
    'COMMA',
    'BW_AND',
    'BW_OR',
    'BW_XOR',
    'LSHIFT',
    'RSHIFT',
    'BYTES',
)

reserved = {
    'if': 'IF',
    'else': 'ELSE',
    'while': 'WHILE',
}

tokens += tuple(reserved.values())

t_PLUS    = r'\+'
t_MINUS   = r'-'
t_TIMES   = r'\*'
t_DIVIDE  = r'/'
t_LPAREN  = r'\('
t_RPAREN  = r'\)'
t_LBRACE  = r'\{'
t_RBRACE  = r'\}'
t_SEMI    = r';'
t_EQUALS  = r'='
t_GT      = r'>'
t_LT      = r'<'
t_EQ      = r'=='
t_NEQ     = r'!='
t_COMMA   = r','
t_BW_AND  = r'&'
t_BW_OR   = r'\|'
t_BW_XOR  = r'\^'
t_LSHIFT  = r'<<'
t_RSHIFT  = r'>>'

t_ignore  = ' \t'

def t_BYTES(t):
    r'b\"([^\\\n]|(\\.))*?\"'
    t.value = eval(t.value) 

    return t

def t_STRING(t):
    r'\"([^\\\n]|(\\.))*?\"'
    t.value = t.value[1:-1] 

    return t

def t_NUMBER(t):
    r'0[xX][0-9a-fA-F]+|0[bB][01]+|\d+(\.\d+)?'
    if 'x' in t.value or 'X' in t.value:
        t.value = int(t.value, 16)
    elif 'b' in t.value or 'B' in t.value:
         t.value = int(t.value, 2)
    elif '.' in t.value:
        t.value = float(t.value)
    else:
        t.value = int(t.value)
    return t

def t_ID(t):
    r'[a-zA-Z_][a-zA-Z_0-9]*'
    t.type = reserved.get(t.value, 'ID')    

    return t

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_COMMENT(t):
    r'\#.*'
    pass

def t_error(t):
    print(f"Illegal character '{t.value[0]}'")
    t.lexer.skip(1)

lexer = lex.lex()