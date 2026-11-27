from classes.Voiture import Voiture


def info_voitures():
    print("*" * 100)
    print(f" - Objet N°1 : {voiture_1.get_etat()} et sa vitesse est de :{voiture_1.get_vitesse()} km/h")
    print(f" - Objet N°2 : {voiture_2.get_etat()} et sa vitesse est de :{voiture_2.get_vitesse()} km/h")
    print(f" - Objet N°3 : {voiture_3.get_etat()} et sa vitesse est de :{voiture_3.get_vitesse()} km/h")
    print("*" * 100)
    print()


voiture_1 = Voiture("Renault","R4","Jaune")
voiture_2 = Voiture("Peugeot","3008","Bleue")
voiture_3 = Voiture("Porche","944","Noire",300)


# obtenir l'état des 3 voitures
info_voitures()

voiture_1.demarrer()
info_voitures()

voiture_1.accelerer(100)
info_voitures()

voiture_1.accelerer(50)
info_voitures()

voiture_2.demarrer()
info_voitures()
voiture_2.accelerer(50)
info_voitures()
voiture_1.freiner(90)
info_voitures()

voiture_3.demarrer()
info_voitures()
voiture_2.freiner(60)
info_voitures()
voiture_1.arreter()
info_voitures()
voiture_3.accelerer(260)
info_voitures()
voiture_2.arreter()
voiture_3.freiner(210)
info_voitures()



