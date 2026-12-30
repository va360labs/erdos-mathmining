"""Comprobaciones exactas e independientes de los §§1 y 3 de construccion.md.

Ejecutar con Python 3 sin -O y sin paquetes externos. Se prueban las fibras
afines, los puntos de la normalización, la cota de Hasse y el recuento finito
de colisiones por redondeo. Los controles no certifican los límites asintóticos
ni sustituyen la estimación de las sumas de caracteres.
"""

from collections import Counter, defaultdict
from itertools import combinations_with_replacement, permutations, product


def por_theta(vector, q, coef):
    """En la base 1, theta, theta^2 se cumple theta^3 = c0 + c1 theta + c2 theta^2."""
    a, b, c = vector
    c0, c1, c2 = coef
    return c*c0 % q, (a + c*c1) % q, (b + c*c2) % q


def datos(q, coef, signo, traslado):
    """El ciclo completo comprueba que las potencias recorren todos los no nulos."""
    m = q**3 - 1
    potencias = []
    v = (1, 0, 0)
    marcas = {}
    for i in range(m):
        potencias.append(v)
        if v[1:] == (1, 0):
            marcas[v[0]] = (signo*i + traslado) % m
        v = por_theta(v, q, coef)
    assert v == (1, 0, 0) and len(set(potencias)) == m
    assert (0, 0, 0) not in potencias and len(marcas) == q
    a = tuple(marcas.values())
    ternas = list(combinations_with_replacement(a, 3))
    assert len({sum(t) % m for t in ternas}) == len(ternas)
    diferencias = {(x-y) % m for x, y in permutations(a, 2)}
    escalares = {signo*i % m for i, v in enumerate(potencias) if v[1:] == (0, 0)}
    assert len(escalares) == q-1 and not diferencias & escalares
    assert len({d % (m//(q-1)) for d in diferencias}) == q*(q-1)
    return potencias, marcas, diferencias | escalares


def discriminante(s0, s1, t0, t1, q):
    """Coeficientes de (s0+s1 z)^2 - 4(t0+t1 z), de menor a mayor grado."""
    a = (s0*s0 - 4*t0) % q
    b = (2*s0*s1 - 4*t1) % q
    c = s1*s1 % q
    assert (b*b - 4*a*c) % q != 0
    return a, b, c


def curva(q, coef, lam, parejas, raices):
    """Intersecar los planos L(Z)=L(lambda Z)=1 y normalizar las fibras."""
    v = por_theta(lam, q, coef)
    w = por_theta(v, q, coef)
    # Z = theta^2 + s theta + t, W = w + s v + t lambda.
    # Los subíndices 0 y 1 indican el término fijo y la dirección de la recta.
    if lam[2]:
        inv = pow(lam[2], -1, q)
        s0, s1 = 0, 1
        t0, t1 = (1-w[2])*inv % q, -v[2]*inv % q
    else:
        assert v[2]
        t0, t1 = 0, 1
        s0, s1 = (1-w[2])*pow(v[2], -1, q) % q, 0
    r0, u0 = ((w[i]+s0*v[i]+t0*lam[i]) % q for i in (0, 1))
    r1, u1 = ((s1*v[i]+t1*lam[i]) % q for i in (0, 1))
    a, b, c = discriminante(s0, s1, t0, t1, q)
    d, e, f = discriminante(u0, u1, r0, r1, q)
    assert c or f
    assert any(v % q for v in (a*e-d*b, a*f-d*c, b*f-e*c))

    # En el infinito cada discriminante cuadrático tiene líder cuadrado.
    puntos = 4 if c and f else 2
    genero = 1
    cuadruplas = set()
    for z in range(q):
        delta = (a+b*z+c*z*z) % q
        gamma = (d+e*z+f*z*z) % q
        par1 = parejas.get(((s0+s1*z) % q, (t0+t1*z) % q), ())
        par2 = parejas.get(((u0+u1*z) % q, (r0+r1*z) % q), ())
        assert len(par1) == raices[delta] and len(par2) == raices[gamma]
        if delta == gamma == 0:
            # Sobre la raíz común simple, el cociente de las dos raíces
            # cuadradas tiene cuadrado Gamma'(z)/Delta'(z). Multiplicar por
            # Delta'(z)^2 no cambia el número de raíces racionales.
            puntos += raices[(b+2*c*z)*(e+2*f*z) % q]
            genero -= 1
        else:
            puntos += len(par1)*len(par2)
        if delta and gamma:
            cuadruplas.update(pos + neg for pos in par2 for neg in par1)
    assert genero in (0, 1) and (puntos-q-1)**2 <= 4*genero**2*q
    return cuadruplas, genero


def control_curvas(q, coef, signo, potencias, marcas, excluidas):
    m = q**3 - 1
    raices = Counter(i*i % q for i in range(q))
    parejas = defaultdict(list)
    for x, y in product(range(q), repeat=2):
        parejas[(x+y) % q, x*y % q].append((marcas[x], marcas[y]))
    # La enumeración directa no utiliza ni los planos ni los discriminantes.
    directas = defaultdict(set)
    for t in permutations(marcas.values(), 4):
        a, b, c, d = t
        directas[(a+b-c-d) % m].add(t)
    fibras = {}
    generos = Counter()
    for h in range(m):
        if h in excluidas:
            continue
        lam = potencias[signo*h % m]
        filas, g = curva(q, coef, lam, parejas, raices)
        assert filas == directas[h], (q, h)
        for columna in zip(*filas):
            assert max(Counter(columna).values()) <= 2
        fibras[h] = filas
        generos[g] += 1
    assert generos[0] == q*(q-1)  # Los cocientes cuadrados de dos marcas distintas.
    return fibras, generos


def control_redondeo(q, marcas, fibras, num, den, desplazamiento):
    """rho=num/den, gamma=desplazamiento/den. Solo aritmética entera."""
    m = q**3 - 1
    imagen = {}
    fase = {}
    for a in marcas:
        imagen[a], fase[a] = divmod(num*a + desplazamiento, den)
    por_suma = defaultdict(list)
    for t in product(marcas, repeat=3):
        por_suma[sum(t)].append(t)
    directas = set()
    borrados = Counter()
    for s, positivas in por_suma.items():
        for (a, b, e), (c, d, f) in product(positivas, por_suma.get(s-1, ())):
            if imagen[a]+imagen[b]+imagen[e] == imagen[c]+imagen[d]+imagen[f]:
                if (1-e+f) % m in fibras and len({a, b, c, d}) == 4:
                    directas.add((a, b, c, d, e, f))
                    borrados.update({a, b, c, d, e, f})
    assert max(borrados.values(), default=0) <= 36*q*q
    por_franjas = set()
    for e, f in product(marcas, repeat=2):
        for a, b, c, d in fibras.get((1-e+f) % m, ()):
            if 0 <= a+b+e-c-f-1 < m:
                if 0 <= fase[a]+fase[b]+fase[e]-fase[c]-fase[f]-num < den:
                    por_franjas.add((a, b, c, d, e, f))
    assert por_franjas == directas
    return len(directas)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O para activar las comprobaciones.")
    casos = [(3, (2, 0, 1)), (5, (2, 0, 1)), (7, (5, 1, 0)),
             (11, (2, 2, 0)), (13, (2, 0, 1)), (17, (3, 0, 2)), (19, (2, 10, 0))]
    totales = Counter()
    for q, coef in casos:
        m = q**3 - 1
        for signo, traslado in ((1, 0), (-1, m//3)):
            potencias, marcas, excluidas = datos(q, coef, signo, traslado)
            fibras, generos = control_curvas(q, coef, signo, potencias, marcas, excluidas)
            totales.update(generos)
            for parametros in ((199, 200, 0), (999, 1000, 611), (m-q, m, m//2)):
                totales["colisiones"] += control_redondeo(q, marcas.values(), fibras, *parametros)
                totales["redondeos"] += 1
    assert totales["colisiones"] > 0
    print("Curvas verificadas de géneros 0 y 1:", totales[0], totales[1])
    print("Redondeos:", totales["redondeos"])
    print("Colisiones ordenadas, contadas por dos vías:", totales["colisiones"])
