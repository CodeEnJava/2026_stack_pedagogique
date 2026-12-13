from emulateur_graphique.Graphic import Graphic, GraphicMode
from emulateur_graphique.Line import Line
from emulateur_graphique.Pixel import Pixel
from emulateur_graphique.Point import Point

pixel_1 = Pixel()
pixel_2 = Pixel()
pixel_3 = Pixel()
pixel_4 = Pixel()


pixels = [pixel_1, pixel_2,
          pixel_3, pixel_4]

for pixel in pixels:
    print(f"{pixel.get_pixel()}", end="")

pixel_2.set_color("#FA8072")
pixel_4.set_color("#ADFF2F")
pixel_1.set_color("#FF0000")
print()
for pixel in pixels:
    print(f"{pixel.get_pixel()}", end="")


g = Graphic(80,40)


g.pixel_on(Point(4,3),"#FF7F00")

A = Point(20,10,"A")
g.pixel_on(A,"#FF7F00")

g.show()
# g.pixel_on(12,12,"#7F00FF")

# for i in range(10):
#     g.pixel_on(5+i,8+i,"#FFFF00")
#
# g.pixel_on(0,0,"#00FF00")

# e  = g.pixel_on(g.get_width()-1,0,"#00FF00")
# f = g.pixel_on(0,g.get_height()-1,"#00FF000")
# h = g.pixel_on(g.get_width(),g.get_height()-1,"#00FF00")

g.show()
#
# print("pas d'erreur   :e = ", e)
# print("erreur couleur :f = ", f)
# print("erreur largeur :h = ", h)

