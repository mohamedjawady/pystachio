import time
from . import ast_nodes as ast

class Interpreter:
    def __init__(self):
        self.environment = {}

    def visit(self, node):
        method_name = f'visit_{type(node).__name__}'
        visitor = getattr(self, method_name, self.generic_visit)
        return visitor(node)

    def generic_visit(self, node):
        raise Exception(f'No visit_{type(node).__name__} method')

    def visit_Block(self, node):
        result = None
        for statement in node.statements:
            result = self.visit(statement)
        return result

    def visit_Number(self, node):
        return node.value

    def visit_String(self, node):
        return node.value

    def visit_Bytes(self, node):
        return node.value

    def visit_BinOp(self, node):
        left = self.visit(node.left)
        right = self.visit(node.right)

        if node.op == '+':
            return left + right
        elif node.op == '-':
            return left - right
        elif node.op == '*':
            return left * right
        elif node.op == '/':
            return left / right
        elif node.op == '>':
            return left > right
        elif node.op == '<':
            return left < right
        elif node.op == '==':
            return left == right
        elif node.op == '!=':
            return left != right
        elif node.op == '&':
            return left & right
        elif node.op == '|':
            return left | right
        elif node.op == '^':
            return left ^ right
        elif node.op == '<<':
            return left << right
        elif node.op == '>>':
            return left >> right
        raise Exception(f"Unknown operator: {node.op}")

    def visit_Assign(self, node):
        value = self.visit(node.value)
        self.environment[node.name] = value
        return value

    def visit_Var(self, node):
        name = node.name
        if name in self.environment:
            return self.environment[name]
        raise Exception(f"Variable '{name}' not found")

    def visit_If(self, node):
        if self.visit(node.condition):
            self.visit(node.then_branch)
        elif node.else_branch:
            self.visit(node.else_branch)

    def visit_While(self, node):
        while self.visit(node.condition):
            self.visit(node.body)

    def visit_Call(self, node):
        func_name = node.func_name
        args = [self.visit(arg) for arg in node.args]

        if func_name == 'print':
            print(*args)
        elif func_name == 'input':
            if args:
                return input(str(args[0]))
            return input()
        elif func_name == 'sleep':
            if args:
                time.sleep(args[0])
        elif func_name == 'open':
            return open(*args)
        elif func_name == 'read':
            f = args[0]
            count = args[1] if len(args) > 1 else -1
            return f.read(count)
        elif func_name == 'write':
            f = args[0]
            data = args[1]
            return f.write(data)
        elif func_name == 'close':
            args[0].close()
        elif func_name == 'seek':
            args[0].seek(args[1])
        elif func_name == 'pack':
            import struct
            fmt = args[0]
            values = args[1:]
            return struct.pack(fmt, *values)
        elif func_name == 'unpack':
            import struct
            fmt = args[0]
            data = args[1]
            result = struct.unpack(fmt, data)
            # If struct.unpack returns a tuple, return it as a list so it's mutable if needed, 
            # though Pystachio doesn't strictly have list mutations yet.
            return list(result)
        elif func_name == 'get':
            obj = args[0]
            index = args[1]
            return obj[index]
        elif func_name == 'len':
            return len(args[0])
        elif func_name == 'bytes':
            if len(args) > 0:
                 if isinstance(args[0], int):
                     return bytes(args[0])
                 return bytes(args[0], 'utf-8')
            return bytes()
        elif func_name == 'ord':
            return ord(args[0])
        elif func_name == 'chr':
            return chr(args[0])
        else:
            raise Exception(f"Function '{func_name}' not defined")
