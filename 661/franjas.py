"""Control exacto del segundo momento por franjas. Python 3.10+.

Se usan dos primos pequeños con truncamiento a uno y dos primos de criba.
Es un modelo finito del condicionamiento de la sección 7. El truncamiento a uno
solo sirve para este control, no para el umbral asintótico de la demostración.
"""
from collections import Counter
from itertools import product
from math import gcd


def exigir(condicion, mensaje):
    if not condicion:
        raise ArithmeticError(mensaje)


def corte(p):
    return next(i for i in range(1, p) if (1+i*i) % p == 0)


def norma(x, y):
    return x*x + y*y


def fijar_grupos(d, centros):
    # Cada centro es (u/d,v/d) y los centros difieren en vectores enteros.
    for u, v in centros:
        exigir(gcd(u, v, d) == 1, "Centro sin reducir")
    grupos = Counter()
    for x, y in product(range(65), repeat=2):
        filas = [0]*3
        for indice, (u, v) in enumerate(centros):
            k = 0
            for p in (5, 13):
                t = norma(x, y) if d % p == 0 else norma(u-d*x, v-d*y)
                k += int(t % p == 0)
            filas[k] |= 1 << indice
        exigir(sum(f.bit_count() for f in filas) == len(centros), "Partición")
        for k, f in enumerate(filas):
            grupos[k, f] += 1
    # Los dos primos pequeños deben dar la misma ley para cada denominador.
    esperadas = (16*144, 9*144+16*25, 9*25)
    for k in range(3):
        for i in range(len(centros)):
            masa = sum(c for (j, f), c in grupos.items() if j == k and f & (1 << i))
            exigir(masa == esperadas[k], "Ley de la franja auxiliar")
    return grupos


def comprobar(d):
    desplazamientos = [(0, 0), (1, 0), (0, 1), (17, 0), (29, 0), (17, 29), (3, 5), (5, 3)]
    centros = [(1+d*a, 2+d*b) for a, b in desplazamientos]
    grupos = fijar_grupos(d, centros)
    # Para cada residuo de los dos primos pequeños se recorren todos los
    # valores posibles de las dos formas lineales de la criba. Por el teorema
    # chino del resto tienen masas iguales, independientes del residuo fijado.
    primos = (17, 29)
    q, supervivientes = 17*29, 16*28
    prohibidos = [tuple((u+corte(p)*v)*pow(d, -1, p) % p for p in primos)
                  for u, v in centros]
    mascara = Counter()
    for r, s in product(range(17), range(29)):
        f = sum(1 << i for i,(a,b) in enumerate(prohibidos) if a != r and b != s)
        mascara[f] += 1
    clases = 0
    casos_positivos = 0
    for (_, f), multiplicidad in grupos.items():
        lista = [i for i in range(len(centros)) if f & (1 << i)]
        a = len(lista)
        if a == 0:
            continue
        clases += multiplicidad
        h = Counter()
        for g, peso in mascara.items():
            h[(g & f).bit_count()] += peso
        exigir(sum(h.values()) == q, "Número de residuos")
        exigir(sum(v*n for v,n in h.items()) == a*supervivientes, "Primer momento")
        m2 = 0
        for i, j in product(lista, repeat=2):
            c = 1
            for t, p in enumerate(primos):
                c *= p - len({prohibidos[i][t], prohibidos[j][t]})
            m2 += c
        exigir(sum(v*v*n for v,n in h.items()) == m2, "Segundo momento")
        # Para P=supervivientes/q, comprobamos (a-2V/P)_+ <= (V/P-a)^2/a
        # antes de restringir la suma a cualquier subconjunto de blancos.
        for v in h:
            defecto = max(0, a*supervivientes-2*v*q)
            exigir(defecto*a*supervivientes <= (v*q-a*supervivientes)**2,
                   "Control de la parte positiva")
            casos_positivos += int(defecto > 0)*h[v]*multiplicidad
    if d == 65:
        # Ambos primos pequeños dividen d. Las variables auxiliares colocan
        # los ocho centros en la misma franja en cada clase. Para estas formas
        # la unión de las dos exclusiones elimina como máximo cuatro centros.
        exigir(clases == 65**2 and min(f.bit_count() for f in mascara) >= 4
               and casos_positivos == 0, "Caso de franja común")
    else:
        exigir(casos_positivos > 0, "Falta un caso de pérdida estrictamente positiva")
    print(f"d={d}. Franjas con clase no vacía {clases}. "
          f"Pérdidas positivas con multiplicidad {casos_positivos}.")


if __name__ == "__main__":
    for d in (1, 5, 13, 65):
        comprobar(d)
