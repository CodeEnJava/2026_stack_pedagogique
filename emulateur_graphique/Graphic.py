from emulateur_graphique.Pixel import Pixel
from emulateur_graphique.Point import Point
from emulateur_graphique.couleurs.StringColor import StringColor
from emulateur_graphique.utils.utils import clear_screen


class Graphic:

    __bg_color = "#888888"

    def __init__(self,width, height):

        self.__width  = width
        self.__height = height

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

    def get_width(self):
        return self.__width

    def get_height(self):
        return self.__height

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

        if 0<= point.x < self.__width and  0<= point.y < self.__height:
            self.__pixels[point.y][point.x].set_color(color)
            return 1

        return -1




