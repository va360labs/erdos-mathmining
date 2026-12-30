"""Controles finitos independientes de las cotas asintóticas. Solo biblioteca estándar."""

from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod


def exigir(condicion, mensaje):
    if not condicion:
        raise ArithmeticError(mensaje)


def multiplicidad(valores):
    exigir(len(valores) == len(set(valores)), "Se repitió un elemento")
    sumas = Counter(a + b for a, b in combinations_with_replacement(valores, 2))
    return max(sumas.values(), default=0)


def evaluar(p, coef, x):
    y = 1
    for c in coef:
        y = (y * x + c) % p
    return y


def graficas():
    for h, p in [(1, 7), (2, 5), (2, 7), (3, 7)]:
        # Reflejar una parábola crea colisiones mixtas deliberadas.
        prefijo = [2*p*p - (2*p*x + x*x % p) for x in range(p)]
        exigir(multiplicidad(prefijo) <= h, "Prefijo de prueba")
        d = h + 1 + ((h + 1) % 2)
        abscisas = list(combinations(range(p), h + 1))
        frecuencias = [Counter() for _ in abscisas]
        malas = podas = grafos = 0
        for coef in product(range(p), repeat=d):
            y = [evaluar(p, coef, x) for x in range(p)]
            for f, xx in zip(frecuencias, abscisas):
                f[tuple(y[x] for x in xx)] += 1
            g = [1000 + 2 * p * x + y[x] for x in range(p)]
            exigir(multiplicidad(g) <= d // 2, "Suma interna")
            exigir(min(b - a for a, b in zip(g, g[1:])) >= p + 1, "Separación")
            # Una restricción determinista simula el paso a un subconjunto.
            for u in (g, [a for a in g if a % 3 != 1]):
                mixtas = defaultdict(list)
                for a, b in product(u, prefijo):
                    mixtas[a+b].append(a)
                coste = sum(comb(len(v), h+1) for v in mixtas.values())
                restantes = set(u)
                for v in mixtas.values():
                    for grupo in combinations(v, h+1):
                        if restantes.issuperset(grupo):
                            restantes.remove(grupo[-1])
                exigir(len(u) - len(restantes) <= coste, "Coste")
                exigir(multiplicidad(list(prefijo) + sorted(restantes)) <= h, "Poda")
                malas += coste
                podas += len(u) - len(restantes)
            grafos += 1
        for f in frecuencias:
            exigir(len(f) == p**(h+1) and set(f.values()) == {p**(d-h-1)},
                   "No hay independencia uniforme")
        exigir(malas > 0 and podas > 0, "Falta un caso con eliminación")
        print("h, p, gráficas, grupos malos, puntos eliminados", h, p, grafos, malas, podas)


def cifras():
    # Versiones reducidas de las cifras de Sidon. El tamaño por cifra se
    # fija en tres para poder enumerar todas las sumas incluso en Q enormes.
    q = [10**(8 * 4**j) for j in range(4)]
    u = [[x//3 + 10**(4*4**j)*d for d in (0, 1, 3)]
         for j, x in enumerate(q)]
    for r in range(1, 5):
        a = set()
        for s in range(1, r+1):
            for indices in combinations(range(len(q)), s):
                corte = prod(q[j] for j in indices)
                local = set()
                for tupla in product(*(u[j] for j in indices)):
                    n = 0
                    for j, z in zip(indices, tupla):
                        n = z + q[j] * n
                    exigir(0 < n < corte, "Corte")
                    local.add(n)
                exigir(len(local) == 3**s and a.isdisjoint(local), "Identificación de cifras")
                a.update(local)
        m = multiplicidad(sorted(a))
        exigir(m == 2**(r-1), "Tope agrupado")
        print("r, elementos, multiplicidad sin ordenar", r, len(a), m)


def obstaculo():
    # Dos opciones por intervalo y cinco tandas. Se conservan las separaciones
    # y todas las tuplas, no la longitud asintótica de los intervalos.
    piezas = []
    centro = 1
    for k in range(2, 7):
        inicio = 101 * centro
        opciones = [(inicio*200**j, inicio*200**j+1) for j in range(k)]
        usados = set()
        for etiquetas in product(*opciones):
            centro = 101 * max(centro, opciones[-1][-1])
            bloque = [(centro - e, centro) for e in etiquetas]
            exigir(all(v + e == centro for (v, _), e in zip(bloque, etiquetas)),
                   "Suma prescrita")
            usados.add(etiquetas)
            piezas.extend(bloque)
        exigir(len(usados) == 2**k, "Cobertura de elecciones")
    exigir(len({v for v, _ in piezas}) == len(piezas), "Colisión de elementos")
    centros = {}
    cuentas = Counter()
    for (x, t), (y, r) in combinations_with_replacement(piezas, 2):
        c = (t, r)
        exigir(centros.setdefault(x+y, c) == c, "Suma con centros ambiguos")
        cuentas[x+y] += 1
    exigir(max(cuentas.values()) == 2, "Tope del obstáculo")
    print("Elementos, pares, sumas dobles", len(piezas), sum(cuentas.values()),
          sum(v == 2 for v in cuentas.values()))


if __name__ == "__main__":
    graficas()
    cifras()
    obstaculo()
