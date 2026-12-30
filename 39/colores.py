"""Fechas y grados por lote en prefijos finitos del grafo completo.

Python 3.10 o posterior. Solo se emplea aritmética entera. Los controles no
construyen la coloración de Vizing ni prueban la cota para el grafo infinito.
"""

from collections import Counter
from math import isqrt


def positivo(a, d):
    """Decide si a + d√2 es estrictamente positivo."""
    if d == 0:
        return a > 0
    if d > 0:
        return a >= 0 or 2*d*d > a*a
    return a > 0 and a*a > 2*d*d


def doble_fecha(i, j):
    """Devuelve los enteros a, d tales que 2b = a + d√2 para 1 ≤ i < j."""
    if not 1 <= i < j:
        raise ValueError("Se requiere 1 ≤ i < j")
    if j*j < 2*i*i:
        # Racionalización de (√2 i - j)/(√2 - 1).
        return 2*i - j, i - j
    # 2^(k+1) i² ≤ j² < 2^(k+2) i².
    k = (j*j // (i*i)).bit_length() - 2
    u = i * 2**(k//2)
    if k % 2:
        return 4*u, 2*u - j
    return 2*u, 2*u - j


def lote(a, d):
    """Calcula el menor entero positivo s con 2s² ≥ a + d√2 > 0."""
    raiz = isqrt(2*d*d)
    # Para d no nulo, d√2 nunca es entero.
    techo_doble = a + (raiz + 1 if d > 0 else -raiz)
    techo = (techo_doble + 1) // 2
    return 1 + isqrt(techo - 1)


def comprobar(n):
    grados = Counter()
    aristas = 0
    for j in range(2, n+1):
        for i in range(1, j):
            a, d = doble_fecha(i, j)
            if not positivo(a, d) or positivo(a - 2*j, d):
                raise ArithmeticError("Fecha fuera de (0,j]", i, j, a, d)
            s = lote(a, d)
            if not positivo(a - 2*(s-1)**2, d) or positivo(a - 2*s*s, d):
                raise ArithmeticError("Lote incorrecto", i, j, s)
            grados[s, i] += 1
            grados[s, j] += 1
            aristas += 1
    if aristas != n*(n-1)//2 or sum(grados.values()) != 2*aristas:
        raise ArithmeticError("Recuento incoherente")

    maximo = None
    for (s, x), grado in grados.items():
        margen = 3 + 4*(2*s*s - 1).bit_length()  # 3 + 4 techo(log₂(2s²))
        if positivo(grado - margen, 1 - 2*s):
            raise ArithmeticError("Exceso sobre la cota", n, s, x, grado)
        if maximo is None or positivo(grado - maximo[0], 2*(maximo[1] - s)):
            maximo = grado, s, x
    g, s, x = maximo
    print(f"n = {n}, {aristas} aristas, {len(grados)} grados positivos.")
    print(f"Mayor exceso sobre (2s-1) sqrt(2) = {g} - {2*s-1} sqrt(2) en el lote {s}, vértice {x}.")


if __name__ == "__main__":
    for limite in (64, 256, 1024):
        comprobar(limite)
