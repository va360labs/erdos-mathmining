"""Comprobación finita de la poda y las segundas vecindades de pentagonos.md.

Ejecutar con Python 3.10 o posterior, sin dependencias externas.
Se recorren todos los subgrafos generadores del Petersen y dos casos de
19 vértices. Se fija un orden de poda. Para cada resultado no vacío se
comprueban todas las aristas entre supervivientes. Si se perdió alguna de
ellas, se recorren TODOS los subconjuntos no vacíos del grafo final, incluso
los que no contienen sus extremos. Los recuentos son por caso y subconjunto.
"""

from collections import Counter
from itertools import combinations


def arista(x, y):
    return (x, y) if x < y else (y, x)


def vecindades(n, aristas):
    vecinos = [set() for _ in range(n)]
    for x, y in aristas:
        vecinos[x].add(y)
        vecinos[y].add(x)
    return vecinos


def pentagonos(n, aristas):
    """Censo independiente por conjuntos de cinco vértices en el grafo base."""
    vecinos = vecindades(n, aristas)
    for x, y in combinations(range(n), 2):
        comunes = vecinos[x] & vecinos[y]
        assert len(comunes) <= 1
        assert not comunes or (x, y) not in aristas
    # En cintura al menos cinco todo pentágono es inducido. Un grafo simple
    # 2-regular sobre cinco vértices solo puede ser un ciclo de longitud cinco.
    ciclos = []
    for cinco in combinations(range(n), 5):
        parte = set(cinco)
        if all(len(vecinos[x] & parte) == 2 for x in parte):
            ciclos.append(frozenset(combinations(cinco, 2)) & aristas)
    return ciclos


def podar(n, originales, ciclos, D, T):
    """Primero el menor vértice admisible, luego la menor arista admisible."""
    actuales = set(originales)
    while True:
        vecinos = vecindades(n, actuales)
        # Los aislados se consideran ya eliminados.
        x = next((v for v in range(n) if 0 < len(vecinos[v]) < D), None)
        if x is not None:
            actuales.difference_update(arista(x, y) for y in vecinos[x])
            continue
        carga = Counter(e for ciclo in ciclos if ciclo <= actuales for e in ciclo)
        e = min((e for e in actuales if carga[e] < T), default=None)
        if e is None:
            return actuales, vecinos
        actuales.remove(e)


def comprobar_ramas(vertices, vecinos, D):
    """Para cada raíz, asigna a cada vértice a distancia dos su primer paso."""
    ramas = {}
    for x in vertices:
        assert len(vecinos[x]) >= D
        ramas[x] = {}
        for u in vecinos[x]:
            rama = vecinos[u] - {x}
            for z in rama:
                assert z not in vecinos[x] and z not in ramas[x]
                assert not rama & vecinos[z]
                ramas[x][z] = u
        assert len(ramas[x]) >= D * (D - 1)
    return ramas


def comprobar_arista(e, finales, ciclos, ramas, vecinos, T, cuentas):
    """Compara la esfera opuesta con el censo directo, incluso si e se borró."""
    x, y = e
    opuestos = ramas[x].keys() & ramas[y].keys()
    directos = {c for c in ciclos if e in c and c - {e} <= finales}
    reconstruidos = set()
    interiores = []
    for z in sorted(opuestos):
        u, w = ramas[x][z], ramas[y][z]
        assert len({x, y, z, u, w}) == 5
        assert z not in vecinos[x] | vecinos[y]
        camino = frozenset((arista(x, u), arista(u, z), arista(z, w), arista(w, y)))
        assert camino <= finales
        reconstruidos.add(camino | {e})
        interiores.append({u, z, w})
    assert reconstruidos == directos and len(directos) == len(opuestos)
    if e not in finales:
        assert len(opuestos) < T
        cuentas["borradas"] += 1
        cuentas["interseccion_positiva"] += bool(opuestos)
        return
    assert len(opuestos) >= T
    cuentas["conservadas"] += 1
    # Cada elección voraz descarta todos los pentágonos que comparten un
    # vértice interior. Comprobamos la cota para cada elección posible.
    delta = max(map(len, vecinos))
    usados = set()
    elegidos = 0
    for trio in interiores:
        assert sum(bool(trio & otro) for otro in interiores) <= 2 * delta + 1
        if not trio & usados:
            usados.update(trio)
            elegidos += 1
    assert elegidos * (2 * delta + 1) >= len(opuestos)


