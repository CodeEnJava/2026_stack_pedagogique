"""
Classe utilitaire pour le formatage des chaînes de caractères
dans un terminal avec les couleurs ANSI.

Prise en charge :
- Couleurs de police standards.
- Couleurs de police claires.
- Couleurs d'arrière-plan standards.
- Couleurs d'arrière-plan claires.
- Couleurs RGB 24 bits au format hexadécimal CSS.
"""
from emulateur_graphique.couleurs.constants_colors import FONT_COLOR, COLOR_ESC, COLOR_CLEAR, LIGHT_FONT_COLOR, \
    BACKGROUND_COLOR, LIGHT_BACKGROUND_COLOR, COLOR_ESC_RGB, COLOR_ESC_BG_RGB


class StringColor:

    # ============================================================
    # 1. VALIDATION ET CONVERSION DES COULEURS
    # ============================================================

    @classmethod
    def is_valid_css_color(cls, str_color: str) -> bool:
        """
        Vérifie la validité d'une couleur hexadécimale CSS.

        Format attendu : #RRGGBB
        """
        if len(str_color) != 7 or str_color[0] != "#":
            return False

        base_16 = "0123456789ABCDEF"

        for car in str_color.upper()[1:]:
            if car not in base_16:
                return False

        return True

    @classmethod
    def hexa_css_to_rgb_dec(
        cls, str_color_css: str
    ) -> tuple[int, int, int]:
        """
        Convertit une couleur hexadécimale CSS en valeurs RGB.
        """

        if not cls.is_valid_css_color(str_color_css):
            raise ValueError("Code couleur CSS invalide.")

        str_color = str_color_css[1:]

        red = int(str_color[0:2], 16)
        green = int(str_color[2:4], 16)
        blue = int(str_color[4:6], 16)

        return red, green, blue

    # ============================================================
    # 2. COULEURS DE POLICE
    # ============================================================

    @classmethod
    def string_color(
        cls,
        message: str,
        color: str,
        propagation: bool = False
    ) -> str:
        """
        Applique une couleur de police standard.
        """

        if color not in FONT_COLOR:
            raise ValueError("Couleur de police inconnue.")

        result = f"{COLOR_ESC}{FONT_COLOR[color]}m{message}"

        if not propagation:
            result += COLOR_CLEAR

        return result

    @classmethod
    def string_light_color(cls, message: str, color: str) -> str:
        """
        Applique une couleur de police claire.
        """

        if color not in LIGHT_FONT_COLOR:
            raise ValueError("Couleur de police claire inconnue.")

        return (
            f"{COLOR_ESC}{LIGHT_FONT_COLOR[color]}m"
            f"{message}{COLOR_CLEAR}"
        )

    # ============================================================
    # 3. COULEURS D'ARRIÈRE-PLAN
    # ============================================================

    @classmethod
    def string_background_color(
        cls, message: str, color: str
    ) -> str:
        """
        Applique une couleur d'arrière-plan standard.
        """

        if color not in BACKGROUND_COLOR:
            raise ValueError("Couleur d'arrière-plan inconnue.")

        return (
            f"{COLOR_ESC}{BACKGROUND_COLOR[color]}m"
            f"{message}{COLOR_CLEAR}"
        )

    @classmethod
    def string_light_background_color(
        cls, message: str, color: str
    ) -> str:
        """
        Applique une couleur d'arrière-plan claire.
        """

        if color not in LIGHT_BACKGROUND_COLOR:
            raise ValueError("Couleur d'arrière-plan claire inconnue.")

        return (
            f"{COLOR_ESC}{LIGHT_BACKGROUND_COLOR[color]}m"
            f"{message}{COLOR_CLEAR}"
        )

    # ============================================================
    # 4. COULEURS RGB 24 BITS
    # ============================================================

    @classmethod
    def string_color_rgb(
        cls, message: str, str_color: str
    ) -> str:
        """
        Applique une couleur de police RGB 24 bits.
        """

        red, green, blue = cls.hexa_css_to_rgb_dec(str_color)

        return (
            f"{COLOR_ESC_RGB}{red};{green};{blue}m"
            f"{message}{COLOR_CLEAR}"
        )

    @classmethod
    def string_background_color_rgb(
        cls, message: str, str_color: str
    ) -> str:
        """
        Applique une couleur d'arrière-plan RGB 24 bits.
        """

        red, green, blue = cls.hexa_css_to_rgb_dec(str_color)

        return (
            f"{COLOR_ESC_BG_RGB}{red};{green};{blue}m"
            f"{message}{COLOR_CLEAR}"
        )