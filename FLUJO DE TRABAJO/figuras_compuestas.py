from clases import *


class Ventana(Figura):

    def __init__(self, posicion=None):

        super().__init__(posicion=posicion)
        self.itemList = []

        # marco
        self.marco = Rectangulo(
            posicion=Posicion(0, 0),
            dimension=Dimension(30, 30),
            borde=Borde((120, 80, 40), 2),
            color=(180, 140, 90)
        )

        # cristal
        self.cristal = Rectangulo(
            posicion=Posicion(2, 2),
            dimension=Dimension(26, 26),
            borde=Borde((0, 120, 200), 1),
            color=(170, 210, 255)
        )

        self.itemList.append(ItemShape(self.marco, "marco"))
        self.itemList.append(ItemShape(self.cristal, "cristal"))

    def dibujar(self, x=None, y=None, offsetX=None, offsetY=None):

        baseX = self.posicion.coordX
        baseY = self.posicion.coordY

        if offsetX is not None:
            baseX += offsetX

        if offsetY is not None:
            baseY += offsetY

        for item in self.itemList:
            item.shape.dibujar(
                offsetX=baseX,
                offsetY=baseY
            )



class Casa(Figura):

    def __init__(self, posicion=None):

        super().__init__(posicion=posicion)
        self.itemList = []

        # marco
        self.marcoCasa = Rectangulo(
            posicion=Posicion(0, 0),
            dimension=Dimension(80, 80),
            borde=Borde((120, 80, 40), 3),
            color=(200, 160, 110)
        )

        # ventanas
        self.ventana1 = Ventana(Posicion(5, 5))
        self.ventana2 = Ventana(Posicion(45, 5))
        self.ventana3 = Ventana(Posicion(5, 45))
        self.ventana4 = Ventana(Posicion(45, 45))

        # jardinera
        self.jardinera = Rectangulo(
            posicion=Posicion(0, 80),
            dimension=Dimension(80, 10),
            borde=Borde((120, 80, 40), 2),
            color=(180, 140, 90)
        )

        self.itemList.append(ItemShape(self.marcoCasa, "marcoCasa"))
        self.itemList.append(ItemShape(self.ventana1, "ventana1"))
        self.itemList.append(ItemShape(self.ventana2, "ventana2"))
        self.itemList.append(ItemShape(self.ventana3, "ventana3"))
        self.itemList.append(ItemShape(self.ventana4, "ventana4"))
        self.itemList.append(ItemShape(self.jardinera, "jardinera"))

    def dibujar(self, x=None, y=None, offsetX=None, offsetY=None):

        baseX = self.posicion.coordX
        baseY = self.posicion.coordY

        for item in self.itemList:
            item.shape.dibujar(
                offsetX=baseX,
                offsetY=baseY
            )