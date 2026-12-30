"""Comprobaciones finitas de las secciones 2 y 3 de canal.md.

Cada bit representa una arista o un par de entradas simétricas de una
matriz alternante sobre F_2. Estas pruebas no sustituyen el caso general.
"""

from itertools import combinations
from math import comb


def comprobar(condicion, *datos):
    if not condicion:
        raise ArithmeticError(*datos)


def aristas(orden):
    return {1 << i: par for i, par in enumerate(combinations(range(orden), 2))}


def bits(mascara):
    while mascara:
        bit = mascara & -mascara
        yield bit
        mascara ^= bit


def subconjuntos(mascara):
    actual = mascara
    while actual:
        yield actual
        actual = (actual - 1) & mascara
    yield 0


def es_emparejamiento(grafo, extremos):
    usados = set()
    for bit in bits(grafo):
        i, j = extremos[bit]
        if i in usados or j in usados:
            return False
        usados.update((i, j))
    return True


def semirrango(matriz, extremos, orden):
    """Calcula el rango por filas, independientemente de los pivotes de orden dos."""
    filas = [0] * orden
    for bit in bits(matriz):
        i, j = extremos[bit]
        filas[i] |= 1 << j
        filas[j] |= 1 << i
    base = {}
    for fila in filas:
        while fila:
            columna = fila.bit_length() - 1
            if columna not in base:
                base[columna] = fila
                break
            fila ^= base[columna]
    comprobar(len(base) % 2 == 0, "Rango impar", matriz)
    return len(base) // 2


def tablas_de_schur(extremos):
    """Anula las dos filas y columnas eliminadas y actualiza las demás entradas."""
    indice = {(i, j): bit for bit, (i, j) in extremos.items()}
    indice.update({(j, i): bit for bit, (i, j) in extremos.items()})
    disjuntas = {}
    reducidas = {}
    for pivote, (i, j) in extremos.items():
        disjuntas[pivote] = sum(bit for bit, par in extremos.items()
                                if i not in par and j not in par)
        reducidas[pivote] = {}
        for matriz in subconjuntos(sum(extremos) ^ pivote):
            resto = matriz & disjuntas[pivote]
            for bit in bits(disjuntas[pivote]):
                u, v = extremos[bit]
                cruzado = bool(matriz & indice[u, i]) and bool(matriz & indice[j, v])
                inverso = bool(matriz & indice[u, j]) and bool(matriz & indice[i, v])
                if cruzado != inverso:
                    resto ^= bit
            reducidas[pivote][matriz | pivote] = resto
    return disjuntas, reducidas


def recorrer(libres, originales, matriz, disjuntas, reducidas):
    mascara = 0
    pivotes = 0
    pendientes = libres
    while pendientes:
        bit = pendientes & -pendientes
        pendientes ^= bit
        if matriz & bit:
            # El pivote registra el valor actual. Las aristas descartadas
            # registran sus bits originales, aunque estos hayan cambiado.
            mascara |= bit | (originales & pendientes & ~disjuntas[bit])
            pendientes &= disjuntas[bit]
            matriz = reducidas[bit][matriz]
            pivotes += 1
    return mascara, pivotes, matriz


def comprobar_pivotes():
    orden = 5
    extremos = aristas(orden)
    todas = sum(extremos)
    disjuntas, reducidas = tablas_de_schur(extremos)
    rangos = [semirrango(g, extremos, orden) for g in range(todas + 1)]
    emparejamientos = {g for g in range(todas + 1) if es_emparejamiento(g, extremos)}
    familias = 0
    for libres in range(todas + 1):
        # Cada posición superior es un cero fijo, un uno fijo o un bit libre.
        # Los bits libres recorren todos los valores antes del primer pivote.
        externas = todas
        for bit in bits(libres):
            externas &= disjuntas[bit]
        asignaciones = set(subconjuntos(libres))
        tamanos = [g.bit_count() for g in asignaciones & emparejamientos]
        for fijas in subconjuntos(todas ^ libres):
            a0 = rangos[fijas & externas]
            inicial = fijas
            while inicial & externas:
                candidatos = inicial & externas
                pivote = candidatos & -candidatos
                inicial = reducidas[pivote][inicial]
            # Las eliminaciones externas solo suman constantes en las entradas libres.
            vistas = set()
            incrementos = []
            for originales in asignaciones:
                mascara, pivotes, resto = recorrer(
                    libres, originales, inicial ^ originales, disjuntas, reducidas)
                vistas.add(mascara)
                incremento = rangos[fijas | originales] - a0
                incrementos.append(incremento)
                comprobar(incremento == pivotes + rangos[resto],
                          "Identidad de rango", libres, fijas, originales)
                if mascara in emparejamientos:
                    comprobar(pivotes == mascara.bit_count(),
                              "Pivotes de un emparejamiento", libres, fijas, originales)
            comprobar(vistas == asignaciones, "Máscara no biyectiva", libres, fijas)
            for j in range(1, orden // 2 + 1):
                comprobar(sum(v >= j for v in incrementos) >= sum(t >= j for t in tamanos),
                          "Recuento por umbral", libres, fijas, j)
            familias += 1
    comprobar(familias == 3**len(extremos), "Familias omitidas")
    print(f"Pivotes y recuentos verificados en {familias} familias de orden {orden}.")


def componentes(grafo, extremos, orden):
    """Devuelve las longitudes de los caminos o None si hay otra componente."""
    vecinos = [set() for _ in range(orden)]
    for bit in bits(grafo):
        i, j = extremos[bit]
        vecinos[i].add(j)
        vecinos[j].add(i)
    if any(len(fila) > 2 for fila in vecinos):
        return None
    longitudes = []
    pendientes = set(range(orden))
    while pendientes:
        pila = [pendientes.pop()]
        vertices = 0
        grados = 0
        while pila:
            v = pila.pop()
            vertices += 1
            grados += len(vecinos[v])
            nuevos = vecinos[v] & pendientes
            pendientes -= nuevos
            pila.extend(nuevos)
        if grados != 2 * (vertices - 1):
            return None
        if vertices > 1:
            longitudes.append(vertices - 1)
    return longitudes


def comprobar_clasificacion():
    orden = 6
    extremos = aristas(orden)
    total = 1 << len(extremos)
    emparejamientos = [g for g in range(total) if es_emparejamiento(g, extremos)]
    polinomios = {(): (1,), (2,): (1, 2), (3,): (1, 3, 1), (2, 2): (1, 4, 4)}
    admitidos = 0
    for grafo in range(total):
        recuentos = [0] * (orden // 2 + 1)
        for candidato in emparejamientos:
            if candidato & grafo == candidato:
                recuentos[candidato.bit_count()] += 1
        supera_umbral = 25 * sum(recuentos) > 13 * 2**grafo.bit_count()
        caminos = componentes(grafo, extremos, orden)
        nucleo = None if caminos is None else tuple(sorted(t for t in caminos if t > 1))
        comprobar(supera_umbral == (nucleo in polinomios), "Clasificación", grafo)
        if supera_umbral:
            admitidos += 1
            c = caminos.count(1)
            for j, cantidad in enumerate(recuentos):
                previsto = sum(coef * comb(c, j - h) for h, coef in enumerate(polinomios[nucleo])
                               if h <= j)
                comprobar(cantidad == previsto, "Polinomio de emparejamientos", grafo, j)
    print(f"Clasificación y polinomios verificados en {total} grafos de {orden} vértices.")
    print(f"En {admitidos} grafos la probabilidad de emparejamiento supera 0,52.")


if __name__ == "__main__":
    comprobar_pivotes()
    comprobar_clasificacion()
