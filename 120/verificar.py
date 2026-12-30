"""Pruebas finitas de los lemas de ESCALAS.md. Python 3.10+.

Se usan fracciones, enteros y una semilla fija para los recorridos de prueba.
No se instancian los parámetros asintóticos del teorema completo.
"""
from fractions import Fraction as F
from itertools import product
from math import ceil, floor
from random import Random


def comprobar(condicion, datos):
    if not condicion:
        raise ArithmeticError(datos)


def cruce(intervalos, frecuencia, B):
    """Corta las componentes de V por ||frecuencia V|| <= 3/B."""
    nuevo = []
    error = F(3, B)
    for a, b in intervalos:
        inicio = ceil(a * frecuencia - error)
        fin = floor(b * frecuencia + error)
        for k in range(inicio, fin + 1):
            izq = max(a, (k - error) / frecuencia)
            der = min(b, (k + error) / frecuencia)
            if izq <= der:
                nuevo.append((izq, der))
    return nuevo


def colisiones():
    casos = 0
    for B in (16, 32, 64):
        for T in (2, 5):
            for inicial in (F(1, 2*T), F(1), F(15, 4), F(11)):
                for razones in product((B, B + 1, 2*B + 3), repeat=3):
                    intervalos = [(F(1), F(2))]
                    escala = inicial
                    for i, factor in enumerate((1,) + razones, 1):
                        escala *= factor
                        intervalos = cruce(intervalos, escala, B)
                        medida = sum(b-a for a, b in intervalos)
                        comprobar(medida <= (1+4*T)*F(8, B)**i,
                                  (B, T, inicial, razones, i, medida))
                        casos += 1
    print(f"Cotas de colisiones por intersección exacta: {casos}")


def direccion(z, B):
    return floor(z * B) % B


def comprobar_patrones():
    """Reconstruye patrones también en rectas y vértices del dominio de fases."""
    casos = 0
    for B in (3, 5, 8):
        for t0 in (F(1), F(-11, 6), F(7, 5)):
            pendientes = (F(0), F(3, 2), F(7), F(29, 3))
            t1 = t0 + F(1, 10 * B)
            # Cortes de z+k*t = a/B con los bordes de [0,1] x [t0,t1].
            lineas = set()
            for k in pendientes:
                for a in range(ceil(B*k*t0), floor(B*(1+k*t1))+1):
                    lineas.add((F(a, B), -k))
            lineas.update(((F(0), F(0)), (F(1), F(0))))
            cortes = {t0, t1}
            for a, u in lineas:
                for b, v in lineas:
                    if u != v:
                        t = (b-a)/(u-v)
                        if t0 <= t <= t1:
                            cortes.add(t)

            def con_medios(puntos):
                orden = sorted(puntos)
                return orden + [(a+b)/2 for a, b in zip(orden, orden[1:])]

            def patron(z, t):
                return tuple(direccion(z+k*t, B) for k in pendientes)

            patrones = set()
            for t in con_medios(cortes):
                niveles = {a+u*t for a, u in lineas if 0 <= a+u*t <= 1}
                patrones.update(patron(z, t) for z in con_medios(niveles))
            for i, j in product(range(41), repeat=2):
                z, t = F(i, 40), t0+(t1-t0)*F(j, 40)
                comprobar(patron(z, t) in patrones, (B, z, t))
                casos += 1
    print(f"Consultas frente al recuento por caras: {casos}")


def ventanas(m, d, R, g):
    salida = {}
    fin = {}
    orden = []
    cursor = 12

    def visitar(P):
        nonlocal cursor
        if len(P) == d:
            return
        longitud = R * (4*m)**(d-len(P)-1)
        for i in range(m):
            e = P + (i,)
            orden.append(e)
            salida[e] = range(cursor, cursor+longitud)
            cursor += longitud+g
            visitar(e)
            fin[e] = cursor-g-1
            comprobar(fin[e]-salida[e].start+1 <= 2*longitud, (e, longitud))
    visitar(())
    return salida, orden


def rutas():
    """Se fuerzan paradas de prueba en la raíz y en los dos hijos."""
    rng = Random(120)
    B, m, d, T = 128, 2, 2, 2
    W, orden = ventanas(m, d, 40, 20)
    total = elegidos = entradas = hojas = 0

    def clave(z, e):
        return direccion(omega[e]*z, B)

    def paso(z, P=(), lista=()):
        while len(P) < d:
            for i in range(m):
                e = P + (i,)
                j = clave(z, e)
                if bits[e][j]:
                    P, lista = e, lista+(j,)
                    break
            else:
                break
        return P, lista

    for caso in range(60):
        x = F(rng.randrange(1, 999983), 999983)
        omega = {e: 2**W[e][-1]*F(rng.randrange(100003, 200006), 100003)
                 for e in orden}
        estable = True
        for f, e in zip(orden, orden[1:]):
            p = (B*omega[f]*x) % 1
            if min(p, 1-p) <= T*B*omega[f]/2**W[e][0]:
                estable = False
        if not estable:
            continue
        bits = {e: [rng.getrandbits(1) for _ in range(B)] for e in orden}
        P = ((), (0,), (1,))[caso % 3]
        if P:
            for i in range(P[0]+1):
                bits[(i,)][clave(x, (i,))] = int(i == P[0])
        for i in range(m):
            e = P + (i,)
            bits[e][clave(x, e)] = 0
        vertice, prefijo = paso(x)
        comprobar(vertice == P, caso)
        t0 = F(rng.randrange(50005, 199999), 100003) * (-1)**caso
        # I tan corto que cada fase de la prueba varía a lo sumo 1/B.
        delta = F(1, B * 2**(W[orden[-1]][-1]+2))
        t = t0 + delta
        finales = set()
        for i in range(m):
            e = P + (i,)
            previas = [F(0)]
            direcciones = {clave(x, e)}
            for n in reversed(W[e]):
                total += 1
                y = x+t/2**n
                for f in orden[:orden.index(e)]:
                    comprobar(clave(y, f) == clave(x, f), (caso, e, f, n))
                fase = (t0*omega[e]/2**n) % 1
                # Solo se usan puntos a distancia >3/B de los anteriores
                # en orden inverso y de la fase cero.
                if any(min((fase-u) % 1, (u-fase) % 1) <= F(3, B)
                       for u in previas):
                    previas.append(fase)
                    continue
                previas.append(fase)
                j = clave(y, e)
                comprobar(j not in direcciones, (caso, e, n, j))
                direcciones.add(j)
                elegidos += 1
                if bits[e][j]:
                    entradas += 1
                    fin = paso(y, e, prefijo+(j,))
                    comprobar(fin == paso(y) and fin not in finales, (caso, n, fin))
                    finales.add(fin)
                    hojas += int(len(fin[0]) == d)
    comprobar(total and 0 < hojas < entradas <= elegidos, (total, hojas, entradas))
    print(f"Desplazamientos estables: {total}. Sin marca: {elegidos}. "
          f"Entradas aceptadas: {entradas}. Llegadas a hoja: {hojas}.")


def independencia():
    casos = 0
    for p in (F(1, 9), F(1, 17), F(1, 127)):
        for n in range(1, 12):
            fallo = sum((1-p)**sum(a) for a in product((0, 1), repeat=n))/2**n
            comprobar(fallo == (1-p/2)**n, (p, n))
            casos += 1
    print(f"Promedios exactos sobre los bits de entrada: {casos}")


if __name__ == "__main__":
    colisiones()
    comprobar_patrones()
    rutas()
    independencia()
