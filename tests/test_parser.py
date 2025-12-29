import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from pystachio_lang.parser import parser

data = '''
x = 10;
if (x > 5) {
    print("Test");
    x = x + 1;
}
'''

result = parser.parse(data)
print(result)
