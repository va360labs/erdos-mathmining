"""Controles finitos independientes para Erdős 661. Python 3.10+, sin paquetes.

Ejecutar con python -B -X utf8 verificar.py. No se leen ni escriben datos.
Las comprobaciones usan enteros o fracciones exactas y siguen activas con -O.
"""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import comb, gcd, lcm, prod


def exigir(condicion, detalle):
    if not condicion:
        raise AssertionError(detalle)


@lru_cache(maxsize=200_000)
def factores_separados(t):
    """Pares (p, v_p) para los divisores primos de t congruentes con 1 módulo 4."""
    if t <= 0:
        raise ValueError("La norma debe ser positiva")
    factores = []
    p = 2
    while p * p <= t:
        if t % p == 0:
            exponente = 0
            while t % p == 0:
                t //= p
                exponente += 1
            if p % 4 == 1:
                factores.append((p, exponente))
        p = 3 if p == 2 else p + 2
    if t > 1 and t % 4 == 1:
        factores.append((t, 1))
    return tuple(factores)


def cota(t, d):
    return 4 * prod(a + 1 for p, a in factores_separados(t) if d % p != 0)


def histograma(s1, s2, d, m):
    """Normas enteras, incluidas las nulas, para todos los puntos de la cuadrícula."""
    ux = [(s1 - d * x) ** 2 for x in range(m)]
    uy = [(s2 - d * y) ** 2 for y in range(m)]
    return Counter(a + b for a, b in product(ux, uy))


def comprobar_centro(s1, s2, d, m, registro):
    exigir(d > 0 and gcd(s1, s2, d) == 1, ("Centro sin reducir", s1, s2, d))
    h = histograma(s1, s2, d, m)
    exigir(sum(h.values()) == m * m, "Faltan puntos")
    ceros = h.pop(0, 0)
    interior = d == 1 and 0 <= s1 < m and 0 <= s2 < m
    exigir(ceros == int(interior), "Tratamiento incorrecto del centro")
    registro["centros"] += 1
    registro["positivas"] += m * m - ceros
    registro["nulas"] += ceros
    registro["radios"] += len(h)
    for t, multiplicidad in h.items():
        limite = cota(t, d)
        exigir(multiplicidad <= limite, (s1, s2, d, m, t, multiplicidad, limite))
        if multiplicidad == limite:
            registro["igualdades"] += 1
        if gcd(d, t) > 1:
            for p, a in factores_separados(t):
                if d % p == 0:
                    registro["excluidos"] += 1
                    registro["exponente"] = max(registro["exponente"], a)


def transformar(x, y, movimiento):
    """Rotación de coseno a/c y seno b/c tras una reflexión opcional, más (u/e,v/e)."""
    a, b, c, signo, u, v, e = movimiento
    exigir(a * a + b * b == c * c and signo in (-1, 1), "Movimiento inválido")
    y *= signo
    tx = Fraction(a * x - b * y, c) + Fraction(u, e)
    ty = Fraction(b * x + a * y, c) + Fraction(v, e)
    d = lcm(tx.denominator, ty.denominator)
    s1, s2 = int(d * tx), int(d * ty)
    exigir(Fraction(s1, d) == tx and Fraction(s2, d) == ty, "Falló la reducción")
    return s1, s2, d


