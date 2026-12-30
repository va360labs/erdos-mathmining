"""Verificación exacta de factores de la expansión con átomos desplazados.

La integral de una ventana de conteo al cuadrado se calcula primero por
tramos, después por distancias. Se incluyen reglas con diferencias repetidas.
Los controles finitos no prueban las estimaciones del teorema.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations


def distancias(sitios):
    return Counter(y-x for x, y in combinations(sitios, 2))


def admisible(cuenta):
    total = 0
    for distancia in sorted(cuenta):
        total += cuenta[distancia]
        if total > distancia:
            return False
    return True


def integrar(masas, d):
    eventos = Counter()
    for x, peso in masas.items():
        eventos[x-d] += peso
        eventos[x] -= peso
    valor = acumulado = 0
    anterior = min(eventos)
    for punto in sorted(eventos):
        valor += (punto-anterior)*acumulado**2
        acumulado += eventos[punto]
        anterior = punto
    if acumulado:
        raise ArithmeticError("Queda masa después del último extremo")
    return valor


def probar(sitios, cuenta, s, q):
    # Sometemos a prueba solo las identidades algebraicas. Se permite
    # variar s independientemente del número de marcas.
    t = Q(5)
    h = sitios[-1]
    mu = Q(4, 9)
    l, d = mu/s, q/s
    marcas = [x*t/h for x in sitios]
    masas = Counter(marcas)
    for punto in (l, t-l):
        masas[punto] -= s/2
    exacto = integrar(masas, d)

    deficit = h*d*d/(2*t) - sum(n*max(0, d-x*t/h) for x, n in cuenta.items())
    diagonal = len(marcas)*d
    pares = (h/t)*d*d - 2*deficit
    atomos = s*s*d/2
    cruzado = sum(max(0, q-abs(s*y-mu)) for x in marcas for y in (x, t-x))
    if deficit < 0 or exacto != diagonal + pares + atomos - cruzado:
        raise ArithmeticError(sitios, s, q, deficit, exacto)
    return pares > 0 and any(n > 1 and x*t/h < d for x, n in cuenta.items())


def principal():
    total = repetidas = pruebas = activas = 0
    for k in range(3, 7):
        for resto in combinations(range(1, 15), k-1):
            sitios = (0,) + resto
            cuenta = distancias(sitios)
            if not admisible(cuenta):
                continue
            total += 1
            repetidas += int(max(cuenta.values()) > 1)
            for s, q in ((Q(3), Q(1)), (Q(5), Q(4, 3)), (Q(8), Q(12))):
                activas += int(probar(sitios, cuenta, s, q))
                pruebas += 1
    if not activas:
        raise ArithmeticError("Ninguna distancia repetida contribuyó a la integral")
    print(f"{activas} integrales con alguna diferencia repetida de peso positivo.")
    print(f"{pruebas} integrales verificadas en {total} conjuntos admisibles.")
    print(f"De ellos, {repetidas} tienen diferencias positivas repetidas.")


if __name__ == "__main__":
    principal()
