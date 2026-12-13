
import math
from math import hypot

from emulateur_graphique.Point import Point


class Vector:
    """
    Représente un vecteur du plan euclidien en deux dimensions.

    Un vecteur est défini par ses deux composantes cartésiennes (x, y).
    Il peut être construit à partir de deux points A et B : le vecteur
    résultant correspond alors au déplacement permettant de passer de
    A vers B.

    La classe propose différentes opérations vectorielles et géométriques :
        - calcul de la norme ;
        - calcul du déterminant ;
        - calcul du produit scalaire ;
        - vérification de la colinéarité ;
        - vérification de l'orthogonalité ;
        - comparaison de direction et de sens ;
        - rotation ;
        - multiplication par un coefficient (homothétie vectorielle).

    Les vecteurs sont indépendants de leur point d'application.
    Seules leurs composantes sont conservées.

    Attributes:
        x (float): Première composante cartésienne du vecteur.
        y (float): Deuxième composante cartésienne du vecteur.
    """

    __EPSILON = 1e-9
    """Tolérance utilisée pour les comparaisons numériques."""

    """
    La méthode spéciale __hash__() permet de produire une valeur entière représentant un objet. 
    Cette valeur est notamment utilisée par les dictionnaires (dict) et les ensembles (set) pour retrouver 
    et organiser leurs éléments.
    En Python, deux objets considérés comme égaux avec __eq__() doivent obligatoirement posséder le même hash. 
    Dans notre classe Vector, l'égalité repose sur une comparaison approximative des composantes 
    avec une tolérance EPSILON. 
    Il est donc difficile de garantir cette cohérence avec une fonction de hachage classique.
    
    Choix de conception : nous désactivons __hash__() en déclarant __hash__ = None. 
    Les instances de Vector ne pourront donc pas être utilisées comme clés de dictionnaires ou éléments de set.
    """
    __hash__ = None
    """indique clairement que les instances de Vector ne sont pas hashables."""

    def __init__(self, point_a, point_b):
        """
        Initialise un vecteur à partir de deux points.

        Le vecteur obtenu correspond au déplacement du point A vers
        le point B.

        Ses composantes sont calculées selon les relations :

            x = B.x - A.x
            y = B.y - A.y

        Args:
            point_a (Point): Point origine du vecteur.
            point_b (Point): Point extrémité du vecteur.

        Raises:
            TypeError: Si l'un des paramètres n'est pas une instance
                de la classe Point.
        """

        pt_a = Vector.__validate_point(point_a)
        pt_b = Vector.__validate_point(point_b)

        self.__x = pt_b.x - pt_a.x
        self.__y = pt_b.y - pt_a.y

    # -------------------------------------------
    # Les getters
    # -------------------------------------------

    @property
    def x(self):
        """
        Retourne la première composante du vecteur.

        Returns:
            float: Composante horizontale du vecteur.
        """
        return self.__x

    @property
    def y(self):
        """
        Retourne la deuxième composante du vecteur.

        Returns:
            float: Composante verticale du vecteur.
        """
        return self.__y

    # -------------------------------------------
    # Les validations
    # -------------------------------------------

    @staticmethod
    def __is_zero(value):
        """
        Vérifie si une valeur numérique est considérée comme nulle.

        La comparaison utilise la tolérance EPSILON afin de tenir
        compte des imprécisions liées aux calculs en virgule flottante.

        Args:
            value (float): Valeur numérique à tester.

        Returns:
            bool: True si la valeur est suffisamment proche de zéro,
                False sinon.
        """
        return abs(value) <= Vector.__EPSILON

    @staticmethod
    def __is_equal(value_a, value_b):
        """
        Vérifie si deux valeurs numériques sont considérées comme égales.

        L'égalité est déterminée à partir de la différence absolue
        entre les deux valeurs et de la tolérance EPSILON.

        Args:
            value_a (float): Première valeur numérique.
            value_b (float): Deuxième valeur numérique.

        Returns:
            bool: True si les deux valeurs sont suffisamment proches,
                False sinon.
        """
        return abs(value_a - value_b) <= Vector.__EPSILON

    @staticmethod
    def __validate_point(point):
        """
        Vérifie qu'un objet est une instance de Point.

        Cette validation garantit que les coordonnées nécessaires
        à la construction du vecteur sont accessibles.

        Args:
            point (Point): Objet à valider.

        Returns:
            Point: Le point validé.

        Raises:
            TypeError: Si l'objet n'est pas une instance de Point.
        """
        if not isinstance(point, Point):
            raise TypeError(
                "Erreur : Vector 01 - validate_point:\n"
                "Le paramètre 'point' doit être une instance de Point."
            )
        return point

    def is_colinear(self, other):
        """
        Vérifie si deux vecteurs sont colinéaires.

        Deux vecteurs non nuls sont colinéaires lorsque leur
        déterminant est nul.

        Mathématiquement :

            det(u, v) = ux * vy - uy * vx = 0

        La comparaison tient compte de la tolérance EPSILON.

        Args:
            other (Vector): Vecteur à comparer.

        Returns:
            bool: True si les vecteurs sont colinéaires,
                False sinon.

        Raises:
            TypeError: Si other n'est pas une instance de Vector.
        """
        if not isinstance(other, Vector):
            raise TypeError(
                "Erreur : Vector 02 - is_colinear:\n"
                "Le paramètre 'other' doit être une instance de Vector."
            )

        if self.norm() == 0 or other.norm() == 0:
            return False

        return Vector.__is_zero(self.determinant(other))

    def is_orthogonal(self, other):
        """
        Vérifie si deux vecteurs sont orthogonaux.

        Deux vecteurs non nuls sont orthogonaux lorsque leur
        produit scalaire est nul.

        Mathématiquement :

            u . v = ux * vx + uy * vy = 0

        Args:
            other (Vector): Vecteur à comparer.

        Returns:
            bool: True si les vecteurs sont orthogonaux,
                False sinon.

        Raises:
            TypeError: Si other n'est pas une instance de Vector.
        """
        if not isinstance(other, Vector):
            raise TypeError(
                "Erreur : Vector 03 - is_orthogonal\n"
                "Le paramètre 'other' doit être une instance de Vector."
            )

        if self.norm() == 0 or other.norm() == 0:
            return False

        return Vector.__is_zero(self.scalar_product(other))

    def has_same_direction(self, other):
        """
        Vérifie si deux vecteurs non nuls ont la même direction.

        Deux vecteurs ont la même direction lorsqu'ils sont
        colinéaires, indépendamment de leur sens.

        Args:
            other (Vector): Vecteur à comparer.

        Returns:
            bool: True si les vecteurs ont la même direction,
                False sinon.

        Raises:
            TypeError: Si other n'est pas une instance de Vector.
        """
        if not isinstance(other, Vector):
            raise TypeError(
                "Erreur : Vector 06 - has_same_direction\n"
                "Le paramètre 'other' doit être une instance de Vector."
            )

        if self.norm() == 0 or other.norm() == 0:
            return False

        return self.is_colinear(other)

    def has_same_sense(self, other):
        """
        Vérifie si deux vecteurs non nuls ont le même sens.

        Deux vecteurs ont le même sens lorsqu'ils sont colinéaires
        et que leur produit scalaire est strictement positif.

        Args:
            other (Vector): Vecteur à comparer.

        Returns:
            bool: True si les vecteurs ont le même sens,
                False sinon.

        Raises:
            TypeError: Si other n'est pas une instance de Vector.
        """
        if not isinstance(other, Vector):
            raise TypeError(
                "Erreur : Vector 07 - has_same_sense\n"
                "Le paramètre 'other' doit être une instance de Vector."
            )

        if self.norm() == 0 or other.norm() == 0:
            return False

        return self.is_colinear(other) and self.scalar_product(other) > 0

    # -------------------------------------------
    # Les opérations
    # -------------------------------------------

    def determinant(self, other):
        """
        Calcule le déterminant de deux vecteurs.

        Pour deux vecteurs u et v :

            det(u, v) = ux * vy - uy * vx

        Le signe du déterminant permet notamment de déterminer
        l'orientation relative des deux vecteurs.

        Args:
            other (Vector): Deuxième vecteur.

        Returns:
            float: Valeur du déterminant.

        Raises:
            TypeError: Si other n'est pas une instance de Vector.
        """
        if not isinstance(other, Vector):
            raise TypeError(
                "Erreur : Vector 04 - determinant:\n"
                "Le paramètre 'other' doit être une instance de Vector."
            )

        return self.__x * other.y - self.__y * other.x

    def scalar_product(self, other):
        """
        Calcule le produit scalaire de deux vecteurs.

        Pour deux vecteurs u et v :

            u . v = ux * vx + uy * vy

        Le produit scalaire permet notamment d'étudier
        l'orthogonalité et l'angle entre deux vecteurs.

        Args:
            other (Vector): Deuxième vecteur.

        Returns:
            float: Valeur du produit scalaire.

        Raises:
            TypeError: Si other n'est pas une instance de Vector.
        """
        if not isinstance(other, Vector):
            raise TypeError(
                "Erreur : Vector 05 - scalar_product:\n"
                "Le paramètre 'other' doit être une instance de Vector."
            )
        return self.__x * other.x + self.__y * other.y

    def norm(self):
        """
        Calcule la norme euclidienne du vecteur.

        La norme correspond à la longueur du vecteur dans le plan.

        Pour un vecteur u :

            ||u|| = sqrt(ux² + uy²)

        Returns:
            float: Longueur du vecteur.
        """
        return hypot(self.__x, self.__y)

    def get_direction(self):
        """
        Calcule l'angle de direction du vecteur par rapport à l'axe
        horizontal positif.

        L'angle est calculé dans le sens trigonométrique et exprimé
        en degrés.

        La valeur retournée appartient à l'intervalle [0, 360[.

        Returns:
            float: Angle de direction en degrés.

        Raises:
            ValueError: Si le vecteur est nul, car il ne possède
                pas de direction définie.
        """
        if Vector.__is_zero(self.norm()):
            raise ValueError(
                "Erreur : Vector 08 - get_direction:\n"
                "Il n'y a pas de direction pour le vecteur nul"
            )

        angle = math.degrees(math.atan2(self.__y, self.__x))

        return angle % 360

    def rotate(self, radius):
        """
        Effectue une rotation du vecteur autour de son origine.

        La rotation est définie par un angle exprimé en degrés.
        Elle respecte le sens trigonométrique :
            - angle positif : rotation dans le sens antihoraire ;
            - angle négatif : rotation dans le sens horaire.

        Les nouvelles composantes sont calculées à partir de
        la matrice de rotation :

            x' = x * cos(theta) - y * sin(theta)
            y' = x * sin(theta) + y * cos(theta)

        Args:
            radius (int | float): Angle de rotation en degrés.

        Returns:
            Vector: Nouveau vecteur après rotation.
                Le vecteur initial reste inchangé.

        Raises:
            TypeError: Si l'angle n'est pas un nombre réel.
        """
        if not isinstance(radius, (int, float)):
            raise TypeError(
                "La valeur de l'angle doit être un nombre réel"
            )

        theta = math.radians(radius)

        x = self.__x * math.cos(theta) - self.__y * math.sin(theta)
        y = self.__x * math.sin(theta) + self.__y * math.cos(theta)

        return Vector(Point(0, 0), Point(x, y))

    def scale(self, coef):
        """
        Multiplie les composantes du vecteur par un coefficient.

        Cette opération permet de modifier la norme du vecteur
        tout en conservant sa direction.

        Selon le coefficient :
            - coef > 1 : la norme augmente ;
            - 0 < coef < 1 : la norme diminue ;
            - coef = 0 : le vecteur devient nul ;
            - coef < 0 : le vecteur change également de sens.

        Args:
            coef (int | float): Coefficient multiplicateur.

        Returns:
            Vector: Nouveau vecteur obtenu après multiplication.
                Le vecteur initial reste inchangé.

        Raises:
            TypeError: Si le coefficient n'est pas un nombre réel.
        """
        if not isinstance(coef, (int, float)):
            raise TypeError(
                "Le coefficient doit être un nombre réel"
            )

        return Vector(
            Point(0, 0),
            Point(coef * self.__x, coef * self.__y)
        )

    # -------------------------------------------
    # Les utilitaires
    # -------------------------------------------

    def __str__(self):
        """
        Retourne une représentation textuelle du vecteur.

        Returns:
            str: Coordonnées du vecteur sous la forme
                'Vecteur (x,y)'.
        """
        return f"Vecteur ({self.__x},{self.__y})"

    def __eq__(self, other):
        """
        Compare deux vecteurs en tenant compte de la précision numérique.

        Deux vecteurs sont considérés égaux lorsque leurs composantes
        respectives sont suffisamment proches, selon la tolérance EPSILON.

        La comparaison est effectuée indépendamment du point d'application
        des vecteurs.

        Args:
            other (object): Objet à comparer avec le vecteur courant.

        Returns:
            bool: True si other est un vecteur ayant des composantes
                égales à celles du vecteur courant, à EPSILON près.
                False dans le cas contraire.
        """
        if not isinstance(other, Vector):
            return False

        return (
                Vector.__is_equal(self.__x, other.x) and
                Vector.__is_equal(self.__y, other.y)
        )
