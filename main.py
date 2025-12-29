import sys
from pystachio_lang.parser import parser
from pystachio_lang.interpreter import Interpreter

def run_file(filename):
    with open(filename, 'r') as f:
        code = f.read()

    ast = parser.parse(code)
    interpreter = Interpreter()
    interpreter.visit(ast)

def repl():
    interpreter = Interpreter()
    print("Pystachio REPL (type 'exit' to quit)")
    while True:
        try:
            text = input('>> ')
            if text == 'exit':
                break
            if not text.strip():
                continue

            # Simple hack to allow expressions in REPL without semicolon
            if not text.endswith(';') and not text.endswith('}'):
                 # Try adding semicolon for simple expressions
                 try_text = text + ';'
                 try:
                     ast = parser.parse(try_text)
                     if ast:
                         result = interpreter.visit(ast)
                         if result is not None:
                             print(result)
                         continue
                 except:
                     pass

            ast = parser.parse(text)
            if ast:
                interpreter.visit(ast)
        except Exception as e:
            print(f"Error: {e}")

if __name__ == '__main__':
    if len(sys.argv) > 1:
        if sys.argv[1] == '--compile':
            if len(sys.argv) < 3:
                print("Usage: python main.py --compile <file>")
                sys.exit(1)
            
            filename = sys.argv[2]
            with open(filename, 'r') as f:
                code = f.read()
            
            ast = parser.parse(code)
            
            from pystachio_lang.compiler import Transpiler
            transpiler = Transpiler()
            py_code = transpiler.compile(ast)
            
            # Write to temp .py file then compile
            py_filename = filename + ".py" # e.g. script.pist.py
            with open(py_filename, 'w') as f:
                f.write(py_code)
                
            import py_compile
            import os
            try:
                # Compile to .pyc in same dir
                py_compile.compile(py_filename, cfile=filename + 'c', doraise=True)
                print(f"Compiled to {filename}c")
            finally:
                # Cleanup intermediate py file
                if os.path.exists(py_filename):
                    os.remove(py_filename)

        else:
            run_file(sys.argv[1])
    else:
        repl()
