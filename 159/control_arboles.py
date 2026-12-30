"""Ensayo de las copias inducidas de P(F) y de las segundas vecindades.

El grafo de ambiente puede contener triángulos. La subfamilia de caminos
se toma en un subgrafo propio, y la ausencia de aristas sobrantes se
verifica en el grafo de ambiente.
"""
from itertools import combinations, product


def construir(p):
    # Un vértice (a, V) se representa como a*p+V.
    n = p*p
    g = [set() for _ in range(n)]
    h = [set() for _ in range(n)]
    for x in range(n):
        a, v = divmod(x, p)
        for u in range(p):
            y = u*p + (a*u-v) % p
            if y == x:
                continue
            g[x].add(y)
            if (x+y) % 29:
                h[x].add(y)
    assert all(x in h[y] for x in range(n) for y in h[x])
    assert all(x in g[y] for x in range(n) for y in g[x])
    # La ausencia de cuadrados se sigue de la ecuación lineal para u.
    assert any(g[x] & g[y] for x in range(n) for y in g[x])
    return g, h


def esferas(h, x):
    ramas = {}
    for u in h[x]:
        for z in h[u] - h[x] - {x}:
            assert z not in ramas
            ramas[z] = u
    return ramas


def probar(g, h, x, y, k):
    assert y in h[x]
    izq, der = esferas(h, x), esferas(h, y)
    s = izq.keys() & der.keys()
    assert all(izq[z] != der[z] for z in s)
    derechos = {der[z] for z in s}
    assert not any(g[u] & derechos for u in {izq[z] for z in s})
    vecinos = {w: h[w] & s for w in s}
    quitar = [w for w in s if len(vecinos[w]) < 8*k]
    while quitar:
        w = quitar.pop()
        for v in vecinos.pop(w):
            vecinos[v].remove(w)
            if len(vecinos[v]) == 8*k-1:
                quitar.append(v)
    assert vecinos
    raices = sorted(vecinos)
    total = 0
    for padres in product(*(range(i) for i in range(1, k))):
        imagen = [raices[total % len(raices)]]
        for j in padres:
            w = imagen[j]
            usados = set(imagen)
            conectores = {c[z] for c in (izq, der) for z in imagen}
            opciones = []
            for z in vecinos[w]:
                if z in usados or (g[z] & usados) != {w}:
                    continue
                if any(c[z] in conectores or g[c[z]] & conectores for c in (izq, der)):
                    continue
                opciones.append(z)
            assert len(vecinos[w])-len(opciones) < 6*len(imagen)
            imagen.append(min(opciones))
        vertices = {x, y}
        requeridas = [(x, y)]
        for z in imagen:
            u, v = izq[z], der[z]
            vertices.update([z, u, v])
            requeridas.extend([(x, u), (u, z), (z, v), (v, y)])
        requeridas.extend((imagen[i], imagen[j]) for i, j in enumerate(padres, 1))
        assert len(vertices) == 3*k+2
        assert all(v in h[u] for u, v in requeridas)
        assert sum(v in g[u] for u, v in combinations(vertices, 2)) == len(requeridas)
        total += 1
    print("Orden, opuestos, tamaño de la parte de grado alto, k, pruebas",
          len(g), len(s), len(vecinos), k, total)
    return total


if __name__ == "__main__":
    total = 0
    for p, k in [(61, 4), (89, 6), (127, 8)]:
        g, h = construir(p)
        total += probar(g, h, 0, p, k)
    print("Copias verificadas", total)
