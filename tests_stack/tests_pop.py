from stack import create_stack, pop, push, is_empty
from tests_stack.test_creation import read_metadata, read_metadata_with_functions
from tests_stack.tests_peek import print_error_message

print("*"*100)
print("* TEST CREATION VALIDE")
print("*"*100)

result_stack_valide = create_stack(20)
print("le catalogue :")
print(result_stack_valide)
read_metadata(result_stack_valide)
read_metadata_with_functions(result_stack_valide)

print("********************************************")
print("*    TEST POP-001                          ")
print("********************************************")
# POP-001
# retirer le sommet d'une pile vide

sommet = pop(result_stack_valide)

print(f"sommet :{sommet}")
print_error_message(result_stack_valide)

print("********************************************")
print("*    TEST POP-002                          ")
print("********************************************")
# POP-002
result_stack_valide = push(result_stack_valide,(10,20))
result_stack_valide = push(result_stack_valide,(50,-20))
read_metadata_with_functions(result_stack_valide)

# retirer le sommet d'une pile vide
sommet = pop(result_stack_valide)

print(f"sommet :{sommet}")
print_error_message(result_stack_valide)
read_metadata_with_functions(result_stack_valide)

print("********************************************")
print("*    TEST POP-003                          ")
print("********************************************")
# POP-003
result_stack_valide = push(result_stack_valide,(15,20))
result_stack_valide = push(result_stack_valide,(50,-40))
read_metadata_with_functions(result_stack_valide)

# tant que la pile n'est pas vide on retire le sommet
while not is_empty(result_stack_valide):
    sommet = pop(result_stack_valide)
    print(f"sommet retiré est : {sommet}")
    print_error_message(result_stack_valide)
    read_metadata_with_functions(result_stack_valide)
print("fin de la vidange de la pile")
read_metadata_with_functions(result_stack_valide)




