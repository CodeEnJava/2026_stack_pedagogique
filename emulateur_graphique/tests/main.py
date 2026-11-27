from emulateur_graphique.Graphic import Graphic
from emulateur_graphique.Point import Point
from emulateur_graphique.utils.utils import lecture_point, lecture_couleur

if __name__ == '__main__':
    g = Graphic(80, 45)
    g.show()

    # allumer un pixel
    while True:
        print("Lecture des coordonnées du point A")
        lec_point_A =lecture_point(g.get_width(),g.get_height())
        point_A = Point(lec_point_A[0],lec_point_A[1])
        couleur = lecture_couleur()
        g.pixel_on(point_A,couleur)

        print("longueur :")
        print("Lecture des coordonnées du point B")
        lec_point_B = lecture_point(g.get_width(), g.get_height())
        point_B = Point(lec_point_B[0], lec_point_B[1])
        longueur = point_A.distance_to(point_B)
        print(f"distance entre A et B ={longueur}")
        g.pixel_on(point_B, couleur)

        g.show()
        print(f" aavnt :A({point_A.x},{point_A.y})")
        # translation d'un point
        point_A.translate(10, 0)
        print(f"après :A({point_A.x},{point_A.y})")

        g.pixel_on(point_A, "#00FFFF")
        g.show()