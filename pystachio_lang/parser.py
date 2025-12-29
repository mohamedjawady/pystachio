import ply.yacc as yacc
from .lexer import tokens
from . import ast_nodes as ast

precedence = (
    ('left', 'BW_OR'),
    ('left', 'BW_XOR'),
    ('left', 'BW_AND'),
    ('left', 'EQ', 'NEQ', 'GT', 'LT'),
    ('left', 'LSHIFT', 'RSHIFT'),
    ('left', 'PLUS', 'MINUS'),
    ('left', 'TIMES', 'DIVIDE'),
)

def p_program(p):
    '''program : statements'''
    p[0] = ast.Block(p[1])

def p_statements_multiple(p):
    '''statements : statements statement'''
    p[0] = p[1] + [p[2]]

def p_statements_single(p):
    '''statements : statement'''
    p[0] = [p[1]]

def p_statement_assign(p):
    '''statement : ID EQUALS expression SEMI'''
    p[0] = ast.Assign(p[1], p[3])

def p_statement_expr(p):
    '''statement : expression SEMI'''
    p[0] = p[1]

def p_statement_if(p):
    '''statement : IF LPAREN expression RPAREN block'''
    p[0] = ast.If(p[3], p[5])

def p_statement_if_else(p):
    '''statement : IF LPAREN expression RPAREN block ELSE block'''
    p[0] = ast.If(p[3], p[5], p[7])

def p_statement_while(p):
    '''statement : WHILE LPAREN expression RPAREN block'''
    p[0] = ast.While(p[3], p[5])

def p_block(p):
    '''block : LBRACE statements RBRACE'''
    p[0] = ast.Block(p[2])

def p_expression_binop(p):
    '''expression : expression PLUS expression
                  | expression MINUS expression
                  | expression TIMES expression
                  | expression DIVIDE expression
                  | expression EQ expression
                  | expression NEQ expression
                  | expression GT expression
                  | expression LT expression
                  | expression BW_AND expression
                  | expression BW_OR expression
                  | expression BW_XOR expression
                  | expression LSHIFT expression
                  | expression RSHIFT expression'''
    p[0] = ast.BinOp(p[1], p[2], p[3])

def p_expression_group(p):
    '''expression : LPAREN expression RPAREN'''
    p[0] = p[2]

def p_expression_number(p):
    '''expression : NUMBER'''
    p[0] = ast.Number(p[1])

def p_expression_string(p):
    '''expression : STRING'''
    p[0] = ast.String(p[1])

def p_expression_bytes(p):
    '''expression : BYTES'''
    p[0] = ast.Bytes(p[1])

def p_expression_name(p):
    '''expression : ID'''
    p[0] = ast.Var(p[1])

def p_expression_call(p):
    '''expression : ID LPAREN arguments RPAREN'''
    p[0] = ast.Call(p[1], p[3])

def p_arguments_multiple(p):
    '''arguments : arguments COMMA expression'''
    p[0] = p[1] + [p[3]]

def p_arguments_single(p):
    '''arguments : expression'''
    p[0] = [p[1]]

def p_arguments_empty(p):
    '''arguments : '''
    p[0] = []

def p_error(p):
    if p:
        print(f"Syntax error at '{p.value}' line {p.lineno}")
    else:
        print("Syntax error at EOF")

import os

# Build the parser
# Generate parsetab.py in the same directory as this file to avoid cluttering root
output_dir = os.path.dirname(os.path.abspath(__file__))
parser = yacc.yacc(outputdir=output_dir, debug=False) # debug=True generates parser.out

