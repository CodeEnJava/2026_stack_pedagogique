from stack import create_stack, push, pop
from tests_stack.test_creation import read_metadata_with_functions

exp_npi = "528*+42/-5-73*+"

obj_stack = create_stack(4)


def operation(_el, _op1, _op2):
    if _el == "+":
        return _op1 + _op2
    elif _el == "-":
        return _op1 - _op2
    elif _el == "*":
        return _op1 * _op2
    return _op1 / _op2



for el in exp_npi:
    if el.isnumeric():
        obj_stack = push(obj_stack,int(el))
        print("-"*10)
        print("push nombre")
        read_metadata_with_functions(obj_stack)
        print("-" * 10)
    else:
        op2 =  pop(obj_stack)
        op1 =  pop(obj_stack)
        print("-" * 10)
        print("pop op2 et op 1")
        read_metadata_with_functions(obj_stack)
        print("-" * 10)
        result = operation(el,op1,op2)
        obj_stack = push(obj_stack, float(result))
        print("push résultat")
        read_metadata_with_functions(obj_stack)
        print("-" * 10)

result = pop(obj_stack)
print(f"Résultat = {result}")



