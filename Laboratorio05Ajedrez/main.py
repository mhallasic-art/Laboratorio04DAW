from interpreter import draw
from chessPictures import *

# =========================================
# A
# =========================================

a = knight.join(knight.negative()) \
    .under(knight.negative().join(knight))

draw(a)

# =========================================
# B
# =========================================

b = knight.join(knight.negative()) \
    .under(knight.negative().join(knight.verticalMirror()))

draw(b)

# =========================================
# C
# =========================================

c = queen.horizontalRepeat(4)

draw(c)

# =========================================
# D
# =========================================

d = square.join(square.negative()) \
    .horizontalRepeat(4)

draw(d)

# =========================================
# E
# =========================================

fila1 = square.join(square.negative()) \
    .horizontalRepeat(4)

fila2 = square.negative().join(square) \
    .horizontalRepeat(4)

e = fila1.under(fila2)

draw(e)

# =========================================
# F
# =========================================

f = fila1.under(fila2).verticalRepeat(4)

draw(f)

# =========================================
# G
# =========================================

fila_negras = rock.join(knight) \
    .join(bishop) \
    .join(queen) \
    .join(king) \
    .join(bishop) \
    .join(knight) \
    .join(rock)

fila_peones = square.horizontalRepeat(8)

centro = fila1.under(fila2).verticalRepeat(2)

fila_peones_blancos = square.negative().horizontalRepeat(8)

fila_blancas = rock.negative() \
    .join(knight.negative()) \
    .join(bishop.negative()) \
    .join(queen.negative()) \
    .join(king.negative()) \
    .join(bishop.negative()) \
    .join(knight.negative()) \
    .join(rock.negative())

g = fila_negras \
    .under(fila_peones) \
    .under(centro) \
    .under(fila_peones_blancos) \
    .under(fila_blancas)

draw(g)