def mascaras(vertices, aristas):
    return [sum(1 << j for j, y in enumerate(vertices) if arista(x, y) in aristas)
            for x in vertices]


def comprobar_subconjuntos(n, vertices, originales, finales, D, T, cuentas):
    """Programación dinámica exacta para G, H y J, el grafo de aristas borradas."""
    g = mascaras(vertices, originales)
    h = mascaras(vertices, finales)
    j = [a & ~b for a, b in zip(g, h)]
    total = 1 << len(vertices)
    ag, ah, aj, eg, ej = (bytearray(total) for _ in range(5))
    # Todas las desigualdades se comprueban con denominadores eliminados.
    potencias = [(n**r, (D * (D - 1))**r, T**r) for r in (1, 2, 3)]
    perdidas = 0
    for s in range(1, total):
        i = (s & -s).bit_length() - 1
        resto = s & (s - 1)
        # Un independiente máximo evita i o lo usa y evita a sus vecinos.
        ag[s] = max(ag[resto], 1 + ag[resto & ~g[i]])
        ah[s] = max(ah[resto], 1 + ah[resto & ~h[i]])
        aj[s] = max(aj[resto], 1 + aj[resto & ~j[i]])
        eg[s] = eg[resto] + (resto & g[i]).bit_count()
        ej[s] = ej[resto] + (resto & j[i]).bit_count()
        tam = s.bit_count()
        assert eg[s]**2 <= tam**3
        assert ag[s] <= ah[s]
        perdidas += ag[s] < ah[s]
        for nr, dr, tr in potencias:
            assert nr * ag[s] >= dr * ah[s] - tr * eg[s]
            assert nr * aj[s] >= dr * tam - tr * ej[s]
            if 4 * n**3 * tr**2 <= nr**2:
                assert dr * ah[s] <= 2 * nr * ag[s]
                assert 2 * dr * tam <= 3 * nr * aj[s]
    cuentas["subconjuntos"] += total - 1
    cuentas["perdidas"] += perdidas


def caso(n, originales, ciclos, D, T, cuentas):
    cuentas["podas"] += 1
    finales, vecinos = podar(n, originales, ciclos, D, T)
    if not finales:
        return
    cuentas["no_vacios"] += 1
    vertices = [v for v in range(n) if vecinos[v]]
    ramas = comprobar_ramas(vertices, vecinos, D)
    internas = {(x, y) for x, y in originales if vecinos[x] and vecinos[y]}
    for e in internas:
        comprobar_arista(e, finales, ciclos, ramas, vecinos, T, cuentas)
    if internas != finales:
        cuentas["con_borradas"] += 1
        comprobar_subconjuntos(n, vertices, internas, finales, D, T, cuentas)


def main():
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O para activar las comprobaciones.")
    cuentas = Counter()
    # Petersen como grafo de los pares disjuntos de un conjunto de tamaño 5.
    pares = [set(p) for p in combinations(range(5), 2)]
    base = {(i, j) for i, j in combinations(range(10), 2) if not pares[i] & pares[j]}
    ciclos = pentagonos(10, base)
    assert len(base) == 15 and len(ciclos) == 12
    assert all(sum(e in c for c in ciclos) == 4 for e in base)
    for tam in range(16):
        for subgrafo in combinations(sorted(base), tam):
            for D, T in ((2, 1), (2, 2), (3, 2)):
                caso(10, set(subgrafo), ciclos, D, T, cuentas)

    # Dos Petersen comparten solo el vértice 0. La arista extra (1,10)
    # crea un único pentágono y deja una intersección no vacía al borrarse.
    copia = [0] + list(range(10, 19))
    doble = base | {(copia[x], copia[y]) for x, y in base} | {(1, 10)}
    ciclos = pentagonos(19, doble)
    assert len(ciclos) == 25
    assert sum((1, 10) in c for c in ciclos) == 1
    for D, T in ((2, 2), (3, 3)):
        caso(19, doble, ciclos, D, T, cuentas)

    assert cuentas["podas"] == 98_306 and cuentas["no_vacios"] == 8_790
    assert cuentas["con_borradas"] == cuentas["borradas"] == 32
    assert cuentas["interseccion_positiva"] == 2
    assert cuentas["subconjuntos"] == 1_079_264 and cuentas["perdidas"] == 35_416
    for nombre, cantidad in sorted(cuentas.items()):
        print(f"{nombre} = {cantidad}")
    print("Todas las comprobaciones pasaron.")


if __name__ == "__main__":
    main()
