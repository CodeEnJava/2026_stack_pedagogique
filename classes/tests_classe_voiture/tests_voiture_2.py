from classes.Voiture import Voiture


def info_voitures():
    print("*" * 100)
    print(f" - Objet N°1 : {voiture_1.get_etat()} et sa vitesse est de :{voiture_1.get_vitesse()} km/h")
    print(f" - Objet N°2 : {voiture_2.get_etat()} et sa vitesse est de :{voiture_2.get_vitesse()} km/h")
    print(f" - Objet N°3 : {voiture_3.get_etat()} et sa vitesse est de :{voiture_3.get_vitesse()} km/h")
    print(f" - Objet N°4 : {voiture_4.get_etat()} et sa vitesse est de :{voiture_4.get_vitesse()} km/h")
    print("*" * 100)
    print()


voiture_1 = Voiture("Renault","R4","Jaune")
voiture_2 = Voiture("Peugeot","3008","Bleue")
voiture_3 = Voiture("Porche","944","Noire",300)


# indiquer le nombre d'objets instanciés
print(f"nombre de voitures créés : {Voiture.get_nombre_voitures()}")

voiture_4 = Voiture("Citroën","C3","Orange",140)

# indiquer le nombre d'objets instanciés
print(f"nombre de voitures créés : {Voiture.get_nombre_voitures()}")

voiture_4.demarrer()
voiture_3.demarrer()
voiture_4.accelerer(100)
voiture_4.accelerer(50)
voiture_4.freiner(120)
voiture_3.accelerer(290)

voiture_4.freiner(50)
voiture_4.arreter()

info_voitures()

voiture_4.get_historique()

voiture_2.demarrer()
voiture_1.demarrer()

voiture_3.freiner(240)
voiture_1.arreter()
voiture_2.arreter()

voiture_4.get_historique()
print("*"*120)
voiture_1.get_historique()
print("*"*120)
voiture_3.get_historique()
print("*"*120)
voiture_2.get_historique()

