# Oak
A minimal, language-independent AST backend.

## Getting Started
```sh
pip install git+https://github.com/las-r/oak
python oak.py <yourfile.(json|yaml)>
```

Evaluating YAML files requires `pyyaml`:
```sh
pip install pyyaml
```

## Storage and Evaluation
Oak ASTs are stored as lists of nodes. The evaluator can parse from a JSON file or YAML file.

### Node Structure
The basic node structure can be represented as:
```json
{ "type": [arg1, arg2, ...] }
```
or in YAML:
```yaml
- type:
    - arg1
    - arg2
    - ...
```

The only exception to this structure are `lit`, which takes in a single raw value, along with `break` and `cont`, which take in nothing. Also note that some node types will take lists of nodes as arguments (see `if`, `loop`, `func`, or `call`)

It's generally recommended to use YAML to store raw asts, since it's more readable and compact than JSON, though JSON is easier for a parser to target.

## Nodeset
```yaml
- { "lit": V }               Literal
- { "set": [n, x*] }         Variable set
- { "get": [n] }             Variable get
- { "bin": [o, x*, y*] }     Binary operator
- { "un": [o, x*] }          Unary operator
- { "if": [c, b*[], e*[]] }  If condition
- { "loop": [c, b*[]] }      While loop
- { "break" }                Break
- { "cont" }                 Continue
- { "func": [p[], b*[]] }    Function definition
- { "call": [f(), a*[]] }    Function call
- { "ret": [x*] }            Return
```
