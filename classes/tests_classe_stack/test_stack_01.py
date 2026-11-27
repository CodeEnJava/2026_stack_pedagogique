from classes.Stack import Stack

# test Créer une pile de 3 éléments
# si size < 5. size = 5

stack_01 = Stack(3)

print(f"Status message {stack_01.get_status_message()}")
print(f"La pile est-elle vide ? {stack_01.is_empty()}")
print(f"La pile est-elle pleine ? {stack_01.is_full()}")
print(f"Contenu de la lifo : {stack_01.get_lifo()}")

# remplir la pile tant qu'elle n'est pas pleine
value = 100
while not stack_01.is_full():
    stack_01.push(value)
    value += 500
    print(f"Contenu de la lifo : {stack_01.get_lifo()}")

print("*"*100)
print(f"La pile est-elle vide ? {stack_01.is_empty()}")
print(f"La pile est-elle pleine ? {stack_01.is_full()}")
print(f"Contenu de la lifo : {stack_01.get_lifo()}")

# remplir une pile pleine
stack_01.push(3000)
print(f"Pleine: Message erreur {stack_01.get_error_message()}")
print(f"Pleine: Code erreur : {stack_01.get_error_code()}")

print("*"*100)

lifo = stack_01.get_lifo()

lifo[0] = 800

print(f"Stack :Contenu de la lifo : {stack_01.get_lifo()}")
print(f"Variable local :Contenu de la lifo : {lifo}")

# vider la pile
print("*"*100)
while not stack_01.is_empty():
    #lire le sommet
    print(f"Avant: lecture du sommet :{stack_01.peek()}")
    print(f"       retirer le sommet :{stack_01.pop()}")
    if not stack_01.is_empty():
        print(f"Aprés: lecture du sommet :{stack_01.peek()}")
    print(f"Contenu de la lifo : {stack_01.get_lifo()}")

print("*"*100)

print(f"Lecture pile vide? {stack_01.pop()}")
print(f"Vide: Message erreur {stack_01.get_error_message()}")
print(f"Vide: Code erreur : {stack_01.get_error_code()}")




