"""Comprobaciones finitas de los pasos algebraicos de rangos.md.

Ejecutar con Python 3.10 o posterior desde la carpeta de la nota con
python comprobar_rangos.py

Se enumeran los grafos simples etiquetados de seis vértices. La prueba de
las estimaciones probabilísticas y asintóticas queda en el manuscrito.
"""

from itertools import combinations


ORDEN = 6
VERTICES = (1 << ORDEN) - 1
AUXILIAR = 1 << ORDEN
ARISTAS = tuple(combinations(range(ORDEN), 2))
COMPLETO = (1 << len(ARISTAS)) - 1


def subconjuntos(mascara):
    """Enumera todas las submáscaras de una máscara, incluida la vacía."""
    actual = mascara
    while actual:
        yield actual
        actual = (actual - 1) & mascara
    yield 0


# Cada conjunto de coordenadas ocupa siete bits. El último es el auxiliar.
INDICES = [
    tuple(i for i in range(ORDEN + 1) if mascara & (1 << i))
    for mascara in range(2 * AUXILIAR)
]
SUBCONJUNTOS = [
    sorted(subconjuntos(mascara), key=int.bit_count)
    for mascara in range(2 * AUXILIAR)
]


def matriz_ampliada(grafo):
    """Representa cada fila de M(G) mediante una máscara de bits."""
    filas = [AUXILIAR] * ORDEN + [VERTICES]
    for indice, (i, j) in enumerate(ARISTAS):
        if grafo & (1 << indice):
            filas[i] |= 1 << j
            filas[j] |= 1 << i
    return filas


def rango_principal(filas, coordenadas):
    """Calcula el rango del bloque principal por eliminación sobre F_2."""
    pivotes = [0] * (ORDEN + 2)
    rango = 0
    for i in INDICES[coordenadas]:
        fila = filas[i] & coordenadas
        while fila:
            posicion = fila.bit_length()
            if pivotes[posicion]:
                fila ^= pivotes[posicion]
            else:
                pivotes[posicion] = fila
                rango += 1
                break
    return rango


def rangos_por_conjunto(filas):
    return [rango_principal(filas, conjunto | AUXILIAR)
            for conjunto in range(VERTICES + 1)]


def comprobar_libres(grafo, filas, rangos):
    """Para cada S, compara los rangos con todos los libres y sin ellos."""
    nucleo = [
        vector & VERTICES for vector in range(2 * AUXILIAR)
        if all((fila & vector).bit_count() % 2 == 0 for fila in filas)
    ]
    if len(nucleo) != 2 ** (ORDEN + 1 - rangos[VERTICES]):
        raise ArithmeticError(f"Dimensión del núcleo incorrecta en G={grafo}")

    grupos = comparaciones = 0
    for conjunto in range(1, VERTICES + 1):
        libres = 0
        for vector in nucleo:
            proyeccion = conjunto & vector
            if proyeccion.bit_count() == 1:
                libres |= proyeccion
        if not libres:
            continue
        grupos += 1
        exterior = VERTICES ^ conjunto
        # La monotonía del rango cubre todas las selecciones intermedias.
        for retenidos in SUBCONJUNTOS[conjunto ^ libres]:
            base = exterior | retenidos
            if rangos[base] != rangos[base | libres]:
                raise ArithmeticError(
                    f"El rango depende de los libres en G={grafo}, "
                    f"S={conjunto}, base={base}, libres={libres}"
                )
            comparaciones += 1
    return grupos, comparaciones


def emparejamiento(filas, base, i, j, rango):
    """Calcula y_j^t D^(-1) y_i en un bloque principal máximo de la base."""
    for bloque in SUBCONJUNTOS[base | AUXILIAR]:
        if bloque.bit_count() != rango or rango_principal(filas, bloque) != rango:
            continue
        # Resolvemos D x = y_i por enumeración directa.
        for vector in SUBCONJUNTOS[bloque]:
            if all((filas[t] & vector).bit_count() % 2 == ((filas[i] >> t) & 1)
                   for t in INDICES[bloque]):
                return (vector & filas[j]).bit_count() % 2
        raise ArithmeticError(f"Sistema sin solución en el bloque {bloque}")
    raise ArithmeticError(f"Falta un bloque principal de rango {rango} en {base}")


def comprobar_ampliaciones(grafo, filas, complemento, rangos, rangos_complemento):
    """Busca un P mínimo por fuerza bruta y verifica (6) con esa elección."""
    bases = parejas = 0
    for base in range(1, VERTICES + 1):
        restantes = VERTICES ^ base
        # Los candidatos están ordenados por tamaño. Añadir todos siempre sirve.
        elegidos = next(
            candidato for candidato in SUBCONJUNTOS[restantes]
            if rangos[base | candidato] == rangos[VERTICES]
            and rangos_complemento[base | candidato] == rangos_complemento[VERTICES]
        )
        cota = (rangos[VERTICES] - rangos[base]
                + rangos_complemento[VERTICES] - rangos_complemento[base])
        if elegidos.bit_count() > cota:
            raise ArithmeticError(f"No existe P admisible en G={grafo}, base={base}")
        bases += 1
        ampliada = base | elegidos
        for i, j in combinations(INDICES[restantes ^ elegidos], 2):
            primero = emparejamiento(filas, ampliada, i, j, rangos[VERTICES])
            segundo = emparejamiento(complemento, ampliada, i, j,
                                     rangos_complemento[VERTICES])
            if (primero ^ segundo) != 1:
                raise ArithmeticError(
                    f"Falla (6) en G={grafo}, base={base}, P={elegidos}, i={i}, j={j}"
                )
            parejas += 1
    return bases, parejas


def verificar():
    grupos = comparaciones = bases = parejas = 0
    # Un representante por pareja complementaria, sin la última arista.
    for grafo in range((COMPLETO + 1) // 2):
        opuesto = COMPLETO ^ grafo
        filas = matriz_ampliada(grafo)
        complemento = matriz_ampliada(opuesto)
        rangos = rangos_por_conjunto(filas)
        rangos_complemento = rangos_por_conjunto(complemento)
        for codigo, matriz, tabla in ((grafo, filas, rangos),
                                      (opuesto, complemento, rangos_complemento)):
            cantidad, pruebas = comprobar_libres(codigo, matriz, tabla)
            grupos += cantidad
            comparaciones += pruebas
        cantidad, pruebas = comprobar_ampliaciones(
            grafo, filas, complemento, rangos, rangos_complemento
        )
        bases += cantidad
        parejas += pruebas

    print(f"Se comprobaron {COMPLETO + 1} grafos etiquetados de seis vértices.")
    print(f"Se obtuvieron {grupos} conjuntos S con algún índice libre.")
    print(f"Se realizaron {comparaciones} comparaciones de rango al variar los libres.")
    print(f"Se comprobó la existencia de P en {bases} bases no vacías en total.")
    print(f"Se verificó (6) en {parejas} parejas con el P elegido.")


if __name__ == "__main__":
    verificar()
