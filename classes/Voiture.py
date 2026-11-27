class Voiture:
    # Attribut de classe
    __nombre_voitures = 0

    def __init__(self,marque, modele, couleur, vitesse_max = 130):
        # Encapsulation
        # Consiste à regrouper les données et les traitements dans un même
        # tout en maitrisant les conditions d'accès et de modifications de l'ETAT

        # Attributs protégés
        self._marque = marque
        self._modele = modele
        self._couleur = couleur

        # attributs privés
        self.__vitesse = 0
        self.__vitesse_max = vitesse_max
        self.__etat = "Arrêt"
        # amélioration
        self.__moteur_demarre = False
        self.__historique = []

        self.__historique.append(f"Création de la voiture {self._marque}:{self._modele} et de couleur {self._couleur}")


        # incrémentation du nombre d'objets instanciés
        Voiture.__nombre_voitures += 1

    # méthode de classe
    # @classmethod indique que la méthode appartient à la classe
    # cls représente la classe elle-même
    # cls.__nombre_voitures permet d'accèder à l'attribut de la classe __nombre_voitures
    @classmethod
    def get_nombre_voitures(cls):
        return cls.__nombre_voitures

    # méthodes publiques

    def demarrer(self):
        self.__moteur_demarre = True
        print(f"La voiture {self._marque}:{self._modele} démarre.")
        self.__historique.append(f"La voiture {self._marque}:{self._modele} démarre.")

    def accelerer(self,vitesse):
        if self.__moteur_demarre:
            self.__vitesse += vitesse
            self.__vitesse = min(self.__vitesse,self.__vitesse_max)
            self.__etat = "Accélère ..."
            self.__historique.append(f"La voiture {self._marque}:{self._modele} "
                                     f"etat: {self.__etat} : la vitesse : {self.__vitesse} km/h")
        else:
            print(f"La voiture {self._marque}:{self._modele} le moteur n'est pas démarré.")
            self.__historique.append(f"La voiture {self._marque}:{self._modele} le moteur n'est pas démarré.")


    def freiner(self,vitesse):
        if self.__moteur_demarre:
            self.__vitesse -= vitesse
            self.__vitesse = max(self.__vitesse, 0)

            if self.__vitesse > 0:
                self.__etat = "Freine ..."

            else:
                self.__etat = "Arrêt."

            self.__historique.append(f"La voiture {self._marque}:{self._modele} "
                                     f"etat: {self.__etat}: la vitesse : {self.__vitesse} km/h")
        else:
            print(f"La voiture {self._marque}:{self._modele} le moteur n'est pas démarré.")
            self.__historique.append(f"La voiture {self._marque}:{self._modele} le moteur n'est pas démarré.")

    def arreter(self):
        self.__vitesse = 0
        self.__etat = "Arrêt."
        self.__moteur_demarre = False
        print(f"La voiture {self._marque}:{self._modele} est arrêtée.")
        self.__historique.append(f"La voiture {self._marque}:{self._modele} est arrêtée.")

    def get_etat(self):
        return (
            f"Pour la voiture {self._marque} -"
            f"{self._modele}"
            f" de couleur {self._couleur}.\n"
            f" moteur démarré est-il demarré ? {self.__moteur_demarre}"
            f"   Son état est : {self.__etat}"
        )


    def get_vitesse(self):
        return self.__vitesse

    def get_historique(self):
        index = 1
        for histo in self.__historique:
            print(f"Action N°{index} --> {histo}")
            index += 1



