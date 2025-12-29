import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from pystachio_lang.lexer import lexer

data = '''
x = 10;
if (x > 5) {
    print("Test");
    x = x + 1;
}
# This is a comment
'''

lexer.input(data)

while True:
    tok = lexer.token()
    if not tok:
        break
    print(tok)
