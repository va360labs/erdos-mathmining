"""Dos bases de exponentes 2 o 3, con al menos un cubo. Python 3.9 o posterior."""
from math import isqrt, prod

from dos import candidatos, cuenta, par, pares, partes, posible, prefijos, sucesores


def menores(l, r, H):
    """p² y q³. Prolongar por el factor q+1 permite aplicar la raíz única a p."""
    for D, _ in partes(r):
        for k in (1, 2):
            C = D << max(1, ((l+1)**k//D).bit_length())
            while C <= (H+1)**k:
                p = C-1 if k == 1 else isqrt(C-1)
                if l < p <= H and posible(p):
                    yield p
                C *= 2


def bases(l, r, N, M, H, vedados, e, primera):
    """El cubo permite descontar ya el factor p+1 de p³+1."""
    if e == 3:
        for p, resto, s in sucesores(l, r, H, vedados):
            yield p, resto[:-1], s
    else:
        opciones = menores(l, r, H) if primera else candidatos(l, r, N, M, H, False)
        for p in set(opciones):
            if p not in vedados:
                yield p, r, 0


def descenso(p, e, r, h):
    """Tras descontar p+1 en el caso cúbico, queda a lo sumo un hijo grande."""
    t = p*p+1 if e == 2 else p*p-p+1
    rem = list(r) + [p]*e
    usados = ()
    while True:
        s = (t & -t).bit_length()-1
        t >>= s
        h += s
        for y in rem.copy():
            if t % y == 0:
                t //= y
                rem.remove(y)
        if t == 1:
            yield None, tuple(rem), h, usados
            return
        if t <= p or not posible(t):
            return
        yield t, tuple(rem), h, usados
        usados += (t,)
        t += 1


def separado(p, f, r, N, usados):
    for l, puntas, a, b, H in prefijos(p, r, N, usados):
        cuenta["prefijo q"] += 1
        for q, resto, s in bases(l, puntas, a, b, H, usados, f, False):
            cuenta["candidatos q"] += 1
            for t, rem, h, camino in descenso(q, f, resto, s):
                if t is None and not set(camino).intersection(usados) and a << h < 2*prod(rem):
                    cuenta["cierre q"] += 1
                    par(p, q, q, rem, a << h, usados+camino)


def inversa(W, hojas, l, r, h, vedados):
    """Árbol con raíz W-1. Las hojas mayores que p son a lo sumo 2f-1."""
    P = prod(r) << h
    if P == W:
        yield ()
        return
    if P < W or h <= 1:
        return
    H = min(W//2, 1 + 2*hojas*P//(P-W))
    if H <= l:
        return
    for x, resto, s in sucesores(l, r, H, vedados):
        if s < h:
            for otros in inversa(W, hojas, x, resto, h-s, vedados):
                yield (x,)+otros


def enlazado(p, q, f, r, N, usados):
    if N*q >= 2*prod(r):
        return
    recursos = r + (q,)*(f-1)
    for base, rem in partes(recursos):
        k = max(1, (q**f//base).bit_length())
        if N << k >= 2*prod(rem):
            continue
        lista = list(recursos)
        for t in rem:
            lista.remove(t)
        for camino in inversa(q**f+1, 2*f-1, p, tuple(lista), k, usados+(q,)):
            cuenta["cierre conjunto"] += 1
            par(p, q, p, rem, N << k, usados+camino)


def resolver(e, f):
    assert (e, f) in ((2, 3), (3, 2), (3, 3))
    cuenta.clear()
    pares.clear()
    for l, r, N, M, H in prefijos(1, (), 1, ()):
        cuenta["prefijo p"] += 1
        for p, resto, s in bases(l, r, N, M, H, (), e, True):
            cuenta["candidatos p"] += 1
            for q, rem, h, usados in descenso(p, e, resto, s):
                if q is None:
                    if N << h < 2*prod(rem):
                        cuenta["separado"] += 1
                        separado(p, f, rem, N << h, usados)
                else:
                    cuenta["enlazado"] += 1
                    enlazado(p, q, f, rem, N << h, usados)
    print("Exponentes", e, f)
    print(cuenta)
    print(len(pares), sorted(pares))
    print("Sin supervivientes", flush=True)


if __name__ == "__main__":
    for caso in ((2, 3), (3, 2), (3, 3)):
        resolver(*caso)
