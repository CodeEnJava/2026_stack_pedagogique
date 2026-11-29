from emulateur_graphique.Pixel import Pixel
from emulateur_graphique.Point import Point
from emulateur_graphique.couleurs.StringColor import StringColor
from emulateur_graphique.utils.utils import clear_screen, arrondir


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

        # modifications
        # if 0<= point.x < self.__width and  0<= point.y < self.__height:
        #     self.__pixels[point.y][point.x].set_color(color)
        #     return 1

        x = arrondir(point.x)
        y = arrondir(point.y)
        x, y = self.geometric_to_pixel(Point(x,y))

        if 0<= x < self.__width and  0<= y < self.__height:
            self.__pixels[y][x].set_color(color)
            return 1

        return -1

    def geometric_to_pixel(self, point):
        """
        Convertit un point géométrique en coordonnées de pixel.

        Args:
            point: Un objet de type Point.

        Returns:
            tuple[int, int]: Les coordonnées du pixel.
        """
        x_pixel = self.__width // 2 + point.x
        y_pixel = self.__height // 2 - point.y

        return x_pixel, y_pixel

    def pixel_to_geometric(self, x_pixel, y_pixel):
        """
        Convertit des coordonnées de pixel en coordonnées
        géométriques.

        Args:
            x_pixel: Abscisse du pixel.
            y_pixel: Ordonnée du pixel.

        Returns:
            Point: Le point géométrique correspondant.
        """
        x = x_pixel - self.__width // 2
        y = self.__height // 2 - y_pixel

        return Point(x, y)




