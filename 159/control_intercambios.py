"""Ensayos exactos de las operaciones entre fibras y de la matriz de polaridad."""
from itertools import permutations, product, combinations


def vecinos(perms, q):
    filas = [set() for _ in range(4*q)]
    for (i, j), p in zip(combinations(range(4), 2), perms):
        for x, y in enumerate(p):
            filas[q*i+x].add(q*j+y)
            filas[q*j+y].add(q*i+x)
    return filas


def valido(filas):
    for x, fila in enumerate(filas):
        for y in range(x):
            if len(fila & filas[y]) > int(y not in fila):
                return False
    return True


def probar(q):
    # Reetiquetar dentro de cada fibra permite fijar las tres primeras biyecciones.
    ident = tuple(range(q))
    candidatas = list(permutations(ident))
    permitidas = 0
    cambios = 0
    # Para q=7 restringimos las dos siguientes a traslaciones para acotar el ensayo.
    iniciales = candidatas if q <= 5 else [tuple((i+a) % q for i in ident) for a in range(q)]
    for p1, p2 in product(iniciales, repeat=2):
        fijas = [ident]*3+[p1, p2]
        grafo = vecinos(fijas, q)
        if not valido(grafo):
            continue
        pares = set()
        for x in range(q):
            capa = {2*q+x}
            for _ in range(3):
                capa = set().union(*(grafo[v] for v in capa))
                pares.update((x, y-3*q) for y in capa if y >= 3*q)
        adm = set()
        for p in candidatas:
            posible = not any((x, p[x]) in pares for x in range(q))
            assert posible == valido(vecinos(fijas+[p], q))
            if posible:
                adm.add(p)
        permitidas += len(adm)
        for p in adm:
            for a, b, c in permutations(ident, 3):
                # xy', x'y, zw  con x=a, x'=b, z=c.
                if (a, p[b]) in pares or (b, p[c]) in pares or (c, p[a]) in pares:
                    continue
                nueva = list(p)
                nueva[a], nueva[b], nueva[c] = p[b], p[c], p[a]
                assert tuple(nueva) in adm
                assert nueva[a] == p[b]
                nueva[a], nueva[b], nueva[c] = nueva[c], nueva[a], nueva[b]
                assert tuple(nueva) == p
                cambios += 1
    print("q, recubrimientos normalizados, intercambios permitidos", q, permitidas, cambios)
    return cambios


def polaridad(p):
    # La identidad matricial del §2 vale también para un cuerpo primo de orden p.
    v = list(product(range(p), repeat=2))
    filas = [{(u, (a*u-b) % p) for u in range(p)} for a, b in v]
    for i, (a, b) in enumerate(v):
        for j, (u, w) in enumerate(v):
            assert (v[i] in filas[j]) == (v[j] in filas[i])
            assert len(filas[i] & filas[j]) == p*(i == j) + 1 - (a == u)
    return len(v)**2


if __name__ == "__main__":
    total = sum(probar(q) for q in (3, 4, 5, 7))
    assert total > 0
    print("Entradas matriciales", sum(polaridad(p) for p in (2, 3, 5, 7, 11, 13)))
