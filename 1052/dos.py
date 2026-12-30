"""Búsqueda íntegra de la forma K = p² q². Python 3.9 o posterior."""
from collections import Counter
from functools import lru_cache
from math import isqrt, prod

cuenta = Counter()
pares = set()


@lru_cache(maxsize=200000)
def posible(n):
    """Solo condiciones necesarias. Conservar un compuesto no resta cobertura."""
    if n < 3 or n % 2 == 0:
        return False
    for t in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        if n % t == 0:
            return t == n
    return pow(2, n - 1, n) == pow(3, n - 1, n) == 1


def partes(r, limite=None):
    """Producto elegido y multiconjunto sobrante."""
    lista = [(1, ())]
    for t, n in Counter(r).items():
        lista = [(m * t**i, s + (t,) * (n-i))
                 for m, s in lista for i in range(n+1)
                 if limite is None or m*t**i <= limite]
    return lista


def sucesores(l, r, H, vedados):
    """Todos los simples x entre l+1 y H que pueden consumir parte de r."""
    for D, resto in partes(r, (H+1)//2):
        h = max(1, ((l+1)//D).bit_length())
        x = (D << h) - 1
        while x <= H:
            if x not in vedados and posible(x):
                yield x, resto+(x,), h
            x = x*2+1
            h += 1


def prefijos(l, r, N, vedados):
    """N/producto(r) es la abundancia acumulada."""
    pila = [(l, r, N)]
    while pila:
        l, r, N = pila.pop()
        M = 2*prod(r)
        if N >= M:
            continue
        H = 1 + (2*len(r) + 18)*M//(M-N)
        yield l, r, N, M, H
        l = max(l, N//(M-N))
        if H > l:
            for x, resto, h in sucesores(l, r, H, vedados):
                pila.append((x, resto, N << h))


def raiz(x, k):
    if k == 1:
        return x
    if k == 2:
        return isqrt(x)
    if k == 4:
        return isqrt(isqrt(x))
    assert k == 3
    a, b = 0, 1 << ((x.bit_length()+2)//3)
    while a+1 < b:
        m = (a+b)//2
        if m**3 <= x:
            a = m
        else:
            b = m
    return a


def candidatos(l, r, N, M, H, doble):
    """Valores del siguiente primo repetido tras eliminar el segundo si procede."""
    if H <= l:
        return
    for d in ((1, 2) if doble else (1,)):
        bases = {1}
        for t in r:
            bases = {b*w for b in bases for w in (1, t, t**d)}
        num, den = N**d, M**d
        for k in ((1, 2) if d == 1 else (2, 3, 4)):
            minimo, maximo = (l+1)**k, H**k
            for b in bases:
                C = b << max(1, (minimo//b).bit_length())
                while C*num < maximo*den:
                    a = max(l, raiz(C*num//den, k))
                    z = min(H, raiz(C-1, k))
                    if not doble:
                        a = max(a, raiz(C-1, k)-1)
                    for p in range((a+1) | 1, z+1, 2):
                        if posible(p):
                            yield p
                    C *= 2


def cadena(p, r):
    """Devuelve caminos truncados antes de un posible q y caminos completos."""
    x = p*p
    rem = list(r) + [p, p]
    h = 0
    usados = ()
    while True:
        t = x+1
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
        x = t


def par(p, q, l, r, N, usados):
    """Después de ambos árboles impares solo queda el de la potencia de dos."""
    pares.add((p, q))
    pila = [(l, r, N)]
    while pila:
        x, r, a = pila.pop()
        b = 2*prod(r)
        cuenta["par"] += 1
        potencia, resto = divmod(a, b-a)
        if resto == 0 and potencia >= 2 and potencia & (potencia-1) == 0:
            raise ArithmeticError(("superviviente", p, q, potencia, x, a, b))

        coste = 2*len(r) + 5
        H = 1 + coste*b//(b-a)
        desde = max(x, a//(b-a))
        if H <= desde:
            continue
        corte = 4*H
        suma = coste
        for z, otras, h in sorted(sucesores(desde, r, corte, usados+(p,q)), reverse=True):
            suma += (2*corte+z-2)//(z-1)
            if z <= H and suma*b >= corte*(b-a):
                pila.append((z, otras, a << h))


def separado(p, r, N, usados):
    """El árbol de p² se cierra sin consumir q."""
    for l, puntas, a, b, H in prefijos(p, r, N, usados):
        cuenta["prefijo q"] += 1
        for q in set(candidatos(l, puntas, a, b, H, False)):
            if q in usados:
                continue
            cuenta["candidatos q"] += 1
            for t, rem, h, camino in cadena(q, puntas):
                if t is None and not set(camino).intersection(usados) and a << h < 2*prod(rem):
                    cuenta["cierre q"] += 1
                    par(p, q, q, rem, a << h, usados+camino)


def inversa(q, l, r, h, vedados):
    """Reconstruye de menor a mayor los simples del árbol de q² por encima de p."""
    W = q*q+1
    D = prod(r) << h
    if D < W:
        return
    if D == W:
        yield ()
        return
    if h <= 1:
        return
    H = min(W//2, 1 + 6*D//(D-W))
    if H <= l:
        return
    for x, resto, s in sucesores(l, r, H, vedados):
        if s < h:
            for otros in inversa(q, x, resto, h-s, vedados):
                yield (x,)+otros


def enlazado(p, q, r, N, usados):
    """El árbol de p² consume q. Queda una sola copia de q."""
    # La abundancia actual es N*q/prod(r).
    if N*q >= 2*prod(r):
        return
    for base, rem in partes(r+(q,)):
        k = max(1, (q*q//base).bit_length())
        if N << k >= 2*prod(rem):
            continue
        lista = list(r+(q,))
        for t in rem:
            lista.remove(t)
        for camino in inversa(q, p, tuple(lista), k, usados+(q,)):
            cuenta["cierre conjunto"] += 1
            par(p, q, p, rem, N << k, usados+camino)


def resolver():
    for l, r, N, M, H in prefijos(1, (), 1, ()):
        cuenta["prefijo p"] += 1
        for p in set(candidatos(l, r, N, M, H, True)):
            cuenta["candidatos p"] += 1
            for q, rem, h, usados in cadena(p, r):
                if q is None:
                    if N << h < 2*prod(rem):
                        cuenta["separado"] += 1
                        separado(p, rem, N << h, usados)
                else:
                    cuenta["enlazado"] += 1
                    enlazado(p, q, rem, N << h, usados)
    print(cuenta)
    print(len(pares), sorted(pares))
    print("Sin supervivientes")


if __name__ == "__main__":
    resolver()
