"""Comprobaciones exactas de diferencias.md. Ejecutar con python -B control_grupos.py.

Se usan todos los grupos abelianos de orden 2 a 18, hasta isomorfismo, todos
sus subgrupos y todos sus conjuntos B_3 de tamaño al menos dos. En [1,16]
se incluyen todos los B_3 no vacíos y todos los módulos de 1 a 17.
Los controles finitos no demuestran las estimaciones asintóticas.
"""

from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from math import comb, gcd, prod


def factores(n, minimo=2):
    """Todas las cadenas de factores invariantes d1 | d2 | ... de producto n."""
    for d in range(minimo, n + 1):
        if n % d:
            continue
        if n == d:
            yield (d,)
        else:
            for resto in factores(n // d, d):
                if resto[0] % d == 0:
                    yield (d,) + resto


class Grupo:
    def __init__(self, modulos):
        self.modulos = modulos
        self.v = prod(modulos)
        self.elementos = tuple(product(*(range(n) for n in modulos)))
        self.cero = self.elementos[0]
        self.ciclico = len(modulos) == 1
        self.cocientes = []
        for H in self.subgrupos():
            # Un representante de cada clase sirve de etiqueta para el cociente.
            clase = {}
            for x in self.elementos:
                if x not in clase:
                    clase.update((self.suma(x, h), x) for h in H)
            assert len(clase) == self.v
            assert len(set(clase.values())) * len(H) == self.v
            self.cocientes.append((H, clase))

    def suma(self, a, b):
        return tuple((x + y) % n for x, y, n in zip(a, b, self.modulos))

    def resta(self, a, b):
        return tuple((x - y) % n for x, y, n in zip(a, b, self.modulos))

    def multiplo(self, m, a):
        return tuple(m * x % n for x, n in zip(a, self.modulos))

    def total(self, marcas):
        s = self.cero
        for x in marcas:
            s = self.suma(s, x)
        return s

    def subgrupos(self):
        if self.ciclico:
            for q in range(1, self.v + 1):
                if self.v % q == 0:
                    yield frozenset((i,) for i in range(0, self.v, q))
            return
        # Tras cada paso figuran los subgrupos generados por cualquier
        # subconjunto de las marcas ya recorridas.
        familia = {frozenset([self.cero])}
        for x in self.elementos[1:]:
            orbita = {self.multiplo(m, x) for m in range(self.v)}
            for H in tuple(familia):
                if x not in H:
                    familia.add(frozenset(self.suma(h, y) for h in H for y in orbita))
        yield from familia


def es_b3(A, total):
    triples = combinations_with_replacement(A, 3)
    return len({total(P) for P in triples}) == comb(len(A) + 2, 3)


def verificar_cociente(G, A, D, ternas, H, clase):
    k, q = len(A), G.v // len(H)
    r = Counter(clase[x] for x in A)
    c = Counter(clase[G.resta(a, b)] for a, b in product(A, repeat=2))
    p = Counter(clase[G.suma(a, b)] for a, b in product(A, repeat=2))
    c0 = c[G.cero]
    etiquetas = (D & H) - {G.cero}
    dobles = {G.resta(a, b) for a, b in product(A, repeat=2)
              if a != b and clase[a] == clase[b] and r[clase[a]] == 2}
    assert len(etiquetas) == c0 - k == sum(n * (n - 1) for n in r.values())
    assert len(dobles) == 2 * sum(n == 2 for n in r.values())
    assert 2 * len(dobles) <= len(H)
    soluciones = 0
    for x, y in product(etiquetas, repeat=2):
        z = G.suma(x, y)
        if z in etiquetas:
            assert not ({x, y, z} & dobles)
            soluciones += 1
    assert soluciones == 12 * sum(comb(n, 3) for n in r.values())

    # Energía, términos simples y masa ausente, sin redondeo.
    E = sum(n * n for n in c.values())
    T = sum(n * p[clase[G.multiplo(2, i)]] for i, n in r.items())
    ausente = sum(r[clase[x]] for x in G.elementos if x not in ternas)
    assert E == sum(n * n for n in p.values())
    assert E == sum(n * r[clase[x]] for x, n in ternas.items())
    assert T - c0 == sum(r[clase[x]] for x, n in ternas.items() if n == 1)
    assert E == 2 * k * len(H) + (2 * k - 2) * c0 - T - 2 * ausente
    assert E <= 2 * k * len(H) + (2 * k - 1) * c0
    assert (q - 1) * (q * E - k**4) >= (q * c0 - k**2)**2
    if G.ciclico:
        assert (q * T - k**3)**2 <= 2 * q * c0 * (q * E - k**4)
    if 2 * G.v <= k**3:
        assert (q * c0 - k**2)**2 <= q * (q - 1) * (2 * k - 1) * c0
        exceso = q * len(D & H) - (k**2 - k + q)
        assert max(0, exceso)**2 <= k**2 * (q - 1) * (q - 1 + 2 * k)


def verificar_filas(G, A, D, W):
    k, v = len(A), G.v
    filas = defaultdict(list)
    pares = list(combinations_with_replacement(A, 2))
    for P, Q in product(pares, repeat=2):
        t = G.resta(G.total(P), G.total(Q))
        assert (t not in D) == set(P).isdisjoint(Q)
        if t not in D:
            filas[t].append((P, Q))

    defectos = Counter()
    suma_f = suma_h = 0
    for t in set(G.elementos) - D:
        m = len(filas[t])
        opuesto = G.resta(G.cero, t)
        positivo = Counter(x for P, Q in filas[t] for x in P)
        negativo = Counter(x for P, Q in filas[t] for x in Q)
        assert len(positivo) == sum(len(set(P)) for P, Q in filas[t])
        assert len(negativo) == sum(len(set(Q)) for P, Q in filas[t])
        f = sum(P[0] == P[1] for P, Q in filas[t])
        fm = sum(P[0] == P[1] for P, Q in filas[opuesto])
        h = sum(G.suma(a, t) not in W for a in A)
        hm = sum(G.resta(a, t) not in W for a in A)
        assert 2 * m == k - hm + f == k - h + fm
        e = f + h
        assert e == fm + hm
        defectos[e] += 1
        suma_f += f
        suma_h += h

        # Testigo explícito de mt en eA-eA, incluso cuando e es grande.
        izq = [a for a in A if positivo[a] == 2] + [a for a in A if not negativo[a]]
        der = [a for a in A if negativo[a] == 2] + [a for a in A if not positivo[a]]
        assert len(izq) == len(der) == e
        mt = G.multiplo(m, t)
        assert mt == G.resta(G.total(izq), G.total(der))
        if e == 0:
            assert 2 * m == k and mt == G.cero
        if e == 1:
            assert abs(2 * m - k) <= 1 and mt in D

    assert suma_f == k * comb(k, 2)
    assert suma_h == k * (v - len(W))
    saldo = sum((2 - e) * n for e, n in defectos.items())
    assert 2 * saldo == (k - 2) * (k**3 - k + 2 - 2 * v)
    cota = 0
    for m in {k // 2, (k + 1) // 2}:
        imagen = Counter(G.multiplo(m, x) for x in G.elementos)
        q = imagen[G.cero]
        assert len(imagen) * q == v and set(imagen.values()) == {q}
        assert any(H == imagen.keys() for H, clase in G.cocientes)
        cota += q * len(D & imagen.keys())
        if k % 2 == 0:
            cota += q
        if G.ciclico:
            assert q == gcd(m, v) and (k**3 - k - 2 * v) % (2 * q) == 0
    assert saldo <= 2 * defectos[0] + defectos[1] <= cota
    if G.ciclico and k >= 3:
        b = (1 + k % 2) * k**2
        resto = (k - 2) * (k**3 - 2 * v - k + 2) - 2 * b
        assert max(0, resto)**2 <= 5 * b**2
    return defectos


def verificar_grupo(G, A):
    k = len(A)
    D = {G.resta(a, b) for a, b in product(A, repeat=2)}
    ternas = Counter(G.resta(G.suma(a, b), c) for a, b, c in product(A, repeat=3))
    assert len(D) == k**2 - k + 1
    assert len(ternas) == k + k * comb(k, 2)
    assert all(ternas[x] == 2 * k - 1 for x in A)
    assert {x for x, n in ternas.items() if n == 1} == {
        G.resta(G.multiplo(2, a), b) for a, b in product(A, repeat=2) if a != b}
    for H, clase in G.cocientes:
        verificar_cociente(G, A, D, ternas, H, clase)
    return verificar_filas(G, A, D, set(ternas))


def verificar_intervalo(A, N, q):
    L = (N + q - 1) // q
    r = Counter(a % q for a in A)
    etiquetas = {(b - a) // q: a % q for a, b in combinations(A, 2) if (b - a) % q == 0}
    assert len(etiquetas) == sum(comb(n, 2) for n in r.values())
    assert all(0 < x < L for x in etiquetas)
    dobles = sum(r[i] == 2 for i in etiquetas.values())
    assert dobles == sum(n == 2 for n in r.values()) <= (L + 1) // 2
    soluciones = 0
    for x, y in product(etiquetas, repeat=2):
        z = x + y
        if z in etiquetas:
            assert etiquetas[x] == etiquetas[y] == etiquetas[z]
            assert r[etiquetas[z]] >= 3
            soluciones += 1
    assert soluciones == 2 * sum(comb(n, 3) for n in r.values())
    bajas = sum(comb(n, 2) - n * n // 4 for n in r.values() if n >= 3)
    assert 9 * bajas >= sum(n * n for n in r.values() if n >= 3)
    assert len(A) == len(r) + dobles + sum(n - 1 for n in r.values() if n >= 3)


def main():
    if not __debug__:
        raise SystemExit("Ejecutar sin -O para habilitar las aserciones.")
    grupos = casos = cocientes = 0
    defectos = Counter()
    for v in range(2, 19):
        for modulos in factores(v):
            G = Grupo(modulos)
            grupos += 1
            for k in range(2, v + 1):
                if comb(k + 2, 3) > v:
                    break
                for A in combinations(G.elementos, k):
                    if es_b3(A, G.total):
                        defectos.update(verificar_grupo(G, A))
                        casos += 1
                        cocientes += len(G.cocientes)
    print(f"Orden 2 a 18. {grupos} grupos, {casos} conjuntos B_3 y {cocientes} pares (A,H).")

    # El módulo 38 exhibe filas de defecto cero con k = 4.
    for v, marcas in [(13, [0, 1, 4]), (38, [0, 1, 4, 16]), (50, [0, 1, 4, 16]),
                      (195, [0, 1, 4, 16, 64]), (770, [0, 1, 4, 16, 64, 256])]:
        G = Grupo((v,))
        A = tuple((x,) for x in marcas)
        assert es_b3(A, G.total)
        histograma = verificar_grupo(G, A)
        if v == 38:
            assert histograma[0] > 0
        defectos.update(histograma)
        print(f"Z/{v}Z, A={marcas}, frecuencias por defecto {dict(sorted(histograma.items()))}.")
    assert all(defectos[e] > 0 for e in (0, 1, 2, 3))

    N = 16
    casos = 0
    for k in range(1, N + 1):
        if comb(k + 2, 3) > 3 * N - 2:
            break
        for A in combinations(range(1, N + 1), k):
            if es_b3(A, sum):
                for q in range(1, N + 2):
                    verificar_intervalo(A, N, q)
                casos += 1
    print(f"[1,{N}]. {casos} conjuntos B_3 y {casos * (N + 1)} pares (A,q).")
    print("Todos los controles exactos han pasado.")


if __name__ == "__main__":
    main()
