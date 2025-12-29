# Pystachio 🥜

A simple, interpreted toy programming language written in Python using PLY. 
Implements pure computation with controlled side effects.

## Features

- **Syntax**: C-like braces `{}` and semicolons `;`.
- **Variables**: Dynamic typing (integers, floats, strings, bytes).
- **Control Flow**: `if`, `else`, `while` loops.
- **Arithmetic & Logic**: `+`, `-`, `*`, `/`, `>`, `<`, `==`, `!=`.
- **Bitwise Operations**: `&`, `|`, `^`, `<<`, `>>`.
- **Byte Support**: Hex (`0xFF`), Binary (`0b10`), Byte Strings (`b"data"`).
- **Built-in Functions**:
  - `print(...)`: Print to console.
  - `input(...)`: Read from stdin.
  - `sleep(seconds)`: Pause execution.
  - `len(obj)`, `get(obj, index)`: Sequence operations.
  - `ord(char)`, `chr(int)`: Character conversion.
  - `pack(fmt, values...)`, `unpack(fmt, data)`: Struct packing/unpacking.
  - `open`, `read`, `write`, `close`, `seek`: File I/O.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/mohamedjawady/pystachio.git
   cd pystachio
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Run a Script
```bash
python main.py examples/sample.pist
```

### REPL (Interactive Mode)
```bash
python main.py
```

## Example Code

```c
x = 10;
if (x > 5) {
    print("Hello Pystachio!");
}

# Bitwise and Bytes
b = 0xFF;
mask = 0b1111;
res = b & mask;
print("Result:", res);

# File IO
f = open("test.txt", "w");
write(f, "Hello File");
close(f);
```

## Project Structure
- `pystachio_lang/`: Core language implementation (Lexer, Parser, Interpreter, AST).
- `examples/`: Sample Pystachio scripts.
- `tests/`: Unit tests.
- `main.py`: Entry point.

## License
MIT
