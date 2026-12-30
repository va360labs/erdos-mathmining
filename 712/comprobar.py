"""Pruebas exactas de las dos notas de Erdős 712. Python 3.10, sin paquetes."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial, isqrt, lcm, perm


def exigir(condicion, datos):
    if not condicion:
        raise ArithmeticError(datos)


def coeficientes(r):
    a = F(r*r//4, r*(r-1)*(r-2))
    b = F(4, r-1) + F(14, r)
    return a, b


def cota(r):
    a, b = coeficientes(r)
    return F(1, r) + F(r-1, r**5)/(a+b/r)


def caras():
    casos = 0
    for r in range(3, 257):
        a, b = coeficientes(r)
        p = cota(r)
        exigir(F(1, r) < p < F(1, 2), r)
        exigir((r*p-1)*(a+b*p) <= p**3*(1-p), r)
        for m in range(r+2):
            x = max(0, (m-1)*(r+1-m))
            w = F(perm(m, 2)*(r+1-m), perm(r+1, 3))
            w00 = F(perm(m, 2)*perm(r+1-m, 2), perm(r+1, 4))
            exigir(w <= F(x, (r+1)*(r-1)), (r, m, w))
            exigir(w00 <= a*F(x, r+1), (r, m, w00))
            casos += 1
    return casos


def cubierta(n, r, semilla):
    # Familia minimal por borrados para un orden explícito de examen.
    familia = set(combinations(range(n), r))
    for arista in sorted(tuple(familia), key=lambda a: (
            (sum((x+1)**(i+2) for i, x in enumerate(a))*semilla) % 103, a)):
        familia.remove(arista)
        for v in set(range(n))-set(arista):
            puntos = sorted((*arista, v))
            if not any(t in familia for t in combinations(puntos, r)):
                familia.add(arista)
                break
    exigir(all(any(t in familia for t in combinations(u, r))
               for u in combinations(range(n), r+1)), (n, r))
    return familia


def contraccion(n, r, semilla):
    # Con reemplazo. Se conserva la probabilidad de M=0 en el momento.
    # Se usa el p de esta muestra finita como techo de las filas.
    v = range(n)
    familia = cubierta(n, r, semilla)
    p = F(len(familia)*factorial(r), n**r)
    escala = n**r*lcm(*range(1, n+1))
    sumas = Counter()
    for base in combinations(v, r-3):
        def arista(a, b, x):
            return int(tuple(sorted((*base, a, b, x))) in familia)

        grado = {(a, x): sum(arista(a, c, x) for c in v) for a, x in product(v, repeat=2)}
        peso = {}
        for ax, d in grado.items():
            w = min(F(1), n*p/d) if d else F(1)
            exigir((escala*w).denominator == 1, (ax, w))
            peso[ax] = int(escala*w)
        sumas["d2"] += sum(d*d for d in grado.values())
        sumas["d1"] += sum(grado.values())
        k = [[[arista(a, c, x)*peso[a, x]*peso[c, x] for c in v]
              for a in v] for x in v]
        for x in v:
            for a in v:
                exigir(sum(k[x][a]) <= p*escala**2*n, (base, a, x))
                sumas["g"] += sum(k[x][a])
        # Forma directa de Z y de su cuadrado, sin separar por clases.
        for a, c, b, e in product(v, repeat=4):
            z = sum(k[x][a][c]*k[x][b][e]*(1-arista(a, b, x)) for x in v)
            sumas["z"] += z
            sumas["z2"] += z*z
        # Independientemente, se clasifican las parejas de testigos.
        for x, y in product(v, repeat=2):
            h = [arista(a, x, y) for a in v]
            u = Counter()
            for a, c in product(v, repeat=2):
                u[h[a], h[c]] += k[x][a][c]*k[y][a][c]
            exigir(u[0, 1] == u[1, 0], u)
            bajo = u[0, 0]+u[0, 1]
            alto = u[1, 0]+u[1, 1]
            exigir(bajo <= p*escala**4*(n-sum(h))*n, (base, x, y))
            exigir(alto <= p*escala**4*sum(h)*n, (base, x, y))
            sumas["u"] += u[0, 0]
            sumas["R"] += bajo
            sumas["R2"] += bajo*bajo
            sumas["RP"] += bajo*alto
            sumas["dR"] += sum(h)*bajo

    # Las bases con repeticiones dan cero en estas sumas.
    def media(nombre, letras, pesos=0):
        return F(factorial(r-3)*sumas[nombre], n**(r-3+letras)*escala**pesos)

    exigir(media("d1", 3) == p, r)
    var = media("d2", 4)-p*p
    hist = Counter()
    for y in product(v, repeat=r+1):
        m = sum(tuple(sorted(y[:i]+y[i+1:])) in familia for i in range(r+1))
        hist[m] += 1
    def momento(fun):
        return F(sum(fun(m)*cuenta for m, cuenta in hist.items()), n**(r+1))
    exigir(momento(lambda m: (m-1)*(r+1-m))/(r+1) ==
           (1-p)*(r*p-1)-r*var, (r, "momento"))
    w = momento(lambda m: perm(m, 2)*(r+1-m))/perm(r+1, 3)
    w00 = momento(lambda m: perm(m, 2)*perm(r+1-m, 2))/perm(r+1, 4)
    z, z2, g = media("z", 5, 4), media("z2", 6, 8), media("g", 3, 2)
    R, R2 = media("R", 4, 4), media("R2", 6, 8)
    RP, dR, u = media("RP", 6, 8), media("dR", 5, 4), media("u", 4, 4)
    exigir((p-g)**2 <= var and z >= g*g-p**3 and z*z <= z2, (r, "pesos"))
    exigir(R <= w and u <= w00, (r, "caras"))
    exigir(z2 <= R2+2*RP+p*p*w, (r, "dos testigos"))
    exigir(R2 <= p*u+p*dR and RP <= p*dR, (r, "filas"))
    exigir((dR-p*R)**2 <= var*R2, (r, "covarianza"))
    exigir(max(F(0), z2-p*w00-4*p*p*w)**2 <= 9*p*p*var*R2, (r, "ecuación 8"))
    return len(familia), p, z2


def excepciones():
    # 0,1 y 2,3 son los dos altos. Hasta tres unidades de coste
    # alcanzan como máximo seis vértices externos.
    vertices = range(10)
    pares = list(combinations(vertices, 2))
    altos = {(0, 1), (2, 3)}
    ternas = list(combinations(range(4), 3))
    pares_config = []
    for q in range(4):
        for unidades in combinations_with_replacement(pares, q):
            b = Counter(unidades)
            if all(sum(b[e] for e in pares if i in e) % 2 == 0 for i in vertices):
                pares_config.append(b)
    posibles = Counter()
    for bits in product(range(2), repeat=4):
        grados = {e: sum(bit for t, bit in zip(ternas, bits) if set(e) <= set(t))
                  for e in combinations(range(4), 2)}
        for b in pares_config:
            if any(b[e] < (2-g if e in altos else g-1) for e, g in grados.items()):
                continue
            con_faltas = [e for e in altos if b[e]]
            exigir(len(con_faltas) == 1, (bits, b))
            uv = con_faltas[0]
            ab = next(iter(altos-{uv}))
            exigir(b[uv] == 2-grados[uv] and grados[ab] == 2, (bits, b))
            for a in ab:
                t = tuple(sorted((*uv, a)))
                if not bits[ternas.index(t)]:
                    for v in uv:
                        e = tuple(sorted((v, a)))
                        exigir(b[e] == 0 and grados[e] == 1, (bits, b, e))
            posibles[sum(b.values())] += 1
    exigir(posibles == {2: 2, 3: 4}, posibles)
    return len(pares_config), dict(sorted(posibles.items()))


def steiner(k):
    # Las rectas afines en F_3^k dan las ternas del grupo exterior.
    puntos = list(product(range(3), repeat=k))
    indice = {p: i+4 for i, p in enumerate(puntos)}
    r = len(puntos)+1
    ternas = set()
    for a, b in combinations(puntos, 2):
        c = tuple((-x-y) % 3 for x, y in zip(a, b))
        ternas.add(tuple(sorted((indice[a], indice[b], indice[c]))))
    for par in [(0, 1), (2, 3)]:
        for i in range(r+3):
            if i not in par:
                ternas.add(tuple(sorted((*par, i))))
    salida = []
    for a in (2, 3):
        ternas.remove((0, 1, a))
        grados = Counter(e for t in ternas for e in combinations(t, 2))
        exigir(len(grados) == comb(r+3, 2), r)
        defectos = {e: min(g-1, r+1-g) for e, g in grados.items()}
        altos = {e for e, g in grados.items() if g-1 >= r-isqrt(r)}
        exigir(altos == {(0, 1), (2, 3)}, (r, altos))
        exigir(grados[1, 2] == 1 and grados[2, 3] == r+1, r)
        salida.append(sum(defectos.values()))
    exigir(salida == [3, 2], (r, salida))
    return r, salida


if __name__ == "__main__":
    print("Pares (r,M)", caras())
    for caso in [(6, 3, 1), (7, 4, 17), (7, 5, 41)]:
        print("Cubierta, aristas, p y segundo momento de Z", caso, *contraccion(*caso))
    print("Multigrafos pares y excepciones por coste", excepciones())
    for k in (2, 3, 4):
        print("Ejemplos locales, r y costes", *steiner(k))
    for r in (12, 24, 50, 100, 200, 1000):
        p = cota(r)
        print("r, cota racional, mejora escalada", r, p, float((p-F(1, r))*r**3))