def multiplicidades():
    registro = Counter()
    # Todos los residuos primitivos en esos denominadores, con parte entera centrada.
    for m in (1, 4, 9, 17):
        for d in (1, 2, 3, 5, 6, 10, 13, 17, 25):
            for u, v in product(range(d), repeat=2):
                if gcd(u, v, d) == 1:
                    comprobar_centro(d * (m // 2) + u, d * (m // 2) + v, d, m, registro)

    # Se recorren TODOS los puntos de origen y destino, también si la imagen sale
    # de la cuadrícula. Los denominadores esperados fuerzan cancelaciones parciales.
    movimientos = (
        ((3, 4, 5, 1, 1, -1, 6), {6, 30}),
        ((16, 63, 65, 1, 1, 8, 65), {1, 5, 13, 65}),
        ((16, 63, 65, -1, 1, 3, 10), {2, 10, 26, 130}),
    )
    for movimiento, esperados in movimientos:
        denominadores = set()
        x0, y0, d0 = transformar(0, 0, movimiento)
        for m in (2, 5, 8, 13):
            for x, y in product(range(m), repeat=2):
                s1, s2, d = transformar(x, y, movimiento)
                denominadores.add(d)
                norma = (s1 * d0 - x0 * d) ** 2 + (s2 * d0 - y0 * d) ** 2
                exigir(norma == (x * x + y * y) * (d * d0) ** 2, "Distorsión")
                comprobar_centro(s1, s2, d, m, registro)
        exigir(denominadores == esperados, (movimiento, denominadores))
        print(f"Movimiento {movimiento}, denominadores reducidos {sorted(denominadores)}")

    exigir(registro["exponente"] >= 3, "Faltan potencias de primos excluidos")
    exigir(registro["nulas"] > 0 and registro["igualdades"] > 0, "Faltan bordes")
    # El mismo centro (2,2) escrito de dos maneras. El denominador no reducido
    # excluiría indebidamente el factor 5 y produciría una cota falsa.
    exigir(histograma(2, 2, 1, 5)[5] == cota(5, 1) == 8, "Falla el caso de igualdad")
    exigir(histograma(10, 10, 5, 5)[125] == 8 > cota(125, 5) == 4, "Falso control")
    print(f"Casos de centro y tamaño de cuadrícula {registro['centros']}, "
          f"normas positivas {registro['positivas']}, nulas {registro['nulas']}")
    print(f"Pares centro-radio {registro['radios']}, igualdades {registro['igualdades']}, "
          f"factores excluidos {registro['excluidos']}, exponente máximo {registro['exponente']}")


def contar_residuos(q):
    # Cada pareja ordenada (x,y) contribuye al producto de frecuencias de su
    # cuadrado y el residuo opuesto. No se usan raíces de -1 ni la fórmula prevista.
    frecuencias = Counter(x * x % q for x in range(q))
    return sum(c * frecuencias[-r % q] for r, c in frecuencias.items())


def densidades():
    for p in (5, 13, 17):
        for a in range(1, 4):
            q = p ** a
            cantidad = contar_residuos(q)
            if q <= 300:
                directo = sum((x*x + y*y) % q == 0 for x, y in product(range(q), repeat=2))
                exigir(cantidad == directo, (p, a, "Desacuerdo en la enumeración"))
            densidad = Fraction(cantidad, q * q)
            prevista = (a + 1 - Fraction(a, p)) / q
            exigir(densidad == prevista, (p, a, cantidad, prevista))
            print(f"Módulo {p}^{a}, {cantidad} de {q*q} parejas, densidad {densidad}")

    # Para p=3 la fórmula anterior daría cinco soluciones, pero solo existe (0,0).
    exigir(contar_residuos(3) == 1 < 2 * 3 - 1, "Falla el ejemplo de primo inerte")
    # Para d divisible por p la aplicación que asigna s-db a b no es biyectiva módulo p.
    h = histograma(1, 2, 5, 5)
    exigir(sum(n for t, n in h.items() if t % 5 == 0) == 25 > contar_residuos(5), "Falla el caso p | d")


def raices(p):
    soluciones = tuple(i for i in range(p) if (i * i + 1) % p == 0)
    exigir(len(soluciones) == 2, ("Raíces de -1", p, soluciones))
    return soluciones


def masas_bernoulli(probabilidades):
    """Convolución de leyes sobre {0,1}, sin redondeo."""
    masas = [Fraction(1)]
    for prob in probabilidades:
        siguientes = [Fraction(0)] * (len(masas) + 1)
        for k, masa in enumerate(masas):
            siguientes[k] += (1 - prob) * masa
            siguientes[k + 1] += prob * masa
        masas = siguientes
    return masas


def inclinacion(primos, originales):
    """Inclina las masas ya calculadas y contrástalas con otro producto."""
    exigir(sum(originales) == 1, "Masa inicial incorrecta")
    ponderadas = [masa * (1 << k) for k, masa in enumerate(originales)]
    normalizador = sum(ponderadas)
    exigir(normalizador == prod(Fraction(p + 1, p) for p in primos), "Normalización")
    inclinadas = [masa / normalizador for masa in ponderadas]
    objetivo = masas_bernoulli(Fraction(2, p + 1) for p in primos)
    exigir(inclinadas == objetivo, ("Inclinación", primos))
    if primos:
        exigir(inclinadas != masas_bernoulli(Fraction(2, p) for p in primos),
               "Control negativo de las probabilidades inclinadas")
    return inclinadas


def criba_local():
    # El defecto es una sola recta, no la unión de las dos rectas de norma nula.
    for p in (5, 13, 17, 29, 37):
        for i in raices(p):
            puntos = [(a, b) for a, b in product(range(p), repeat=2)
                      if (a + i * b) % p == 0]
            exigir(len(puntos) == p, ("Masa de la recta", p, i))
            exigir(all((a*a + b*b) % p == 0 for a, b in puntos), "Norma inesperada")
            exigir(len(puntos) < contar_residuos(p), "La criba quitó ambas rectas")

    # Todas las parejas módulo el producto, tras una aplicación afín invertible.
    primos = (5, 13, 17)
    q = prod(primos)
    i, j, k = (raices(p)[0] for p in primos)
    patrones = Counter()
    for x, y in product(range(q), repeat=2):
        a, b = 7 - 6 * x, -3 - 6 * y
        mascara = ((a + i*b) % 5 == 0) + 2 * ((a + j*b) % 13 == 0) + 4 * ((a + k*b) % 17 == 0)
        patrones[mascara] += 1
    totales = [0] * 4
    for mascara in range(8):
        esperado = q * prod(1 if (mascara >> r) & 1 else p - 1
                           for r, p in enumerate(primos))
        exigir(patrones[mascara] == esperado, ("Distribución simultánea", mascara))
        totales[mascara.bit_count()] += patrones[mascara]
    ley = [Fraction(total, q*q) for total in totales]
    exigir(ley == masas_bernoulli(Fraction(1, p) for p in primos), "Ley inicial")
    inclinadas = inclinacion(primos, ley)
    print(f"Criba local, 10 rectas y {q*q} parejas en ocho patrones, frecuencias {totales}")
    print("Masas inclinadas exactas para 5, 13 y 17", *(str(x) for x in inclinadas))

    # Enumeración independiente de todos los resultados en doce Bernoulli.
    lista = (5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101)
    for n in (0, 1, 4, 8, 12):
        primos = lista[:n]
        pesos = [0] * (n + 1)
        for sucesos in product((0, 1), repeat=n):
            pesos[sum(sucesos)] += prod(1 if x else p - 1 for p, x in zip(primos, sucesos))
        inclinacion(primos, [Fraction(valor, prod(primos)) for valor in pesos])
    print("Inclinación contrastada en otros cinco productos, incluido el vacío")


def coste_filtrado(t, d, w, y):
    """Costes de los tres tramos. En el central p | d se trata por primitividad."""
    coste = 4
    for p, a in factores_separados(t):
        if p <= w:
            if d % p:
                coste *= a + 1
        elif p <= y:
            # Una orientación fija sobrevive, o la orienta ya el denominador.
            continue
        else:
            coste *= a + 1
    return coste


def radios_filtrados():
    # Ejemplo finito de los tres tramos. W e Y son cortes de prueba.
    w, y = 5, 17
    primos = (13, 17)
    exigir(tuple(t for t in range(w + 1, y + 1) if factores_separados(t) == ((t, 1),))
           == primos, "Falta un primo de la criba")
    centros = ((180, 180, 1, 361), (26, 27, 5, 19), (92, 96, 13, 15), (9, -4, 2, 22))
    casos = tiradas = vivos = radios = igualdades = 0
    for s1, s2, d, m in centros:
        exigir(gcd(s1, s2, d) == 1, "Fracción no reducida")
        activos = tuple(p for p in primos if d % p)
        originales = histograma(s1, s2, d, m)
        originales.pop(0, None)
        union = set()
        for seleccion in product(*(raices(p) for p in activos)):
            # La elección se fija ANTES del recorrido de puntos y de radios.
            filtros = tuple(zip(activos, seleccion))
            filtrados = Counter()
            for bx, by in product(range(m), repeat=2):
                a, b = s1 - d * bx, s2 - d * by
                t = a*a + b*b
                if t and all((a + i*b) % p for p, i in filtros):
                    filtrados[t] += 1
                    if d == 1 and t == 13:
                        union.add((bx, by))
            for t, multiplicidad in filtrados.items():
                limite = coste_filtrado(t, d, w, y)
                exigir(multiplicidad <= limite, (s1, s2, d, t, filtros, multiplicidad, limite))
                igualdades += multiplicidad == limite
            casos += 1
            tiradas += sum(originales.values())
            vivos += sum(filtrados.values())
            radios += len(filtrados)
            if d == 1:
                # Una norma con un factor pequeño, dos cribados y uno grande.
                t = 5 * 13 * 17 * 29
                exigir(originales[t] == 64 and filtrados[t] == coste_filtrado(t, d, w, y) == 16,
                       "Desglose de los tres tramos")
                exigir(originales[13**2] == 12 and filtrados[13**2] == 4, "Potencia cribada")
                exigir(filtrados[13] == 4, "Orientación única")
            if d == 13:
                # Para este centro una recta módulo 13 eliminaría todos los puntos.
                exigir((s1 + 5*s2) % 13 == 0 and 13 not in activos and filtrados,
                       "Tratamiento de un primo del denominador")
        if d == 1:
            exigir(len(union) == 8 > coste_filtrado(13, d, w, y), "Control de raíz variable")
    print(f"Criba de radios, {casos} elecciones de centro y raíces, {vivos} de {tiradas} "
          f"normas positivas retenidas, {radios} radios con su elección, {igualdades} igualdades")


def bloque(dobles, orden):
    """Devuelve U_j, L_j y el producto exacto, todos escalados por 2^longitud."""
    # dobles contiene 2*t_p. El polinomio es el producto de (2-2*t_p*z).
    coef = [1]
    for doble in dobles:
        siguiente = [0] * (len(coef) + 1)
        for i, valor in enumerate(coef):
            siguiente[i] += 2 * valor
            siguiente[i + 1] -= doble * valor
        coef = siguiente
    u = sum(coef[:orden + 1])
    l = sum(coef[:orden + 2])
    exacto = prod(2 - doble for doble in dobles)
    exigir(l <= exacto <= u and sum(coef) == exacto, (dobles, orden, l, exacto, u))
    binario = 1 not in dobles
    if binario:
        # Comprobación distinta para defectos indicadores de rectas gaussianas.
        r = dobles.count(2)
        escala = 1 << len(dobles)
        suma = sum((-1)**k * comb(r, k) for k in range(orden + 1))
        exigir((u, u - l) == (escala * suma, escala * comb(r, orden + 1)),
               "Truncamiento binario")
    return u, l, exacto, binario


def bonferroni():
    # Por simetría basta un representante por multiconjunto de cada longitud.
    # Se incluyen truncamientos completos, U_j = 0 y L_j < 0. No hay divisiones.
    for m in (0, 1, 2):
        opciones = [
            [bloque(fila, 2 * (m + j))
             for fila in combinations_with_replacement((0, 1, 2), longitud)]
            for j, longitud in enumerate((5, 6, 7))
        ]
        casos = estrictos = inferiores_negativos = ingenuos_fallidos = 0
        binarios = fallos_binarios = 0
        for datos in product(*opciones):
            us, ls, exactos, indicadores = zip(*datos)
            superior = prod(us)
            inferior = superior - sum((u - l) * prod(us[:j] + us[j+1:])
                                      for j, (u, l) in enumerate(zip(us, ls)))
            exacto = prod(exactos)
            exigir(inferior <= exacto <= superior, (m, datos, inferior, exacto, superior))
            casos += 1
            estrictos += inferior < exacto < superior
            inferiores_negativos += inferior < 0
            fallo = prod(ls) > exacto
            ingenuos_fallidos += fallo
            binarios += all(indicadores)
            fallos_binarios += all(indicadores) and fallo
        exigir(casos == 21168, "Número de multiconjuntos inesperado")
        exigir(binarios == 336, "Faltan patrones binarios")
        if m < 2:
            exigir(fallos_binarios > 0, "Falta el contraejemplo binario")
            exigir(min(estrictos, inferiores_negativos, ingenuos_fallidos) > 0, "Faltan controles")
        print(f"Bonferroni m={m}, {casos} casos, {estrictos} estrictos por ambos lados, "
              f"{inferiores_negativos} cotas inferiores negativas, "
              f"{ingenuos_fallidos} fallos al multiplicar directamente las cotas inferiores, "
              f"de ellos {fallos_binarios} entre {binarios} patrones binarios")


if __name__ == "__main__":
    multiplicidades()
    densidades()
    criba_local()
    radios_filtrados()
    bonferroni()
    print("Todos los controles finitos superados.")
