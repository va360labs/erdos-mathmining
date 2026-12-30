"""Pruebas finitas de la construcción de la nota sobre Erdős 165.

Se usa 0 para ausente, 1 para marcada y 2 para presente sin marca.
Las tres opciones son equiprobables. Son parámetros de prueba.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product


def exigir(condicion, datos):
    if not condicion:
        raise ArithmeticError(datos)


def pares(objetos):
    return combinations(sorted(objetos), 2)


def imagen(c, par):
    x, y = sorted(v[c] for v in par)
    return c, x, y


def levantar(puntos, estado):
    # Enumeración independiente de las ocho coloraciones de cada triángulo.
    aristas = {ab: [c for c in range(2) if estado.get(imagen(c, ab), 0)]
               for ab in pares(puntos)}
    borrar = set()
    for tri in combinations(puntos, 3):
        lados = list(pares(tri))
        for colores in product(*(aristas[ab] for ab in lados)):
            if len(set(colores)) == 1:
                c = colores[0]
                bajo = min(tri, key=lambda a: a[c])
                borrar.add((tuple(sorted(set(tri) - {bajo})), c))
            else:
                i = next(i for i, c in enumerate(colores) if colores.count(c) == 1)
                borrar.add((lados[i], colores[i]))
    g, f = set(), set()
    for ab, colores in aristas.items():
        for c in colores:
            if (ab, c) not in borrar:
                g.add(ab)
                if estado[imagen(c, ab)] == 2:
                    f.add(ab)
    exigir(not any(set(pares(tri)) <= g for tri in combinations(puntos, 3)), estado)
    return f


PROYECCIONES = [(c, x, y) for c in range(2) for x, y in pares(range(3))]


def excluidas(c, centros, vistos, candidato):
    resultado = set()
    for color, x in centros:
        parte = [a for a in candidato
                 if vistos.get((color, min(x, a[color]), max(x, a[color])), 0)]
        resultado.update(imagen(c, ab) for ab in pares(parte))
    return resultado


def exponer(candidato, lista, prefijo, estado, ultimo, internas):
    vistos = dict(prefijo)
    exitos = [0, 0]
    normales = 0
    valor = Fraction(1)
    for c in (1 - ultimo, ultimo):
        veto = excluidas(c, lista, vistos, candidato)
        resto = {(1 - c, x) for x in range(3)} - lista
        especiales = excluidas(c, resto, vistos, candidato) if c == ultimo else set()
        indices = {a[c] for a in candidato}
        for e in PROYECCIONES:
            color, y, z = e
            if c != color or e in vistos:
                continue
            ensayo = y in indices and z in indices and e not in veto
            if ensayo:
                ensayo = not any(vistos[c, x, y] and vistos[c, x, z] for x in range(y))
            factor = Fraction(2) if e in especiales else Fraction(1, 2)
            vistos[e] = estado[e]
            if ensayo:
                valor /= (2 + factor) / 3
                if vistos[e] == 2:
                    valor *= factor
                    exitos[c] += 1
                    if c == ultimo and e not in especiales:
                        normales += 1
                        copias = {ab for ab in pares(candidato) if imagen(c, ab) == e}
                        exigir(copias and copias <= internas, (estado, lista, e))
    exigir(normales <= len(internas), estado)
    return tuple(exitos), valor


def probar_modelo():
    casos = grupos = 0
    cuadricula = tuple(product(range(3), repeat=2))
    for puntos, candidato in ((cuadricula, cuadricula),
                              (cuadricula[1:8], cuadricula[2:7]),
                              (cuadricula[::2], cuadricula[::2]),
                              (cuadricula, tuple(product((1, 2), repeat=2)))):
        cuentas = defaultdict(int)
        sumas = defaultdict(Fraction)
        for estados in product(range(3), repeat=len(PROYECCIONES)):
            estado = dict(zip(PROYECCIONES, estados))
            internas = levantar(puntos, estado) & set(pares(candidato))
            for lista in (set(), {(0, 0)}, {(1, 1)}, {(0, 2), (1, 0)}):
                prefijo = tuple((e, estado[e]) for e in PROYECCIONES
                                if (e[0], e[1]) in lista or (e[0], e[2]) in lista)
                resultados = []
                for ultimo in range(2):
                    exitos, valor = exponer(candidato, lista, prefijo, estado, ultimo, internas)
                    resultados.append(exitos)
                    clave = tuple(sorted(lista)), prefijo, ultimo
                    cuentas[clave] += 1
                    sumas[clave] += valor
                    casos += 1
                exigir(resultados[0] == resultados[1], (lista, estado))
        for clave, cuenta in cuentas.items():
            exigir(sumas[clave] == cuenta, (clave, sumas[clave], cuenta))
        grupos += len(cuentas)
    return casos, grupos


def probar_margen(h=16):
    # Todos los tamaños están en unidades de 1/h. Para la cota inferior
    # de Phi usamos suma de cuadrados <= suma de z_C b_C. Para la superior
    # usamos suma de cuadrados >= suma de b_C al cuadrado.
    casos = 0
    negativos = 0
    for zr in range(h + 1):
        for za in range(h - zr + 1):
            w = h - zr - za
            for br in range(min(zr, 51*h//100) + 1):
                for ba in range(min(za, 51*h//100) + 1):
                    v = h - br - ba
                    for er, ea in product(range(w + 1), repeat=2):
                        u = w - er - ea
                        doble = (h-zr-er)**2 + (h-za-ea)**2
                        minimo = doble - br*zr - ba*za
                        maximo = doble - br*br - ba*ba
                        exigir(-2*h*v <= minimo <= maximo <= 2*h*v, (minimo, maximo))
                        for j in (200, 1000, 100000):
                            # (1+1/j) Phi - u/h >= v/(4jh).
                            exigir(2*(j+1)*minimo - 4*j*h*u >= h*v, (j, minimo, u, v))
                            casos += 1
                            negativos += int(u < 0)
    return casos, negativos


if __name__ == "__main__":
    print("Exposiciones y grupos condicionados", *probar_modelo())
    print("Márgenes comprobados y casos con u negativo", *probar_margen())
