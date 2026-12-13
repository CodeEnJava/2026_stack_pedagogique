from emulateur_graphique.Bresenham import Bresenham
from emulateur_graphique.Graphic import Graphic, GraphicMode
from emulateur_graphique.Line import Line
from emulateur_graphique.Point import Point


if __name__ == '__main__':
    a = Point(-2,-6)
    b = Point(10,2)

    droite1 = Bresenham(a,b)

    droite1.display_stack()
    lp = droite1.stack

    g = Graphic(80,40)
    g.mode = GraphicMode.GEOMETRIC
    line = Line(a, b)
    points = line.draw_line()
    g.draw_line(points,"#00FFFF")

    a = Point(2,1)
    b = Point(20,12)

    line = Line(a, b)
    points = line.draw_line()
    g.draw_line(points,"#FF0021")

    g.show()



