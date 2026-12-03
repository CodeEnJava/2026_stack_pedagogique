
from Point import Point
import math


class Line:
    """
    Représente une droite définie par deux points.

    Attributes:
        __point1 (Point): Premier point de la droite.
        __point2 (Point): Second point de la droite.
    """

    def __init__(self, point1, point2):
        """
        Initialise une droite à partir de deux points.

        Args:
            point1 (Point): Premier point.
            point2 (Point): Second point.

        Raises:
            TypeError: Si les paramètres ne sont pas des Point.
            ValueError: Si les deux points sont confondus.
        """
        self.__point1 = point1
        self.__point2 = point2

        if self.__point1 == self.__point2:
            raise ValueError("Les deux points doivent être distincts.")

    # ---------------------------------
    # Getters et setters
    # ---------------------------------
    @property
    def point1(self):
        return self.__point1
    @point1.setter
    def point1(self, point):
        if not isinstance(point, Point):
            raise TypeError("Le premier point doit être un objet Point.")

        self.__point1 = point

    def get_point2(self):
        return self.__point2

    def set_point2(self, point):
        if not isinstance(point, Point):
            raise TypeError("Le second point doit être un objet Point.")

        self.__point2 = point

    # ---------------------------------
    # Propriétés
    # ---------------------------------

    point1 = property(get_point1, set_point1)
    point2 = property(get_point2, set_point2)

    # ---------------------------------
    # Transformations géométriques
    # ---------------------------------

    def translate(self, dx, dy):
        """
        Effectue une translation de la droite.

        Args:
            dx (float): Déplacement horizontal.
            dy (float): Déplacement vertical.
        """
        self.__point1 = Point(
            self.__point1.x + dx,
            self.__point1.y + dy
        )

        self.__point2 = Point(
            self.__point2.x + dx,
            self.__point2.y + dy
        )

    def rotate(self, centre, angle):
        """
        Effectue une rotation de la droite autour d'un centre.

        Args:
            centre (Point): Centre de rotation.
            angle (float): Angle en degrés.
        """
        if not isinstance(centre, Point):
            raise TypeError("Le centre doit être un objet Point.")

        self.__point1 = self.__point1.rotate(centre, angle)
        self.__point2 = self.__point2.rotate(centre, angle)

    def homothetie(self, centre, rapport):
        """
        Effectue une homothétie de la droite.

        Args:
            centre (Point): Centre de l'homothétie.
            rapport (float): Rapport de l'homothétie.
        """
        if not isinstance(centre, Point):
            raise TypeError("Le centre doit être un objet Point.")

        self.__point1 = self.__point1.homothety(centre, rapport)
        self.__point2 = self.__point2.homothety(centre, rapport)

    # ---------------------------------
    # Représentation graphique
    # ---------------------------------

    def draw_line(self, graphic, color="#FFFFFF"):
        """
        Transmet la droite à l'objet Graphic pour son affichage.

        Args:
            graphic (Graphic): Objet chargé de l'affichage.
            color (str): Couleur de la droite.
        """
        graphic.draw_line(
            self.__point1,
            self.__point2,
            color
        )
