from . import ast_nodes as ast

class Transpiler:
    def __init__(self):
        self.indent_level = 0

    def compile(self, node):
        # Generate header with imports
        header = "import sys\nimport time\nimport struct\n\n"
        # Since logic needs indentation, wrap in a main block or just run top level.
        # Top level is fine for a script.
        body = self.visit(node)
        return header + body

    def indent(self):
        return '    ' * self.indent_level

    def visit(self, node):
        method_name = f'visit_{type(node).__name__}'
        visitor = getattr(self, method_name, self.generic_visit)
        return visitor(node)

    def generic_visit(self, node):
        raise Exception(f'No compile method for {type(node).__name__}')

    def visit_Block(self, node):
        result = []
        for statement in node.statements:
            stmt_code = self.visit(statement)
            # If the statement is an expression or assignment, it might not end with newline?
            # Assign and Expr return strings.
            # We assume statements return a full line of code (without newline at end sometimes)
            result.append(self.indent() + stmt_code)
        return '\n'.join(result)

    def visit_Number(self, node):
        return str(node.value)

    def visit_String(self, node):
        # Use repr to handle quotes safely
        return repr(node.value)

    def visit_Bytes(self, node):
        return repr(node.value)

    def visit_Var(self, node):
        return node.name

    def visit_BinOp(self, node):
        left = self.visit(node.left)
        right = self.visit(node.right)
        op = node.op
        # Python operators map 1:1 mostly
        return f"({left} {op} {right})"

    def visit_Assign(self, node):
        value = self.visit(node.value)
        return f"{node.name} = {value}"

    def visit_If(self, node):
        cond = self.visit(node.condition)
        self.indent_level += 1
        then_block = self.visit(node.then_branch)
        self.indent_level -= 1
        
        code = f"if {cond}:\n{then_block}"
        
        if node.else_branch:
            self.indent_level += 1
            else_block = self.visit(node.else_branch)
            self.indent_level -= 1
            code += f"\n{self.indent()}else:\n{else_block}"
            
        return code

    def visit_While(self, node):
        cond = self.visit(node.condition)
        self.indent_level += 1
        body = self.visit(node.body)
        self.indent_level -= 1
        return f"while {cond}:\n{body}"

    def visit_Call(self, node):
        func_name = node.func_name
        args = [self.visit(arg) for arg in node.args]
        args_str = ", ".join(args)

        # Mapping built-ins
        if func_name == 'print':
            return f"print({args_str})"
        elif func_name == 'input':
            return f"input({args_str})"
        elif func_name == 'sleep':
            return f"time.sleep({args_str})"
        elif func_name == 'len':
            return f"len({args_str})"
        elif func_name == 'get':
            # get(obj, index) -> obj[index]
            return f"{args[0]}[{args[1]}]"
        elif func_name == 'ord':
            return f"ord({args_str})"
        elif func_name == 'chr':
            return f"chr({args_str})"
        elif func_name == 'bytes':
            # bytes implementation varies slightly based on arg
            # In interpreter: bytes(int) or bytes(str). Python handles bytes(int) right. 
            # bytes(str) needs encoding. 
            # To simplify, we'll map to python's bytes, but careful with string arg.
            if len(args) == 0: return "bytes()"
            # It's hard to check type at compile time. 
            # We'll assume usage matches python or generated code handles it.
            # Let's map to efficient runtime helper or direct call.
            return f"bytes({args_str}, 'utf-8') if isinstance({args[0]}, str) else bytes({args_str})"
        elif func_name == 'open':
            return f"open({args_str})"
        elif func_name == 'read':
            return f"{args[0]}.read({', '.join(args[1:])})"
        elif func_name == 'write':
            return f"{args[0]}.write({args[1]})"
        elif func_name == 'close':
            return f"{args[0]}.close()"
        elif func_name == 'seek':
             return f"{args[0]}.seek({args[1]})"
        elif func_name == 'pack':
            # pack(fmt, v...) -> struct.pack(fmt, v...)
            return f"struct.pack({args_str})"
        elif func_name == 'unpack':
             return f"list(struct.unpack({args_str}))"

        return f"{func_name}({args_str})"
