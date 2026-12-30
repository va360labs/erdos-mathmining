"""Identidad de suma de cuadrados para Erdős 1088, caso n=5.

Python 3.10+ estándar. Polinomios enteros en X1,X2,X3,Z1,Z2,Z3.
Expandimos los nueve factores directamente, sin determinantes ni ajustes
numéricos, y comparamos cada coeficiente tras simetrizar.
"""
from collections import Counter
from itertools import combinations, product
from math import comb

CERO = (0,) * 6
UNO = {CERO: 1}


def exigir(condicion, detalle):
    if not condicion:
        raise AssertionError(detalle)


def sumar(*terminos):
    salida = Counter()
    for c, p in terminos:
        for e, v in p.items():
            salida[e] += c*v
    return {e: v for e, v in salida.items() if v}


def multiplicar(*polinomios):
    p = UNO
    for q in polinomios:
        salida = Counter()
        for e, v in p.items():
            for f, u in q.items():
                salida[tuple(a+b for a, b in zip(e, f))] += v*u
        p = {e: v for e, v in salida.items() if v}
    return p


def intercambiar(p):
    return {e[3:]+e[:3]: v for e, v in p.items()}


def variable(i):
    return {tuple(int(j == i) for j in range(6)): 1}


def elemental(k):
    return sumar(*[(1, multiplicar(*(variable(i) for i in indices)))
                    for indices in combinations(range(3), k)])


def bidegrado(p, a, b):
    return {e: v for e, v in p.items() if sum(e[:3]) == a and sum(e[3:]) == b}


def cuadrado(p):
    return multiplicar(p, intercambiar(p))


def identidad():
    r = multiplicar(*(sumar((1, variable(i)), (-1, variable(j)))
                      for i, j in product(range(3), range(3, 6))))
    exigir(intercambiar(r) == sumar((-1, r)), "Orientación incorrecta")
    exigir(sum(map(abs, r.values())) == 512, "Faltan términos del producto")
    a, b, c = (elemental(i) for i in range(1, 4))
    exigir(bidegrado(r, 0, 9) == sumar((-1, intercambiar(multiplicar(c, c, c)))),
           "Signo equivocado en la componente inicial")
    p2 = multiplicar(bidegrado(r, 2, 7), c, sumar((1, multiplicar(a, a)), (-2, b)))
    p3 = multiplicar(bidegrado(r, 3, 6), a, c, intercambiar(a))
    p4 = multiplicar(bidegrado(r, 4, 5), c, intercambiar(b))
    p = sumar((1, p2), (1, p3), (1, p4))
    exigir(p == bidegrado(p, 7, 7), "Bidegrado equivocado")
    # El doble de P + su traspuesta equivale a cuatro veces la forma simétrica.
    izquierda = sumar((2, p), (2, intercambiar(p)))
    u = multiplicar(a, a, b, c)
    v = multiplicar(b, b, c)
    w = multiplicar(a, c, c)
    derecha = sumar((1, cuadrado(sumar((2, u), (-3, v)))),
                    (3, cuadrado(sumar((2, w), (-1, v)))),
                    (4, cuadrado(v)))
    diferencia = sumar((1, izquierda), (-1, derecha))
    exigir(not diferencia, ("Falla la identidad", len(diferencia), list(diferencia.items())[:3]))
    exigir(izquierda, "Identidad vacía")
    for term in (p2, p3, p4):
        alterada = sumar((1, izquierda), (-2, term), (-2, intercambiar(term)))
        exigir(alterada != derecha, "Faltó detectar la supresión de un término")
    print("Resultante,", len(r), "monomios y 512 elecciones")
    print("Identidad simétrica,", len(izquierda), "coeficientes no nulos,",
          comb(9, 2)**2, "posiciones de bidegrado (7,7)")


if __name__ == "__main__":
    identidad()
