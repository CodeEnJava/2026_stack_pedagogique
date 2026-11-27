import math


class Point:

    def __init__(self,x, y, name=""):
        self.__x = x
        self.__y = y
        self.__name = name

    # les Propriétés
    @property
    def x(self):
        return self.__x
    @x.setter
    def x(self,x):
        self.__x = x

    @property
    def y(self):
        return self.__y
    @y.setter
    def y(self,y):
        self.__y = y

    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self,name):
        self.__name = name

    # comparaison d'objet Point

    def __eq__(self,other):
        if not isinstance(other, Point):
            return False

        return (self.__x == other.__x
                and self.__y == other.__y)

    # obj Point --> toString

    def __str__(self):
        return f"{self.__name} : ({self.__x},{self.__y})"


    # calculer la longueur

    def distance_to(self,other=None):

        # si other == None --> calcul de la distance par rapport au point (0,0)
        if other is None:
            return math.sqrt(self.__x**2 + self.__y**2)

        if other is not None and not isinstance(other, Point):
            raise ValueError(
                "Le paramètre n'est pas un objet de type Point"
            )

        dx = other.__x - self.__x
        dy = other.__y - self.__y

        return math.sqrt(dx**2 + dy**2)

    def translate(self,dx,dy):
        self.__x += dx
        self.__y += dy

