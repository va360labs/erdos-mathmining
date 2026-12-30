"""Controles exactos para la construcción por producto en Erdős 161.

Ejecutar con python -B -X utf8 control_producto.py. Python 3.10+ estándar.
Se usa una partición con clases que difieren a lo sumo en uno. B(A) es
(1 + producto de signos en A)/2 y una corrección cambia B en una unidad.
Los ensayos de extensiones son locales, para un octaedro orientado cada vez.
La selección conjunta sin conflictos requiere aparte el argumento de carga.
"""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, perm, prod


def exigir(condicion, detalle):
    if not condicion:
        raise AssertionError(detalle)


def biparticion(n):
    return tuple(1 if i % 2 == 0 else -1 for i in range(n))


def paridad(signos, cara):
    return prod(signos[x] for x in cara)


def bit(signos, bloque):
    return (1 + paridad(signos, bloque)) // 2


def verificar_grados():
    """Cuenta incidencias y comprueba también una cota por el último vértice.

    Si d=q-i, cada extensión de la cara se cuenta d veces al reservar uno
    de sus vértices nuevos para el final. Tras fijar los otros q-1 vértices,
    la suma de signos disponibles tiene módulo a lo sumo 1+(q-1)=q.
    Así d*|2*grado-C| <= q*binom(n-i,d-1), con C=binom(n-i,d).
    """
    parametros = caras = 0
    for n in range(1, 16):
        signos = biparticion(n)
        exigir(abs(sum(signos)) <= 1, "Partición desequilibrada")
        for q in range(1, min(n, 6) + 1):
            parametros += 1
            cuenta = Counter()
            for a in combinations(range(n), q):
                if bit(signos, a):
                    for i in range(q):
                        cuenta.update(combinations(a, i))
            for i in range(q):
                d = q - i
                for cara in combinations(range(n), i):
                    doble_error = abs(2 * cuenta[cara] - comb(n-i, d))
                    exigir(doble_error <= 2 * q * n**(d-1), ("Error de grado", n, q, cara))
                    exigir(d * doble_error <= q * comb(n-i, d-1),
                           ("Último vértice", n, q, cara))
                    caras += 1

    # Sin equilibrio la cota puede fallar. n=12, q=2, i=1 y todos positivos.
    uniformes = (1,) * 12
    grado = sum(bit(uniformes, (0, x)) for x in range(1, 12))
    exigir(abs(2 * grado - 11) > 2 * 2, "Faltó detectar la partición constante")
    print(f"Producto inicial, {parametros} pares (n,q) y {caras} grados")


def octaedro(pares):
    """Vector de signo +1 en la transversal que toma los primeros extremos."""
    vertices = {v for par in pares for v in par}
    exigir(len(vertices) == 2 * len(pares), "Los pares deben ser disjuntos")
    return {tuple(sorted(par[i] for par, i in zip(pares, bits))): (-1)**sum(bits)
            for bits in product((0, 1), repeat=len(pares))}


def sustituir(signos, patron, invertir):
    """Devuelve los pares originales y sus términos tras insertar auxiliares.

    Cada pareja de signos iguales usa un auxiliar de signo contrario, distinto
    de todos los extremos y de todos los demás auxiliares del octaedro.
    """
    disponibles = {s: [x for x, valor in enumerate(signos) if valor == s] for s in (-1, 1)}
    pares = tuple((disponibles[a].pop(), disponibles[b].pop()) for a, b in patron)
    opciones = []
    auxiliares = []
    for a, b in pares:
        if signos[a] != signos[b]:
            opciones.append(((a, b),))
        else:
            x = disponibles[-signos[a]].pop(0 if invertir else -1)
            auxiliares.append(x)
            opciones.append(((a, x), (x, b)))
    ocupados = {v for par in pares for v in par} | set(auxiliares)
    exigir(len(ocupados) == 2 * len(pares) + len(auxiliares), "Auxiliar repetido")
    return pares, auxiliares, tuple(product(*opciones)), ocupados


def admisible(signos, vector, orientacion, z):
    return all(bit(signos, e + z) + orientacion * signo in (0, 1)
               for e, signo in vector.items())


