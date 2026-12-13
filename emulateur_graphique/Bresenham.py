from classes.Stack import Stack
from emulateur_graphique.Point import Point


class Bresenham:

    def __init__(self,point_a,point_b):
        # Validation et copie des points
        self.__a,self.__b = Bresenham.__validate_point(point_a,point_b)

        # Déterminer si les axes doivent être inversés
        self.__steep = self.__is_steep()

        # Initialisation des points de travail

        self.__initialize_drawing_points()

        # Initialisation des paramètres
        self.__dx = self.__bb.x - self.__aa.x
        self.__dy = abs(self.__bb.y - self.__aa.y)

        # Déterminer le sens de progression verticale
        self.__decision = 2 * self.__dy - self.__dx

        # Déterminer le sens de progression verticale
        self.__sy = 1 if self.__bb.y >self.__aa.y else -1

        # Initialisation de la pile
        self.__stack = Stack(max(self.__dx, self.__dy) + 1)

        # Initialisation du point courant
        self.__pp =  self.__aa.clone()

        # Remplissage de la pile
        self.__build_stack()


    @property
    def stack(self):
        return self.__stack

    @staticmethod
    def __validate_point(point_a, point_b):

        if not isinstance(point_a, Point):
            raise TypeError(
                "Erreur : Bresenham 01 - validate_point:\n"
                "Le paramètre 'point_a' doit être une instance de Point."
            )
        if not isinstance(point_b, Point):
            raise TypeError(
                "Erreur : Bresenham 02 - validate_point:\n"
                "Le paramètre 'point_b' doit être une instance de Point."
            )

        return point_a.clone(),point_b.clone()

    def __is_steep(self):
        return abs(self.__b.y - self.__a.y) > abs(self.__b.x - self.__a.x)


    def __initialize_drawing_points(self):
        if self.__steep:
            self.__aa = Point(self.__a.y, self.__a.x)
            self.__bb = Point(self.__b.y, self.__b.x)
        else:
            self.__aa = self.__a.clone()
            self.__bb = self.__b.clone()

    def __build_stack(self):
        # placer le premier de la droite
        self.__stack.push(self.__aa.clone())

        # construction de la droite pixelisée
        while self.__pp != self.__bb:
            self.__pp.x += 1

            if self.__decision < 0:
                self.__decision = self.__decision + 2 * self.__dy
            else:
                self.__decision = self.__decision + 2 * self.__dy - 2 * self.__dx
                self.__pp.y += self.__sy

            if self.__steep:
                self.__stack.push(Point(self.__pp.y, self.__pp.x))
            else:
                self.__stack.push(self.__pp.clone())

        # placer le dernier point de la droite
        self.__stack.push(self.__bb.clone())


    def display_stack(self):
        if self.__stack.is_empty():
            print("La pile est vide")
        else:
            liste = self.__stack.get_lifo()
            print(liste)
            print("[",end= " ")
            for index in range(self.stack.get_size()):
                point = liste[index]
                print(f"({point.x},{point.y})",end=" , ")

            print("]")