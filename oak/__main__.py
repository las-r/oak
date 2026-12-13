import json
import os
import sys
lazy import yaml

# oak
# by las-r

# environment object
class Env(dict):
    def __init__(self, parent=None):
        super().__init__()
        self.parent = parent

    def __getitem__(self, key):
        if key in self:
            return super().__getitem__(key)
        if self.parent is not None:
            return self.parent[key]
        raise KeyError(key)

    def __setitem__(self, key, value):
        if key in self:
            super().__setitem__(key, value)
        elif self.parent is not None and key in self.parent:
            self.parent[key] = value
        else:
            super().__setitem__(key, value)

# function object
class Function:
    def __init__(self, p, b, env):
        self.p = p
        self.b = b
        self.env = env

# exceptions
class Break(Exception): pass
class Continue(Exception): pass
class Return(Exception):
    def __init__(self, x):
        self.x = x

# evaluate node
def e(n, env):
    t, args = next(iter(n.items()))

    match t:
        case "lit":
            return args

        case "set":
            n, x = args
            env[n] = e(x, env)

        case "get":
            n, = args
            return env[n]

        case "bin":
            o, x, y = args
            a = e(x, env)
            match o:
                case "&&": return a and e(y, env)
                case "||": return a or e(y, env)
            b = e(y, env)
            match o:
                case "+": return a + b
                case "-": return a - b
                case "*": return a * b
                case "/": return a / b
                case "%": return a % b
                case "&": return a & b
                case "|": return a | b
                case "^": return a ^ b
                case "<<": return a << b
                case ">>": return a >> b
                case "==": return a == b
                case "!=": return a != b
                case "<": return a < b
                case ">": return a > b
                case "<=": return a <= b
                case ">=": return a >= b

        case "un":
            o, x = args
            match o:
                case "-": return -e(x, env)
                case "~": return ~e(x, env)
                case "!": return not e(x, env)

        case "if":
            c, b, l = args
            if e(c, env): 
                [e(m, env) for m in b]
            else: 
                [e(m, env) for m in l]

        case "loop":
            c, b = args
            while e(c, env):
                try:
                    [e(m, env) for m in b]
                except Break:
                    break
                except Continue:
                    continue

        case "break":
            raise Break

        case "cont":
            raise Continue

        case "func":
            p, b = args
            return Function(p, b, env)

        case "call":
            f, a = args
            fn = e(f, env)
            ea = [e(x, env) for x in a]
            if callable(fn):
                return fn(*ea)
            if len(ea) != len(fn.p):
                raise TypeError("Incorrect number of arguments")
            lenv = Env(fn.env)
            lenv.update(zip(fn.p, ea))
            try:
                [e(m, lenv) for m in fn.b]
            except Return as r:
                return r.x

        case "ret":
            x, = args
            raise Return(e(x, env))

# evaluate ast
def evaluate(ast, env):
    [e(n, env) for n in ast]

# main
def main():
    if len(sys.argv) < 2:
        raise SystemExit("Usage: oak <file>")

    file = sys.argv[1]
    _, ext = os.path.splitext(file)
    ext = ext.lower()
    with open(file, "r", encoding="utf-8") as f:
        if ext == ".json":
            ast = json.load(f)
        elif ext in (".yaml", ".yml"):
            ast = yaml.safe_load(f)
        else:
            raise ValueError(f"Unsupported file type: {ext or 'none'}")

    env = Env()
    env.update([["print", print], ["intinput", lambda v: int(input(v))]])
    evaluate(ast, env)

if __name__ == "__main__":
    main()