from emulateur_graphique.couleurs.StringColor import StringColor


class Pixel:

    __pixel_on = "██" # modification
    __default_color ="#EEEE00"

    def __init__(self):

        self.__color = Pixel.__default_color

    # SETTER
    def set_color(self,str_css):
        if not StringColor.is_valid_css_color(str_css):
            raise ValueError(
                "Code couleur invalide."
            )
        self.__color = str_css

    # GETTER
    def get_color(self):
        return self.__color

    def get_pixel(self):
        return StringColor.string_color_rgb(Pixel.__pixel_on,self.__color)