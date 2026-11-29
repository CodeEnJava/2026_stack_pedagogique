from emulateur_graphique.Graphic import Graphic
from emulateur_graphique.Point import Point
from emulateur_graphique.utils.utils import lecture_point, lecture_couleur

if __name__ == '__main__':
    g = Graphic(80, 40)
    g.show()

    # allumer un pixel
    # while True:
    #     print("Lecture des coordonnées du point A")
    #     lec_point_A =lecture_point(g.get_width(),g.get_height())
    #     point_A = Point(lec_point_A[0],lec_point_A[1])
    #     couleur = lecture_couleur()
    #     g.pixel_on(point_A,couleur)
    #
    #     # print("longueur :")
    #     # print("Lecture des coordonnées du point B")
    #     # lec_point_B = lecture_point(g.get_width(), g.get_height())
    #     # point_B = Point(lec_point_B[0], lec_point_B[1])
    #     # longueur = point_A.distance_to(point_B)
    #     # print(f"distance entre A et B ={longueur}")
    #     # g.pixel_on(point_B, couleur)
    #
    #     g.show()
        # print(f" avant :A({point_A.x},{point_A.y})")
        # # translation d'un point
        # point_A.translate(10, 0)
        # print(f"après :A({point_A.x},{point_A.y})")
        #
        # g.pixel_on(point_A, "#00FFFF")
        #
        #
        # g.show()

    # rotation

    # # tracer les axes
    offset_y = 0
    for axe_x in range(-g.get_width()//2,g.get_width()//2):
        g.pixel_on(Point(axe_x,offset_y),"#00FF00")

    offset_x = 0
    for axe_y in range(-g.get_height()//2,1+g.get_height()//2):
        g.pixel_on(Point(offset_x,axe_y), "#00FF00")

    origine = Point(0, 0)
    g.pixel_on(origine, "#FF0000")
    g.show()


    def test_rotation(centre,point,x,y,angle):
        point_test = Point(x,y,point.name)
        print(f" Avec le Point p({point.x},{point.y})"
              f" une rotation de {angle} degré --> le résultat attendu : x = {x} et y = {y}"
              )
        point.rotate(centre, angle)
        print(point)
        print(f"Résultat est-il valide ? {point_test == point}")

        print("*"*25)

    p = Point(10,-10)
    g.pixel_on(p, "#00FF00")
    a = 90
    g.pixel_on(p, "#FF00FF")
    # origine = Point(40,20)

    test_rotation(origine,p,10,10,a)
    g.pixel_on(p, "#FF00FF")
    test_rotation(origine, p, -10, 10, a)
    g.pixel_on(p, "#FF00FF")
    test_rotation(origine, p, -10, -10, a)
    g.pixel_on(p, "#FF00FF")
    test_rotation(origine, p, 10, -10, a)
    g.pixel_on(p, "#FF00FF")
    # tester clone

    point_A = Point(20,20,"A")

    point_clone = point_A.clone()

    print(f"le point A = {point_clone}")
    print(f"le point cloné = {point_clone}")

    print(f" Est-ce que point_A est identique au point_clone ? {point_clone ==  point_A}")
    print(f" Est-ce que point_A et le point_clone aucune le même plan mémoire ? {point_clone is point_A}")

    # Homothétie

    A = Point(-32, -9)
    B = Point(-32, -13)
    C = Point(-28, -13)

    g.pixel_on(A, "#FF00FF")
    g.pixel_on(B, "#FF007F")
    g.pixel_on(C, "#FF7F00")

    centre_homothetie = Point(-36, -16)
    g.pixel_on(centre_homothetie, "#7F00FF")

    k = 2.25
    A.homothety(centre_homothetie, k)
    print(f"{A}  résultat attendu x = -27 et y = 0")

    B.homothety(centre_homothetie, k)
    print(f"{B}  résultat attendu x = -27 et y = -9")

    C.homothety(centre_homothetie, k)
    print(f"{C}  résultat attendu x = -18 et y = -9")

    g.pixel_on(A, "#FF00FF")
    g.pixel_on(B, "#FF007F")
    g.pixel_on(C, "#FF7F00")

    g.show()