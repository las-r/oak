# Oak
A minimal, language-independent AST backend.

## Getting Started
```sh
python oak.py <yourfile.(json|yaml)>
```
Evaluating YAML files requires `pyyaml`:
```sh
pip install pyyaml
```

## Storage and Evaluation
Oak ASTs are stored as lists of nodes. The evaluator can parse from JSON or YAML.

## Nodeset
```
- {"lit": V}               Literal
- {"set": [n, x*]}         Variable set
- {"get": [n]}             Variable get
- {"bin": [o, x*, y*]}     Binary operator
- {"un": [o, x*]}          Unary operator
- {"if": [c, b*[], e*[]]}  If condition
- {"loop": [c, b*[]]}      While loop
- {"break"}                Break
- {"cont"}                 Continue
- {"func": [p[], b*[]]}    Function definition
- {"call": [f(), a*[]]}    Function call
- {"ret": [x*]}            Return
```