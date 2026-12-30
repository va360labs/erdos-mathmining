"""Comprueba la construcción en cuerpos primos. Requiere Python 3.10+.

Se enumeran las rectas polares de los supervivientes por su ecuación lineal.
No se usan las fórmulas de grados de la prueba para calcular los grados.
"""
from math import isqrt
from collections import Counter


def exigir(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def hipotesis(q):
    return (q > 11 and q % 8 == 1
            and all(q % k for k in range(2, isqrt(q)+1))
            and pow(2, (q-1)//4, q) == 1)


def eliminar(q):
    # Representantes con Y=1, o con Y=0 y X=1, o el último punto Z0.
    raices = {x*x % q: x for x in range(q)}
    i = raices[q-1]
    d = raices[(q+1)//2]
    c = i*d % q
    r = (d+c) % q
    H = {v for v in range(q) if (v*v-1) % q in raices and v not in (1, q-1)}
    T = {s*x % q for x in (d, 2*d, i) for s in (-1, 1)}
    E = {0} | {(s+j*c) % q for s in (-1, 1) for j in (-1, 1)}
    fuera = {(0, 0, 1)}
    for a, conservar in ((1, E), (r, H-T)):
        fuera.add((-a*a % q, 1, 0))
        fuera.update((a*a % q, 1, a*u % q) for u in range(q) if u not in conservar)
    exigir(2*len(fuera) == 3*q+11, "número de eliminados")
    return fuera


def puntos(q):
    for x in range(q):
        for z in range(q):
            yield x, 1, z
    for z in range(q):
        yield 1, 0, z
    yield 0, 0, 1


def polar(p, q):
    x, y, z = p
    if y:
        for w in range(q):
            yield (2*z*w-x) % q, 1, w
        if z:
            yield 1, 0, pow(2*z, -1, q)
        else:
            yield 0, 0, 1
    elif z:
        w = x*pow(2*z, -1, q) % q
        for u in range(q):
            yield u, 1, w
        yield 1, 0, 0
    else:
        for w in range(q):
            yield 1, 0, w
        yield 0, 0, 1


def verificar(q, control=False):
    exigir(hipotesis(q) != control, "hipótesis del ejemplo")
    fuera = eliminar(q)
    t = (q+7)//2
    M = q*q-t
    n = M-q
    indice = {p: j for j, p in enumerate(p for p in puntos(q) if p not in fuera)}
    N = len(indice)
    exigir(N == M-1 and M % 2 == 1 and M-1 < (q+1)*(q-1), "paridad y orden")
    grados = Counter()
    # En el primer ejemplo se recuentan todos los caminos de longitud dos
    # para comprobar también la exclusión de C4 de forma independiente.
    pares = bytearray(N*N) if q == 73 else None
    for p in indice:
        vecinos = [indice[v] for v in polar(p, q) if v != p and v in indice]
        exigir(len(set(vecinos)) == len(vecinos), "vecino duplicado")
        grados[len(vecinos)] += 1
        if pares is not None:
            vecinos.sort()
            for j, u in enumerate(vecinos):
                base = N*u
                for v in vecinos[j+1:]:
                    if pares[base+v]:
                        raise ValueError("dos vecinos comunes")
                    pares[base+v] = 1
    delta = min(grados)
    exigir(sum(k*v for k, v in grados.items()) % 2 == 0, "suma de grados")
    if control:
        exigir(delta < q-1, "el control no detectó pérdida de grado")
        print(f"Control negativo q={q}. Grado mínimo {delta}, se requiere {q-1}.")
    else:
        exigir(delta >= q-1 and N-1-delta < n, "grado mínimo")
        print(f"q={q}, n={n}, M={M}, vértices={N}, grados={dict(sorted(grados.items()))}")


if __name__ == "__main__":
    for q in (73, 233, 257, 281):
        verificar(q)
    verificar(97, control=True)
