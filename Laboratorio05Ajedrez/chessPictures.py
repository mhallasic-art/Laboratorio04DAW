from colors import inverseColor
from pieces import *

class Picture:

    def __init__(self, img):
        self.img = img

    # NO MODIFICAR
    def _invColor(self, c):
        return inverseColor(c)

    # 1. espejo vertical
    def verticalMirror(self):

        nueva = []

        for fila in self.img:
            nueva.append(fila[::-1])

        return Picture(nueva)

    # 2. espejo horizontal
    def horizontalMirror(self):

        nueva = self.img[::-1]

        return Picture(nueva)

    # 3. negativo
    def negative(self):

        nueva = []

        for fila in self.img:

            nuevaFila = ""

            for c in fila:
                nuevaFila += self._invColor(c)

            nueva.append(nuevaFila)

        return Picture(nueva)

    # 4. unir al costado
    def join(self, p):

        nueva = []

        for i in range(len(self.img)):
            nueva.append(self.img[i] + p.img[i])

        return Picture(nueva)

    # 5. poner arriba
    def up(self, p):

        nueva = p.img + self.img

        return Picture(nueva)

    # 6. poner debajo
    def under(self, p):

        nueva = self.img + p.img

        return Picture(nueva)

    # 7. repetir horizontal
    def horizontalRepeat(self, n):

        resultado = self

        for i in range(n - 1):
            resultado = resultado.join(self)

        return resultado

    # 8. repetir vertical
    def verticalRepeat(self, n):

        resultado = self

        for i in range(n - 1):
            resultado = resultado.under(self)

        return resultado


# OBJETOS DISPONIBLES
rock = Picture(rock)
knight = Picture(knight)
bishop = Picture(bishop)
queen = Picture(queen)
king = Picture(king)
square = Picture(square)