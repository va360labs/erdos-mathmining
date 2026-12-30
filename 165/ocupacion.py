"""Recuento de estados del producto C5 cuadrado K_{m,m} propuesto en ProbXiv."""

from fractions import Fraction


def exigir(condicion):
    if not condicion:
        raise ArithmeticError("Invariante de estados")


def independientes(mascara):
    for x in range(32):
        if (x & mascara) == x and not x & (((x << 1) & 31) | (x >> 4)):
            yield x


def por_union(m):
    # Para cada soporte recupera el número de listas de unión EXACTA y
    # la suma de las cardinalidades totales usando inversión por inclusión.
    tabla = []
    for s in range(32):
        estados = list(independientes(s))
        z, e = len(estados), sum(x.bit_count() for x in estados)
        cuenta = z**m
        peso = m * e * z**(m-1)
        for t, (ct, pt) in enumerate(tabla):
            if (t & s) == t:
                cuenta -= ct
                peso -= pt
        exigir(cuenta >= 0 and peso >= 0)
        tabla.append((cuenta, peso))
    exigir(sum(c for c, p in tabla) == 11**m)
    return tabla


def razon(m):
    tabla = por_union(m)
    total = peso = 0
    for s, (a, b) in enumerate(tabla):
        for t, (c, e) in enumerate(tabla):
            if s & t == 0:
                total += a*c
                peso += b*c+a*e
    return Fraction(4*m*total, peso)


if __name__ == "__main__":
    pares = []
    for s in range(32):
        iz = list(independientes(s))
        de = list(independientes(31 ^ s))
        pares.append((len(iz)*len(de), Fraction(sum(x.bit_count() for x in iz), len(iz))
                      + Fraction(sum(x.bit_count() for x in de), len(de))))
    exigir(max(c for c, _ in pares) == 24)
    exigir({v for c, v in pares if c == 24} == {Fraction(13, 6)})
    for m in (1, 2, 4, 8, 16, 32, 64, 128, 256):
        print(m, float(razon(m)))
    print("Límite de referencia", float(Fraction(24, 13)))
