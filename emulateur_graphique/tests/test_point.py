from emulateur_graphique.Point import Point

A = Point(2,3,"A")
B = Point(4,5,"B")

print(A)
print(B)

A.set_x(4)
B.set_y(3)

print(A)
print(B)

print(f"A == B ? {A == B}")


