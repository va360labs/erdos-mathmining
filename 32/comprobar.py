"""Ejemplos finitos de HUECOS.md y de construccion.md con aritmética exacta.

Python 3.9 o posterior. Ejecutar python -I -B comprobar.py sin -O.
Los cortes del ejemplo se eligen pequeños para que no sean triviales.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod, isqrt

ETIQUETAS = (0, 2, 7)
BANDAS = ((2, 3), (5, 7))
GRANDES = (11, 13)
N = prod(p for banda in BANDAS for p in banda)
PERIODO = N * prod(GRANDES)
K = len(ETIQUETAS)
U = F(3, 4)
B = 1 - U


def subconjuntos(t):
    for k in range(len(t) + 1):
        yield from combinations(t, k)


def divisores(t):
    for ps in subconjuntos(t):
        yield prod(ps), ps


def v(ps):
    return F(1, prod(p - 1 for p in ps))


def h(i, p, n):
    return F(1 - p * ((n + ETIQUETAS[i]) % p == 0), p - 1)


def ortogonalidad():
    for p in GRANDES:
        for i, j in product(range(K), repeat=2):
            valor = sum(h(i, p, n) * h(j, p, n) for n in range(p)) / p
            assert valor == (F(1, p-1) if i == j else -F(1, (p-1)**2))
    print("Matriz de Gram de cada primo verificada.")


def supervivientes(n, f, corte):
    factores = []
    for banda in BANDAS:
        tocados = [p for p in banda if any((n + ETIQUETAS[j]) % p == 0 for j in f)]
        if corte:
            # Primer grado de inclusión y exclusión por banda.
            factores.append(1 - len(tocados))
        else:
            factores.append(int(not tocados))
    return prod(factores)


def tabla(cortes, retirar):
    # Se reemplaza 1/log d por 1/d para mantener el ejemplo racional.
    # La cancelación exacta de §3 y la estructura del desarrollo se conservan.
    opciones = tuple(divisores(GRANDES))
    normalizador = sum(v(ps) / d for d, ps in opciones if d > 1)
    a = {d: -1 / (d * normalizador) for d, ps in opciones if d > 1}
    assert 1 + sum(a[d] * v(ps) for d, ps in opciones if d > 1) == 0
    limite = 13 if cortes else prod(GRANDES)**K
    resultado = [F(0)] * PERIODO
    for tupla in product(opciones, repeat=K):
        activos = tuple(i for i, (d, ps) in enumerate(tupla) if d > 1)
        m = prod(d for d, ps in tupla)
        if m > limite or (cortes and prod(GRANDES) % m != 0):
            continue
        coef = prod(U * a[tupla[i][0]] for i in activos)
        funcion = [
            prod(v(ps) if i == retirar else prod(h(i, p, n) for p in ps)
                 for i, (d, ps) in enumerate(tupla))
            for n in range(prod(GRANDES))
        ]
        intermedia = [F(0)] * N
        for j in subconjuntos(tuple(i for i in range(K) if i not in activos)):
            f = activos + j
            if cortes and len(f) > 2:
                continue
            # Primero se corta en F, solo después se retira la coordenada.
            g = tuple(i for i in f if i != retirar)
            for n in range(N):
                intermedia[n] += (-B)**len(j) * supervivientes(n, g, cortes)
        for n in range(PERIODO):
            resultado[n] += coef * intermedia[n % N] * funcion[n % len(funcion)]
    return resultado


def cortes():
    # Sin cortes, la identidad de anulación es local en cada forma.
    for n in range(N):
        for f in subconjuntos(tuple(range(K))):
            assert supervivientes(n, f, False) == prod(
                supervivientes(n, [i], False) for i in f)
    valores = tabla(True, None)
    masa = sum(t*t for t in valores)
    assert masa > 0
    comprobados = 0
    for i in range(K):
        sustitucion = tabla(True, i)
        for n in range(PERIODO):
            if all((n + ETIQUETAS[i]) % p != 0 for p in (2, 3, 5, 7, 11, 13)):
                assert valores[n] == sustitucion[n]
                comprobados += 1
    assert comprobados == K * prod(p-1 for p in (2, 3, 5, 7, 11, 13))
    print("Período", PERIODO, "igualdades de sustitución", comprobados)
    print("Segundo momento exacto", masa / PERIODO)


def es_primo(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def solapamientos():
    # Perfil de Bernoulli finito. Se calculan las probabilidades tanto por
    # enumeración de todas las muestras como por la identidad de §5.3.
    q = {2: F(1, 4), 3: F(1, 3), 5: F(1, 6), 7: F(2, 9), 8: F(3, 8), 11: F(1, 7)}
    t = range(16, 32)
    sirven = {n: {b for b in q if es_primo(n-b)} for n in t}
    pares = list(combinations(t, 2))
    fallos = dict.fromkeys(pares, F(0))
    for muestra in subconjuntos(tuple(q)):
        prob = prod(q[b] if b in muestra else 1-q[b] for b in q)
        huecos = {n for n in t if sirven[n].isdisjoint(muestra)}
        for pareja in combinations(sorted(huecos), 2):
            fallos[pareja] += prob
    p = {n: prod(1-q[b] for b in sirven[n]) for n in t}
    for n, m in pares:
        factor = prod(1 / (1-q[b]) for b in sirven[n] & sirven[m])
        assert fallos[n, m] == p[n]*p[m]*factor
    print("Pares con probabilidad conjunta comprobada", len(pares))


if __name__ == "__main__":
    ortogonalidad()
    cortes()
    solapamientos()
