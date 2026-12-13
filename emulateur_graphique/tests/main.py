from emulateur_graphique.Graphic import Graphic, GraphicMode

from emulateur_graphique.Point import Point


def test_rotation(centre, point, x, y, angle):
    point_test = Point(x, y, point.name)
    print(f" Avec le Point p({point.x},{point.y})"
          f" une rotation de {angle} degré --> le résultat attendu : x = {x} et y = {y}"
          )
    point.rotate(centre, angle)
    print(point)
    print(f"Résultat est-il valide ? {point_test == point}")

    print("*" * 25)

if __name__ == '__main__':
    g = Graphic(80, 40)
    g.mode = GraphicMode.GEOMETRIC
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
    for axe_x in range(-g.width//2,g.width//2):
        g.pixel_on(Point(axe_x,offset_y),"#00FF00")

    offset_x = 0
    for axe_y in range(-g.height//2,1+g.height//2):
        g.pixel_on(Point(offset_x,axe_y), "#00FF00")

    origine = Point(0, 0)
    g.pixel_on(origine, "#FF0000")
    g.show()




    p = Point(10,-10)
    g.pixel_on(p, "#00FF00")
    a = 90
    g.pixel_on(p, "#FF00FF")
    origine = Point(0,0)

    test_rotation(origine,p,10,10,a)
    g.pixel_on(p,"#ff0000")
    test_rotation(origine, p, -10, 10, a)
    g.pixel_on(p, "#ff0000")
    test_rotation(origine, p, -10, -10, a)
    g.pixel_on(p, "#ff0000")
    test_rotation(origine, p, 10, -10, a)
    g.pixel_on(p, "#ff0000")
    # tester clone

    point_A = Point(20,20,"A")

    point_clone = point_A.clone()

    print(f"le point A = {point_clone}")
    print(f"le point cloné = {point_clone}")

    print(f" Est-ce que point_A est identique au point_clone ? {point_clone ==  point_A}")
    print(f" Est-ce que point_A et le point_clone aucune le même plan mémoire ? {point_clone is point_A}")


    g.pixel_on(Point(0,0),"#FF0000")
    # g.pixel_on(Point(-10, -10), "#FFFF00")
    # g.pixel_on(Point(-20, -10), "#FFFF00")
    # g.pixel_on(Point(-30, -10), "#FFFF00")
    # g.pixel_on(Point(-40, -10), "#FFFF00")


    # Homothétie

    A = Point(-32, -9)
    B = Point(-32, -13)
    C = Point(-28, -13)

    g.pixel_on(A,"#0000FF")
    g.pixel_on(B, "#0000FF")
    g.pixel_on(C, "#0000FF")


    centre_homothetie = Point(-36, -16)
    g.pixel_on(centre_homothetie,"#77BB52")

    k = 2.25
    A.homothety(centre_homothetie, k)
    print(f"{A}  résultat attendu x = -27 et y = 0")

    B.homothety(centre_homothetie, k)
    print(f"{B}  résultat attendu x = -27 et y = -9")

    C.homothety(centre_homothetie, k)
    print(f"{C}  résultat attendu x = -18 et y = -9")

    g.pixel_on(A, "#00FFFF")
    g.pixel_on(B, "#FF00FF")
    g.pixel_on(C, "#FFFF00")

    g.show()





