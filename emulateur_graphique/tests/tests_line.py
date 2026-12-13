from emulateur_graphique.Line import Line
from emulateur_graphique.Point import Point

A = Point(10,20)
B = Point(15,30)

print(A)
print(B)

line = Line(A, B)

print(line)


# mettre en place un système de notification pour faire la mise à jour
line.point_a.x = 15

print(line)
