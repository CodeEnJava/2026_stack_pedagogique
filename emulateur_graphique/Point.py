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

    def rotate(self,centre,angle):
        """

        Args:
            centre: un objet de type Point
            angle: exprimé en degré

        Returns:

        """

        if not isinstance(centre,Point):
            raise ValueError(
                "Le paramètre 'centre' n'est pas un objet de type Point"
            )

        if not ( isinstance(angle, float) or isinstance(angle, int)):
            raise ValueError(
                "Le paramètre 'angle' n'est pas un nombre"
            )

        angle_radian = math.radians(angle)

        cos_angle = math.cos(angle_radian)
        sin_angle = math.sin(angle_radian)

        xp = centre.x +(self.__x - centre.x)*cos_angle + (self.__y - centre.y)*sin_angle
        yp = centre.y -(self.__x - centre.x)*sin_angle + (self.__y - centre.y)*cos_angle

        self.__x = xp
        self.__y = yp

    def homothety(self,centre,coef):
        """

        Args:
            centre: Un objet de type Point, qui représente le centre de l'homothétie
            coef:  coefficient d'agrandissement ou de réduction

        Returns:

        """
        if not isinstance(centre,Point):
            raise ValueError(
                "Le paramètre 'centre' n'est pas un objet de type Point"
            )
        # correctif avant de faire les tests
        if not (isinstance(coef, float) or isinstance(coef,int)):
            raise ValueError(
                "Le paramètre 'coef' n'est pas un nombre"
            )

        self.__x = centre.x + coef*(-centre.x + self.__x)
        self.__y = centre.y + coef*(-centre.y + self.__y)

    def clone(self):
        """

        Returns:

        """
        return Point(self.__x,self.__y,self.__name)
