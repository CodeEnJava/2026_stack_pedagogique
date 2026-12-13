from enum import Enum

from emulateur_graphique.Bresenham import Bresenham
from emulateur_graphique.Line import Line
from emulateur_graphique.Pixel import Pixel
from emulateur_graphique.Point import Point
from emulateur_graphique.couleurs.StringColor import StringColor
from emulateur_graphique.utils.utils import clear_screen, arrondir


class GraphicMode(Enum):
    GRAPHIC = "graphique"
    GEOMETRIC = "geometrique"

    def __str__(self):
        return self.value



class Graphic:

    __bg_color = "#888888"

    def __init__(self,width, height, mode = GraphicMode.GRAPHIC):

        self.__width  = width
        self.__height = height
        self.__mode = mode

        # la matrice de Pixels
        self.__pixels = [
            [Pixel() for column in range(self.__width)]
            for row in range(self.__height)
        ]

        # initialisation de la couleur de fond
        for row in range(self.__height):
            for column in range(self.__width):
                self.__pixels[row][column].set_color(
                    Graphic.__bg_color
                )

    # GETTERS
    @property
    def width(self):
        return self.__width
    @property
    def height(self):
        return self.__height

    @property
    def mode(self):
        return self.__mode

    # SETTER
    @mode.setter
    def mode(self,mode):

        if not isinstance(mode, GraphicMode):
            raise ValueError(
                "Le paramètre 'mode' n'est pas valide."
            )
        self.__mode = mode

    def show(self):

        # effacement écran
        clear_screen()

        print()
        print(f"Zone GRAPHIQUE {self.__width} x {self.__height} pixels")
        print("Version 2026")
        print()

        for row in range(self.__height):
            for column in range(self.__width):
                print(
                    self.__pixels[row][column].get_pixel(),
                    end=""
                )
            print()

    def pixel_on(self,point: Point ,color:str):

        if not StringColor.is_valid_css_color(color):
            return -2

        if not isinstance(point, Point):
            return -3

        x, y = self.point_to_pixel(point)

        x = arrondir(x)
        y = arrondir(y)

        if 0<= x < self.__width and  0<= y < self.__height:
            self.__pixels[y][x].set_color(color)
            return 1


        return -1

    def point_to_pixel(self, point:Point):

        if not isinstance(point, Point):
            raise ValueError(
                "Le paramètre 'point' n'est pas un objet de type Point."
            )
        if self.__mode == GraphicMode.GRAPHIC:
            x_pixel = point.x
            y_pixel = point.y
        else:
            x_pixel = self.__width // 2 + point.x
            y_pixel = self.__height //2 - point.y

        return x_pixel, y_pixel


#     Evolution pour les prochaines vidéo
    def draw_line(self,points,color):

        for point in points:
            self.pixel_on(point, color)










