"""Certificado entero de la desigualdad de duplicación. Solo biblioteca estándar."""

from collections import Counter
from itertools import combinations

# Cada fila termina en su peso.
VENTANAS = (
    (76, 39, 0, 25, 1),
    (77, 38, 0, 26, 1),
    (78, 36, 0, 28, 4),
    (80, 32, 0, 32, 20),
    (72, 48, 10, 36, 4),
    (51, 89, 38, 51, 1),
)
CUBRIR = (
    (25, 1), (26, 1), (28, 4), (32, 40), (36, 8), (39, 1),
    (48, 20), (50, 4), (51, 1), (52, 1), (56, 4),
)
ACOTAR = (
    (10, 4), (48, 16), (50, 3), (52, 1), (56, 4),
    (92, 8), (96, 40), (100, 4), (102, 1), (103, 1),
)
SEPARAR = (
    (10, 10, 2), (24, 24, 8), (30, 25, 2), (85, 85, 1),
    (92, 72, 8), (96, 64, 40), (100, 56, 4), (102, 52, 1),
    (103, 50, 3), (104, 48, 16),
)
PARTIR = ((64, 64, 20), (103, 25, 2), (104, 24, 16))


def exigir(condicion, pista):
    if not condicion:
        raise ArithmeticError(pista)


def nudos(d, ajustar=True):
    m = [(i*d + 64)//128 for i in range(257)]
    if ajustar and d % 64 == 31:
        m[36] -= 1
        m[92] += 1
    return m


def margenes(d, ajustar=True):
    """Solo expresiones afines al fijar d módulo 128."""
    m = nudos(d, ajustar)
    k = d//2
    exigir((m[0], m[128], m[256]) == (0, d, 2*d), d)
    yield k
    yield d - 2*k
    for i, t in CUBRIR:
        yield m[i] + m[128-i] - d
    for i in range(129):
        yield m[i]
        yield d - m[i]
    yield m[51] - m[50]
    for x, u, w, z, t in VENTANAS:
        X, Y, Z = m[x], m[u]-m[w], m[z]
        g, h = d-m[u]+k-X, k+m[w]-Z
        yield from (X, Y, Z, d-X-Z, g, h, g+1-X, g+1-Y, h+1-Y, h+1-Z)
    for a, b, t in SEPARAR:
        yield from (m[b], m[a]-m[b], m[2*a+b]-m[a], m[2*a+b]+1-2*m[a]-m[b])
    for a, b, t in PARTIR:
        yield from (m[a], m[b], m[a]+m[b]-d)
    yield m[256]-m[255]


def geometria():
    for s in range(1, 129):
        v = list(margenes(s))
        w = list(margenes(s+128))
        exigir(len(v) == len(w), s)
        for j, (a, b) in enumerate(zip(v, w)):
            exigir(b >= a >= 0, (s, j, a, b))
    return len(v)


def limpiar(c):
    return {i: v for i, v in sorted(c.items()) if v and i != 0}


def identidad():
    for tabla in (VENTANAS, CUBRIR, ACOTAR, SEPARAR, PARTIR):
        exigir(all(isinstance(f[-1], int) and f[-1] > 0 for f in tabla), tabla)
    F, P = Counter(), Counter()
    for x, u, w, z, t in VENTANAS:
        F[256] += t
        P[x] -= t
        P[u] -= t
        P[w] += t
        P[z] -= t
    for i, t in CUBRIR:
        P[i] += t
        P[128-i] += t
        F[128] -= t
    P[51] += 1
    P[50] -= 1
    for i, t in ACOTAR:
        F[i] += t
        P[i] -= t
    exigir(not limpiar(P), P)
    print("Suma intermedia en F", limpiar(F))
    for a, b, t in SEPARAR:
        F[2*a+b] += t
        F[a] -= t
        F[b] -= t
    for a, b, t in PARTIR:
        F[a] += t
        F[b] += t
        F[128] -= t
    F[256] += 1
    F[255] -= 1
    exigir(limpiar(F) == {128: -123, 256: 104}, F)
    print("Suma final en F", limpiar(F))


def ensayos():
    # Comprobación adicional del transporte, fuera de la prueba universal.
    # Enumerar progresiones en la unión de las ventanas completas de llegada.
    # Sus preimágenes deben ser progresiones no constantes.
    triples = 0
    for d in range(1, 129):
        m, k = nudos(d), d//2
        for x, u, w, z, t in VENTANAS:
            pre = {}
            for j, (a, b) in enumerate(((0, m[x]), (d-m[u], d-m[w]), (d-m[z], d))):
                for i in range(a, b):
                    y = i+j*k
                    exigir(y not in pre and 0 <= y < 2*d, (d, x, y))
                    pre[y] = i
            for a, c in combinations(sorted(pre), 2):
                if (a+c) % 2 == 0 and (a+c)//2 in pre:
                    b = (a+c)//2
                    exigir(pre[a] != pre[c] and pre[a]+pre[c] == 2*pre[b], (d, x, a, b, c))
                    triples += 1
    fallos = [s for s in range(1, 129) if min(margenes(s, False)) < 0]
    exigir(fallos == [31, 95], fallos)
    print("Progresiones comprobadas", triples)
    print("Residuos que fallan al suprimir el ajuste", fallos)


if __name__ == "__main__":
    print("Márgenes por clase módulo 128", geometria())
    identidad()
    ensayos()
