from p5 import *
from figuras_compuestas import Casa

casa = None


def setup():
    global casa
    size(200, 200)
    casa = Casa()
    casa.posicion.coordX = 50
    casa.posicion.coordY = 40


def draw():
    background(255)
    casa.dibujar()


run()