def sustituciones():
    """Patrones por multiconjuntos de pares ordenados de signos, con r<q.

    Tomamos n=4q+1. Los extremos y los auxiliares juntos ocupan a lo sumo
    2r vértices de cada clase, dejando al menos 2(q-r) de cada signo.
    Se reservan todos ellos, incluso los ausentes del término que se corrige.
    """
    patrones = tuple(product((-1, 1), repeat=2))
    casos = piezas = orientaciones = multiples = 0
    for q in range(1, 7):
        signos = biparticion(4*q + 1)
        for r in range(q):
            d = q - r
            for patron in combinations_with_replacement(patrones, r):
                hay_iguales = any(a == b for a, b in patron)
                for invertir in ((False, True) if hay_iguales else (False,)):
                    pares, aux, terminos, ocupados = sustituir(signos, patron, invertir)
                    exigir(len(terminos) == 2**len(aux), "Expansión incompleta")
                    original = octaedro(pares)
                    suma = Counter()
                    positivos = [i for i, s in enumerate(signos) if i not in ocupados and s == 1]
                    negativos = [i for i, s in enumerate(signos) if i not in ocupados and s == -1]
                    exigir(min(len(positivos), len(negativos)) >= 2*d, "Reserva insuficiente")
                    # Dos extensiones del tamaño exacto y de paridades opuestas.
                    muestras = {1: tuple(positivos[:d]), -1: tuple(positivos[:d-1] + negativos[:1])}
                    if aux:
                        exigir(not any(admisible(signos, original, 1, z) for z in muestras.values()),
                               "Un par sin separar debe impedir la corrección por producto")
                    for termino in terminos:
                        exigir(all(signos[a] == -signos[b] for a, b in termino), "Par no separado")
                        vector = octaedro(termino)
                        suma.update(vector)
                        referencia = paridad(signos, (a for a, _ in termino))
                        for sentido in (1, -1):
                            # Se exige producto total -1 en las entradas que suben
                            # y +1 en las que bajan. Basta mirar la primera transversal.
                            requerido = -sentido * referencia
                            exigir(admisible(signos, vector, sentido, muestras[requerido]),
                                   "No funciona la extensión de paridad prescrita")
                            exigir(not admisible(signos, vector, sentido, muestras[-requerido]),
                                   "Se aceptó una paridad incorrecta")
                            orientaciones += 1
                        piezas += 1
                    # Counter.update conserva contribuciones negativas y cancelaciones.
                    exigir({e: v for e, v in suma.items() if v} == original,
                           ("Falló (a-b)=(a-x)+(x-b)", patron))
                    multiples += len(aux) >= 2
                    casos += 1
    exigir(multiples > 0, "Faltan sustituciones simultáneas")
    print(f"Sustituciones, {casos} expansiones, {multiples} con varios auxiliares, "
          f"{piezas} términos y {orientaciones} orientaciones")


def promedio(n, r, j):
    """Suma sin dividir los octaedros anclados en e, con peso j[e].

    Para cada e ordenado se recorre toda inyección de sus r vértices en
    el complemento. Se conservan por separado carga y coeficiente firmado.
    """
    suma, carga = Counter(), Counter()
    inyecciones = 0
    for e, valor in j.items():
        libres = tuple(i for i in range(n) if i not in e)
        for imagen in permutations(libres, r):
            vector = octaedro(tuple(zip(e, imagen)))
            for f, signo in vector.items():
                suma[f] += valor * signo
                carga[f] += abs(valor)
            inyecciones += 1
    return suma, carga, inyecciones


def promedios_fraccionarios():
    """Para n>=2r y J nulo se contrasta la identidad en todas las r-caras.

    El promedio sobre inyecciones, sumado con pesos J(e), se multiplica por
    (n-2r+1)/(n-r+1). Se comparan numeradores enteros con denominador común.
    """
    casos = inyecciones = caras = 0
    for r in range(1, 6):
        for n in range(2*r, 2*r + (4 if r <= 4 else 2)):
            j = octaedro(tuple((i, r+i) for i in range(r)))
            for cara in combinations(range(n), r-1):
                exigir(sum(v for e, v in j.items() if set(cara).issubset(e)) == 0,
                       "El vector no es nulo")
            suma, carga, usados = promedio(n, r, j)
            denominador = perm(n-r, r)
            exigir(usados == len(j) * denominador, "Faltan inyecciones")
            for f in combinations(range(n), r):
                exigir((n-2*r+1) * suma[f] == (n-r+1) * denominador * j.get(f, 0),
                       ("Promedio fraccionario", n, r, f))
                exigir(carga[f] <= 2**r * denominador, ("Carga media", n, r, f))
                caras += 1
            inyecciones += usados
            casos += 1
    # Si J solo toma valor 1 en una cara de orden uno, su suma no es cero.
    # El promedio crea entradas fuera del soporte y no reconstruye J.
    suma, _, _ = promedio(4, 1, {(0,): 1})
    exigir(suma[1,] != 0, "Faltó detectar un vector no nulo")
    print(f"Promedio fraccionario, {casos} vectores nulos, {inyecciones} inyecciones "
          f"y {caras} caras")


if __name__ == "__main__":
    verificar_grados()
    sustituciones()
    promedios_fraccionarios()
    print("Todos los controles finitos superados.")
