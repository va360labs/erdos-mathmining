"""Reproduce el certificado de la sección 4 de construccion.md.

Ejecutar con python -I -B construccion.py (Python 3.9 o posterior).
Se usa interpolación exacta en racionales. No se muestrea el signo en una malla.
"""

from fractions import Fraction as F
from math import gcd, lcm


EXTREMOS = (F(1, 2), F(7, 10), F(3, 4), F(4, 5), F(7, 8), F(25, 28), F(24, 25))


def mayorantes(fila, s):
    a = ((30, 13), (15, 3 + 5*s), (15, 3 + 5*s), (3, 2*s),
         (3, 10*s - 7), (3, 10*s - 7))[fila]
    b = (61, 10) if fila < 2 else (12, 4*s - 1)
    return *a, *b


def polinomio(fila, s, cruce):
    a, b, d, e = mayorantes(fila, s)
    if cruce:
        r = d*b - a*e
        return 144*b*e*(r - b*e) - 35*((2*s-1)*r*r + 2*(1-s)*a*e*r)
    if fila == 5:
        return 36*(2*a*b - b*b) - 35*s*a*a
    return 36*(2*a*b - b*b)*e - 35*((4*s-3)*a*a*e + (1-s)*d*a*b)


def certificado(fila, l, r, cruce):
    grado = 4 if cruce else 3

    def evaluar(z):
        return (1 + z)**grado * polinomio(fila, (l + r*z)/(1 + z), cruce)

    # La fila k de diferencias sucesivas multiplica al binomio (z sobre k).
    dif = [evaluar(z) for z in range(grado + 1)]
    coef = [F(0)] * (grado + 1)
    base = [F(1)]
    while dif:
        for j, valor in enumerate(base):
            coef[j] += dif[0] * valor
        dif = [v - u for u, v in zip(dif, dif[1:])]
        k = len(base)
        base = [(a - (k-1)*b)/k for a, b in zip([0] + base, base + [0])]

    for z in (F(1, 3), F(7, 4), F(17)):
        assert sum(c*z**j for j, c in enumerate(coef)) == evaluar(z)
    assert min(coef) >= 0 and max(coef) > 0
    multiplo = lcm(*(x.denominator for x in coef))
    enteros = [int(x*multiplo) for x in coef]
    divisor = gcd(*enteros)
    return [x // divisor for x in enteros]


def main():
    for fila, (l, r) in enumerate(zip(EXTREMOS, EXTREMOS[1:])):
        p = certificado(fila, l, r, False)
        q = certificado(fila, l, r, True) if fila < 5 else "-"
        print(f"[{l}, {r}]  P = {p}  Q = {q}")
    s = F(7, 8)
    t = F(5, 12)
    a, b, d, e = mayorantes(4, s)
    assert (1 - t)*a == b
    m2 = (1-t)*(1-s)*a/b + 2*s - 1
    m4 = (1-t)*(1-s)*d/e + 4*s - 3
    razon = min(m2, m4)/(1 - t*t)
    assert razon == F(36, 35)
    print(f"En s = {s}, theta = {t}, se alcanza {razon}.")


if __name__ == "__main__":
    main()
