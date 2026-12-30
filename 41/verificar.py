"""Pruebas finitas de los pasos de VENTANAS.md. Python 3.10+, sin dependencias.

No construye las torres ni verifica por ordenador el teorema asintótico.
Se puede ejecutar también con -O, pues no usa instrucciones assert.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial


def exigir(condicion, datos):
    if not condicion:
        raise ArithmeticError(datos)


def sumas(h, longitud):
    """Todos los subconjuntos, con unicidad exigida solo en h-subconjuntos."""
    r = h // 2
    aceptados = pares = maximo = 0
    for tam in range(longitud + 1):
        for a in combinations(range(longitud), tam):
            # Suma máxima y mínima posibles de h elementos de [0,longitud).
            if comb(tam, h) > h * (longitud - h) + 1:
                continue
            if len(set(map(sum, combinations(a, h)))) != comb(tam, h):
                continue
            aceptados += 1
            salidas = defaultdict(list)
            for grupo in combinations(a, h):
                for b in combinations(grupo, r):
                    negativo = frozenset(b)
                    positivo = frozenset(grupo) - negativo
                    u = sum(positivo) - sum(negativo)
                    for p0, b0 in salidas[u]:
                        exigir(positivo & b0 or negativo & p0, (a, u, b, p0))
                        pares += 1
                    salidas[u].append((positivo, negativo))
            for familia in salidas.values():
                k = len(familia)
                maximo = max(maximo, k)
                exigir(k <= 2**h, (a, familia))
                exigir(k * factorial(r) * factorial(r + 1) <= 2**h * factorial(h), h)
    print(f"h={h}, [0,{longitud}): {aceptados} conjuntos, {pares} pares de "
          f"representaciones distintas de igual salida, multiplicidad máxima {maximo}.")


def celda(z, profundidad):
    exigir(0 <= z <= 1, z)
    return min(int(z * (1 << profundidad)), (1 << profundidad) - 1)


def ensayos_tuplas():
    """Comprueba pesos, extremos y puente de (4) a (5) con aritmética exacta."""
    casos = pruebas = extremos = 0
    for h in (3, 5, 7):
        r, X = h // 2, 1 << h
        # X^(1/h) = 2. Se permiten datos con repeticiones en el paso analítico.
        prefijo = (0, X // 4, X - 1)
        for t in range(1, r + 1):
            for signos in product((-1, 1), repeat=t):
                for K in (1, 2, 3):
                    casos += 1
                    ventanas = [(-100 * X, 0, 100000 * X)[i] for i in range(t)]
                    puntos = [(a, a + X // 2, a + X - 1) for a in ventanas]
                    originales = []
                    for x in product(*puntos):
                        z = F(sum(v - a if s == 1 else X - (v - a)
                                  for v, a, s in zip(x, ventanas, signos)), t * X)
                        extremos += z in (0, 1)
                        originales.append((z, sum(s * v for s, v in zip(signos, x))))
                    costes = []
                    for nivel in range(K + 1):
                        cuenta = Counter(celda(z, nivel) for z, _ in originales)
                        coste = sum(min(F(1, 2**nivel), F(n, 2**t))
                                    for n in cuenta.values())
                        costes.append(coste)
                    exigir(costes == sorted(costes, reverse=True), costes)
                    pesos = []
                    w = F(1, 2**t * len(prefijo)**(r - t))
                    for z, S in originales:
                        masa = min(F(1, 2**t), F(1, 2**K * cuenta[celda(z, K)]))
                        for extra in product(prefijo, repeat=r - t):
                            peso = masa / len(prefijo)**(r - t)
                            exigir(peso <= w, (peso, w))
                            pesos.append(((t * z + F(sum(extra), X)) / r,
                                          S + sum(extra), peso))
                    exigir(sum(a for _, _, a in pesos) == costes[-1], costes)
                    anterior = 0
                    for s in range(K + 1):
                        m = 2**s
                        f = [F(0)] * m
                        for z, _, peso in pesos:
                            f[celda(z, s)] += peso * m
                        energia = sum(v * v for v in f) / m
                        exigir(max(f) <= h + 2 and energia >= anterior, (h, s, f))
                        anterior = energia
                        for a in (1, X // 2, X - 1):
                            tau = F(a, r * X)
                            corr = sum(u * v * max(0, F(1, m) - abs(F(k - i, m) - tau))
                                       for i, u in enumerate(f) for k, v in enumerate(f))
                            n = sum(abs(a + S - T) * m < 2 * r * X
                                    for _, S, _ in pesos for _, T, _ in pesos)
                            exigir(corr <= n * m * w**2, (h, t, signos, K, s, a))
                            pruebas += 1
    print(f"Tuplas: {casos} configuraciones, {extremos} extremos, "
          f"{pruebas} cotas de correlación verificadas.")


def autocorrelacion():
    """Todos los perfiles no nulos con ocho celdas y tres alturas posibles."""
    pruebas = 0
    for f in product(range(3), repeat=8):
        if not any(f):
            continue
        E = F(sum(x * x for x in f), 8)
        cruce = F(sum(x * y for x, y in zip(f, f[1:])), 8)
        for L in range(4):
            a = 8 >> L
            e = F(sum(sum(f[i:i+a])**2 for i in range(0, 8, a)), 8 * a)
            for b in (2, 3, 5, 10):
                if b * E > (2 * b - 1) * e:
                    continue
                # Máxima traslación permitida. La correlación es afín desde 0.
                c = (256 * b * b - 1).bit_length()
                d = F(8, 2**(L + c))
                corr = (1 - d) * E + d * cruce
                exigir(2 * b * corr >= e, (f, L, b))
                pruebas += 1
    print(f"Correlación tras el control de energía: {pruebas} casos.")


def margenes():
    pruebas = 0
    for h in range(3, 102, 2):
        r = h // 2
        C = 2**(10 * h * h)
        exigir(12 * r * 2**h * factorial(h) <= C, h)
        exigir(h * h * (4 * h)**(2 * r - 1) <= C, h)
        for m in range(1, 51):
            b = m + (h + 1).bit_length() + 1
            Q = 2**(4 * m + 20 * h * h)
            d = h * (m + (8 * h - 1).bit_length())
            exigir(32 * b * C <= Q and d <= Q, (h, m))
            exigir((h + 2) * (4 * m + 20 * h * h) <= Q, (h, m))
            exigir((2 * h + 3 * b) * 2**(2 * m) <= Q, (h, m))
            exigir((2 * b - 1)**b >= b**b * (h + 2) * 2**m, (h, m))
            pruebas += 1
    print(f"Márgenes aritméticos: {pruebas} pares de parámetros.")


if __name__ == "__main__":
    for orden, N in ((3, 15), (5, 13), (7, 11)):
        sumas(orden, N)
    ensayos_tuplas()
    autocorrelacion()
    margenes()
