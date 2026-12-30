"""Cotas de la nota sobre Erdős 1088. Solo operaciones enteras.

Ejemplo de uso para cinco puntos en dimensión cien
    python cotas.py 5 100
Los enteros intermedios pueden ser grandes para n o d elevados.
"""
from argparse import ArgumentParser
from math import comb


def m(d, p):
    descuento = comb(d+p-2, p-2) if p >= 2 else 0
    return comb(d+p, p) - descuento


def pasos(u, c):
    """Menor b con (c/(c-1))^b >= u."""
    def basta(b):
        return pow(c, b) >= u * pow(c-1, b)
    bajo, alto = -1, 1
    while not basta(alto):
        bajo, alto = alto, 2 * alto
    while alto - bajo > 1:
        medio = (alto + bajo) // 2
        if basta(medio):
            alto = medio
        else:
            bajo = medio
    return alto


def cotas(n, d):
    if n < 3 or d < 1:
        raise ValueError("Se requiere n >= 3 y d >= 1")
    general = comb(n-1, 2)
    h, l = {4: (11, 2), 5: (28, 5), 6: (59, 9)}.get(n, (n*general, general))
    p = h-1
    c = comb(comb(n, 2), 2)
    u = max(n-1, 3 + c*m(d, p))
    b = pasos(u, c)
    if not pow(c, b-1) < u*pow(c-1, b-1) or pow(c, b) < u*pow(c-1, b):
        raise ArithmeticError("Error en el redondeo del logaritmo")
    return 1+u, 1+m(d+1, p)+b*m(d, p-l), b


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, help="número de puntos buscados")
    parser.add_argument("d", type=int, help="dimensión")
    args = parser.parse_args()
    primera, segunda, b = cotas(args.n, args.d)
    print("Cota por esfera", primera)
    print("Cota por interpolación", segunda)
    print("Límite de pasos", b)
    print("Cota superior para f", min(primera, segunda))
