"""Controles separados para el cálculo de subretículos del problema 1183(i)."""
from functools import lru_cache
from itertools import combinations_with_replacement
from sys import argv
from pathlib import Path


def exigir(condicion):
    if not condicion:
        raise AssertionError("Ha fallado un control")


@lru_cache(maxsize=300_000)
def receta(rangos):
    """Usa tuplas de enteros y guarda cómo generar una familia concreta."""
    if len(rangos) <= 1:
        return len(rangos), "base", 0
    minimo = rangos[0]
    if minimo:
        normalizada = tuple(x - minimo for x in rangos)
        return receta(normalizada)[0], "subir", minimo
    mejor = (1 + receta(rangos[:-1])[0], "cima", 0)
    for i, j in enumerate(rangos[1:-1], 1):
        a = receta(rangos[:i + 1])[0]
        b = receta(rangos[i:])[0]
        mejor = max(mejor, (a + b - 1, "unir", i))
        if rangos[-1] - j in rangos:
            comunes = tuple(x for x in rangos if x + j in rangos)
            mejor = max(mejor, (2 * receta(comunes)[0], "doblar", j))
    return mejor


def construir(rangos):
    n, paso, j = receta(rangos)
    if paso == "base":
        salida = {(1 << t) - 1 for t in rangos}
    elif paso == "subir":
        familia = construir(tuple(x - j for x in rangos))
        salida = {(x << j) | ((1 << j) - 1) for x in familia}
    elif paso == "cima":
        salida = construir(rangos[:-1]) | {(1 << rangos[-1]) - 1}
    elif paso == "unir":
        salida = construir(rangos[:j + 1]) | construir(rangos[j:])
    else:
        familia = construir(tuple(x for x in rangos if x + j in rangos))
        bloque = ((1 << j) - 1) << (rangos[-1] - j)
        salida = familia | {x | bloque for x in familia}
    exigir(len(salida) == n)
    return salida


def comprobar_familia(rangos):
    familia = construir(rangos)
    for x in familia:
        exigir(x.bit_length() <= rangos[-1] and x.bit_count() in rangos)
    for x, y in combinations_with_replacement(familia, 2):
        exigir((x | y) in familia and (x & y) in familia)
    return len(familia)


def particion(mascara, m):
    return tuple(tuple(i for i in range(m) if (mascara >> i) & 1 == color)
                 for color in (1, 0))


def control_arbol():
    pendientes = [((0,), (), 1)]
    hojas = largo = 0
    while pendientes:
        a, b, m = pendientes.pop()
        if m > 1 and 5 * (receta(a)[0] + receta(b)[0] - 1) >= 6 * (m - 1):
            hojas += 1
            largo = max(largo, m)
        else:
            exigir(m < 47)
            pendientes.extend([(a + (m,), b, m + 1), (a, b + (m,), m + 1)])
    exigir((hojas, largo) == (12767, 47))
    print("Árbol de control para 6/5 verificado en 12.767 hojas, longitud máxima 47")


def control_prefijo(mascara, longitud, p, q):
    for m in range(2, longitud + 1):
        a, b = particion(mascara, m)
        suma = receta(a)[0] + receta(b)[0]
        exigir((q * (suma - 1) >= p * (m - 1)) == (m == longitud))
    nr, na = comprobar_familia(a), comprobar_familia(b)
    print(f"Longitud {longitud}, prefijos anteriores descartados, familias de {nr} y {na} miembros")


def control_salida():
    texto = Path(__file__).with_name("SALIDA.txt").read_text(encoding="utf-8")
    filas = [list(map(int, linea.split(","))) for linea in texto.splitlines()
             if linea.startswith("0,")]
    exigir(len(filas) == 4 and filas[-1] == filas[-2])
    for fila, longitud, hojas in zip(filas[:3], (47, 98, 116), (12767, 2695507, 15341569), strict=True):
        exigir(len(fila) == longitud - 1 and sum(fila) == hojas)
        peso = sum(cantidad << (longitud - m) for m, cantidad in enumerate(fila, 2))
        exigir(peso == 1 << (longitud - 1))
        print(f"Longitud {longitud}, {hojas} hojas, peso {peso}")


def main():
    control_salida()
    for mascara in range(1 << 10):
        comprobar_familia(particion(mascara, 10)[0])
    print("Control de cierre superado en 1.024 máscaras de diez rangos")
    control_arbol()
    control_prefijo(0x3474E3716E3590E98B71729D9, 98, 32, 25)
    a, b = particion(0x5316E2C765, 39)
    exigir((comprobar_familia(a), comprobar_familia(b)) == (22, 22))
    exigir(32 * 38 - 25 * (22 + 22 - 1) == 141)
    print("Ejemplo de déficit 141 verificado con 22 miembros por color")
    control_prefijo(0xA73538B15B2B4E84DE2CE91D1AC4D, 116, 13, 10)
    if len(argv) == 5:
        control_prefijo(int(argv[1], 16), *map(int, argv[2:]))


if __name__ == "__main__":
    main()
