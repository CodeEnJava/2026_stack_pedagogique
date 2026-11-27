"""
Module de définitions des constantes pour le formatage ANSI des couleurs
et styles dans le terminal.

Ce module répertorie les séquences d'échappement ANSI et les codes numériques
permettant d'appliquer des styles de texte (gras, souligné, etc.), des couleurs
de police et des couleurs d'arrière-plan (standard, clair ou RGB)
dans une console.
"""

# Séquences d'échappement ANSI de base
COLOR_ESC = "\033["
"""
str: Préfixe d'échappement ANSI standard pour les codes SGR 
(Select Graphic Rendition)."""

COLOR_ESC_RGB = "\033[38;2;"
"""
str: Préfixe d'échappement ANSI pour définir une couleur 
de texte en mode RGB."""

COLOR_ESC_BG_RGB = "\033[48;2;"
"""
str: Préfixe d'échappement ANSI pour définir une couleur 
d'arrière-plan en mode RGB."""

COLOR_CLEAR = "\033[0m"
"""
str: Séquence de réinitialisation de tous les styles et couleurs."""

# Codes de styles graphiques
BOLD = 1
"""int: Code pour appliquer un texte en gras."""

ITALIC = 3
"""int: Code pour appliquer un texte en italique."""

UNDERLINE = 4
"""int: Code pour souligner le texte."""

BACKGROUND_WHITE = 7
"""int: Code d'inversion des couleurs (texte et arrière-plan)."""

STRIKETHROUGH = 9
"""int: Code pour rayer le texte."""

FAT_UNDERLINE = 21
"""
int: Code pour appliquer un double soulignement 
(selon support du terminal)."""

WHITE_BORDER_TEXT = 51
"""int: Code pour ajouter une bordure/encadrement autour du texte."""

GRAY_BORDER_TEXT = 52
"""int: Code pour ajouter un cercle autour du texte."""

# Noms des couleurs de base
WHITE = "WHITE"
BLACK = "BLACK"
RED = "RED"
GREEN = "GREEN"
YELLOW = "YELLOW"
BLUE = "BLUE"
PURPLE = "PURPLE"
CYAN = "CYAN"
GRAY = "GRAY"

# Dictionnaires de correspondance des couleurs ANSI

FONT_COLOR = {
    "WHITE": 29,
    "BLACK": 30,
    "RED": 31,
    "GREEN": 32,
    "YELLOW": 33,
    "BLUE": 34,
    "PURPLE": 35,
    "CYAN": 36,
    "GRAY": 37,
}
"""
dict[str, int]: Codes ANSI standards pour la couleur du texte (police)."""

BACKGROUND_COLOR = {
    "BLACK": 40,
    "RED": 41,
    "GREEN": 42,
    "YELLOW": 43,
    "BLUE": 44,
    "PURPLE": 45,
    "CYAN": 46,
    "GRAY": 47,
}
"""
dict[str, int]: Codes ANSI standards pour la couleur d'arrière-plan."""

LIGHT_FONT_COLOR = {
    "WHITE": 89,
    "BLACK": 90,
    "RED": 91,
    "GREEN": 92,
    "YELLOW": 93,
    "BLUE": 94,
    "PURPLE": 95,
    "CYAN": 96,
    "GRAY": 97,
}
"""
dict[str, int]: Codes ANSI Haute Intensité (couleurs claires) 
pour la couleur du texte."""

LIGHT_BACKGROUND_COLOR = {
    "BLACK": 100,
    "RED": 101,
    "GREEN": 102,
    "YELLOW": 103,
    "BLUE": 104,
    "PURPLE": 105,
    "CYAN": 106,
    "GRAY": 107,
}
"""
dict[str, int]: Codes ANSI Haute Intensité (couleurs claires)
pour l'arrière-plan."""