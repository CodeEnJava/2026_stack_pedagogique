from enum import Enum

from emulateur_graphique.Bresenham import Bresenham
from emulateur_graphique.Point import Point

class PointSelect(Enum):
    POINT_A = "point_a"
    POINT_B = "point_b"

    def __str__(self):
        return self.value


class Line:

    def __init__(self,point_aa, point_bb):

        # vérifier si point_a et point_b sont des instances de la classe Point
        # Vérifier si point_a et point_b sont deux points distincts
        # si point_a et point_b sont deux points distincts,
        # on peut calculer le coéfficient directeur de la  droite qui passe par le point point_a et point_b

        self.__point_a = None
        self.__point_b = None
        self.__slope = None

        self.__set_point_a(point_aa)
        self.__set_point_b(point_bb)

        print(f"Classe Line : 29 point_a ={self.__point_a}")
        print(f"Classe Line : 30 point_b ={self.__point_b}")

        if self.are_points_coincident():
            raise ValueError(
                "Erreur: Line_01:"
                "\nImpossible de construire cette droite, car les points A et B ne sont pas distincts"
            )
        self.calculate_slope()

        print(f"Classe Line : 39 point_a ={self.__point_a}")
        print(f"Classe Line : 40 point_b ={self.__point_b}")

    #----------------------------------------------------------
    # Calculer le coéfficient directeur de la droite
    # et getter
    # ----------------------------------------------------------

    def calculate_slope(self):
        if self.__point_a is not None and self.__point_b is not None:
            dy = self.__point_b.y - self.__point_a.y

            dx = self.__point_b.x - self.__point_a.x

            if dx == 0:
                self.__slope = None
            else:
                self.__slope = dy/dx

        return self.__slope

    @property
    def slope(self):
        return self.__slope

    #----------------------------------------------------------
    # Les validations
    # ----------------------------------------------------------

    def are_points_coincident(self):
        """
        Cette méthode permet de vérifier si deux points sont confondus
        Returns:

        """
        return self.__point_a == self.__point_b

    def __is_coincident_with(self, select_point,point):

        if not isinstance(point,Point):
            raise TypeError(
                "Erreur: Line_05:"
                "\nLe paramètre 'point' est pas une instance de la classe Point."
            )

        if not isinstance(select_point,PointSelect):
            raise TypeError(
                "Erreur: Line_06:"
                "\nLe paramètre 'select_point' est pas une instance de la classe PointSelect."
            )

        if select_point == PointSelect.POINT_A:
            return self.point_b == point
        else:
            return self.__point_a == point

    def  is_colinear(self,line):

        pass

    def is_parallel(self,line):

        pass

    def containts_point(self,point):

        pass

    # --------------------------------------------------------------------------------
    # les getters et setters
    # point de vigilance : mettre en place un dispositif pour surveiller
    # si on réalise directement une modification d'un point sans passer par le setter
    # si on réalise cette modification : line.point_a.x = 10 --> l'objet libe n'est pas
    # informé de la modification, donc le calcul du coéfficient n'est pas réalisé ...
    # problème d'intégrité dans l'objet.... Ce problème fera l'objet d'un vidéo
    # -------------------------------------------------------------------------------

    @property
    def point_a(self):
        print(f"getter ligne 116: point_a {self.__point_a}")
        return self.__point_a

    @property
    def point_b(self):
        print(f"getter ligne 121: point_b {self.__point_b}")
        return self.__point_b

    def __set_point_a(self,point):

        if not isinstance(point,Point):
            raise TypeError(
                "Erreur: Line_02:"
                "\nLe paramètre 'point' est pas une instance de la classe Point."
            )
        self.__point_a = point.clone()

    def __set_point_b(self, point):

        if not isinstance(point, Point):
            raise TypeError(
                "Erreur: Line_03:"
                "\nLe paramètre 'point' est pas une instance de la classe Point."
            )
        print(f"Ligne 140 point ={point} ")
        self.__point_b = point.clone()
        print(f"affectation ligne 142 self.__point_b ={self.__point_b}")

    @point_a.setter
    def point_a(self,point):

        if not isinstance(point, Point):
            raise TypeError(
                "Erreur: Line_04:"
                "\nLe paramètre 'point' est pas une instance de la classe Point."
            )
        if  self.__is_coincident_with(PointSelect.POINT_A,point):
            raise ValueError(
                "Erreur: Line_07:"
                "\nCette modification entraine que les deux points seront confondus"
            )

        self.__point_a = point.clone()

        self.calculate_slope()

    @point_a.setter
    def point_b(self, point):

        if not isinstance(point, Point):
            raise TypeError(
                "Erreur: Line_08:"
                "\nLe paramètre 'point' est pas une instance de la classe Point."
            )
        if self.__is_coincident_with(PointSelect.POINT_B, point):
            raise ValueError(
                "Erreur: Line_09:"
                "\nCette modification entraine que les deux points seront confondus"
            )

        self.__point_b = point.clone()

        self.calculate_slope()

    # ----------------------------------------------------------
    # Les transformations
    # ----------------------------------------------------------

    def translate(self,dx,dy):

        pass

    def rotate(self,center,radius):

        pass

    def homothety(self,homothety_center, coef):

        pass

    # ----------------------------------------------------------
    # La représentation de la droite
    # ----------------------------------------------------------

    def draw_line(self):

        bresenham = Bresenham(self.point_a, self.__point_b)
        stack = bresenham.stack
        points = []

        while not stack.is_empty():
            points.append(stack.pop())

        return points



    # ----------------------------------------------------------
    # Les utilitaires
    # ----------------------------------------------------------

    def __str__(self):
        return (
            f"La droite (D), passe par les points "
            f"A ({self.__point_a.x},{self.__point_a.y}) et B({self.__point_b.x},{self.__point_b.y})"
            f"\nLe coéfficient directeur de la droite est a = {self.__slope}"
        )

    # __eq__  à faire en fonction des besoins






