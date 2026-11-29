import math

from emulateur_graphique.couleurs.StringColor import StringColor

import os
import subprocess


def clear_screen():
    """
    Efface le contenu visible du terminal.

    La commande utilisée dépend du système d'exploitation :
    - Windows : cls
    - macOS et Linux : clear

    La fonction ne retourne aucune valeur.
    """
    commande = "cls" if os.name == "nt" else "clear"

    subprocess.run(
        commande,
        shell=True,
        check=False
    )

def lecture_point(xmax,ymax):
    """
       Demande à l'utilisateur de saisir les coordonnées d'un pixel.

       Les coordonnées sont contrôlées afin de rester dans les limites
       de la zone graphique.

       Args:
           xmax (int): Largeur de la zone graphique.
           ymax (int): Hauteur de la zone graphique.

       Returns:
           tuple[int, int]: Coordonnées (x, y) du pixel sélectionné.

       Note:
           Les coordonnées commencent à (0, 0).
           Le point maximal autorisé est (xmax - 1, ymax - 1).
       """
    point_min = (0,0)
    point_max = (xmax-1,ymax-1)
    # prévoir la validation
    x = lecture_entier("Entrer l'abscisse d'un pixel valide : ",point_min[0],point_max[0])
    y = lecture_entier("Entrer l'ordonnées d'un pixel valide  :",point_min[1],point_max[1])

    return x,y

def lecture_entier(message,mini,maxi):
    """
       Demande la saisie d'un nombre entier compris dans un intervalle.

       La saisie est répétée tant que l'utilisateur ne fournit pas
       une valeur entière comprise entre les bornes autorisées.

       Args:
           message (str): Message affiché avant la saisie.
           mini (int): Valeur minimale autorisée.
           maxi (int): Valeur maximale autorisée.

       Returns:
           int: Valeur entière saisie et validée.
       """
    while True:
        try:
            val = int(input(StringColor.string_color_rgb(message,
                                                         "#FF7F00")))
            if  mini<= val <= maxi:
                return val
            else:
                print(StringColor.string_color_rgb(f"Erreur 1:entrer une valeur comprise entre {mini} et {maxi} : ",
                                                   "#FF0000"))
        except ValueError:
            print(StringColor.string_color_rgb("Erreur 2:Entrer un nombre entier : ",
                                               "#FF0000"))


def lecture_byte(message):
    """
       Demande la saisie d'une valeur entière représentant un octet.

       La valeur doit être comprise entre 0 et 255 inclus.
       La saisie est répétée jusqu'à obtention d'une valeur valide.

       Args:
           message (str): Message affiché avant la saisie.

       Returns:
           int: Valeur entière validée comprise entre 0 et 255.
       """
    while True:
        try:
            val = int(input(StringColor.string_color_rgb(message,
                                                         "#FF7F00")))
            if  0<= val <= 255:
                return val
            else:
                print(StringColor.string_color_rgb("Erreur 1:Entrer une valeur comprise entre 0 et 255 : ",
                                                   "#FF0000"))
        except ValueError:
            print(StringColor.string_color_rgb("Erreur 2:Entrer un nombre entier : ",
                                               "#FF0000"))

def int_to_hex(value):
    """
       Convertit un entier en représentation hexadécimale sur deux caractères.

       La représentation est complétée par un zéro à gauche si nécessaire.

       Args:
           value (int): Valeur entière à convertir.

       Returns:
           str: Représentation hexadécimale en minuscules sur deux caractères.

       Example:
           int_to_hex(15)  -> "0f"
           int_to_hex(255) -> "ff"
       """
    return   f"{value:02x}"


def lecture_couleur():
    """
       Demande à l'utilisateur de saisir les composantes d'une couleur RGB.

       Chaque composante (rouge, vert, bleu) est saisie sous forme
       d'un entier compris entre 0 et 255.

       Les trois composantes sont ensuite converties en hexadécimal
       et assemblées au format CSS #RRGGBB.

       Returns:
           str: Code couleur hexadécimal CSS sur sept caractères.

       Example:
           Pour les composantes :
               Rouge : 255
               Vert  : 127
               Bleu  : 0

           Retourne :
               "#ff7f00"
    """
    print(StringColor.string_color_rgb("Entrer les composantes d'une couleur RGB : ",
                                               "#12AA55"))

    rouge = int_to_hex(lecture_byte("Entrer la composante rouge : "))
    vert = int_to_hex(lecture_byte("Entrer la composante vert : "))
    bleu = int_to_hex(lecture_byte("Entrer la composante bleu : "))

    return "#"+rouge+vert+bleu

# modif pour la vidéo 16
def arrondir(nombre):
    if not (isinstance(nombre, float) or isinstance(nombre, int)):
        raise ValueError(
            "Le paramètre 'nombre' n'est pas un nombre décimal"
        )
    return math.floor(nombre + 0.5)