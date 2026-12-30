"""Comprobaciones exactas de pasos finitos de PREFIJOS.md. Python 3.10+."""
from fractions import Fraction as F
from itertools import product
from math import isqrt, factorial
from random import Random


def exigir(condicion, datos):
    if not condicion:
        raise ArithmeticError(datos)


def incrementos():
    """Un veto arbitrario en cada bloque de n enteros, con posibles acarreos."""
    casos = peor = 0
    for n in range(2, 14):
        # Tres incrementos enteros consecutivos, cruzando a lo sumo dos bordes.
        for inicio in range(n):
            for vetos in product(range(n), repeat=3):
                excluidas = set()
                for s in range(inicio, inicio+3):
                    for d in range(n):
                        bloque, cifra = divmod(d+s, n)
                        if cifra == vetos[bloque]:
                            excluidas.add(d)
                exigir(len(excluidas) <= 6, (n, inicio, vetos))
                casos += 1
                peor = max(peor, len(excluidas))
    print(f"Configuraciones con acarreo: {casos}. Mayor descarte: {peor}.")


def techo_log2(numerador, denominador):
    z = numerador.bit_length()-denominador.bit_length()
    if z < 0:
        return z + int((numerador << (-z)) > denominador)
    return z + int(numerador > (denominador << z))


def niveles():
    """Se verifica la aritmética de los niveles pendientes, con delta = 1."""
    casos = 0
    for N in (4, 9, 15, 23):
        for n in range(N, 260):
            J = isqrt(n)
            d = (n-1).bit_length()
            t = factorial(n)
            niveles_usados = set()
            cercanos = 0
            for k in range(1, n+1):
                b = 4*factorial(N)*factorial(k)
                if t < b*(2**J):
                    cercanos += int(8*t >= b)
                    continue
                if t == b*(2**J):
                    cercanos += 1
                    continue
                i = techo_log2(t, b)
                exigir(i > J and i not in niveles_usados, (N, n, k, i))
                niveles_usados.add(i)
                exigir(b*2**(i-1) < t <= b*2**i, (N, n, i))
                if i-J >= d:
                    recorrido = F(t, b*2**(i-d))
                    exigir(F(n, 2) <= recorrido <= 2*n, recorrido)
                casos += 1
            exigir(cercanos <= J+4, (N, n, cercanos))
    print(f"Pares pendientes con nivel y espaciado exactos: {casos}.")


def podas():
    """Marcas con cota en la antecesora y otras sin restricción local."""
    rng = Random(120)
    pasos = 0
    for _ in range(12):
        masas = [F(1)]
        P, saldo = F(1), F(1)
        for i in range(1, 13):
            hijos = [x/2 for x in masas for _ in range(2)]
            # A partir del nivel seis, hasta una marca por cada 64 hermanos
            # con antecesora común a distancia seis, en niveles alternos.
            activo = i >= 6 and i % 2 == 0
            A = F(1, 64) if activo else F(0)
            if activo:
                for indice in range(0, 2**i, 64):
                    hijos[indice+rng.randrange(64)] = F(0)
            P *= 1-2*A
            adicionales = rng.sample(range(2**i), (2**i)//128)
            for indice in adicionales:
                hijos[indice] = F(0)
            saldo -= F(len(adicionales), 2**i)/P
            actual = sum(hijos)
            exigir(saldo > F(3, 4) and actual >= P*saldo > 0, (i, saldo, actual))
            factor = P*saldo/actual
            masas = [x*factor for x in hijos]
            exigir(max(masas) <= F(1, 2**i) and sum(masas) == P*saldo, i)
            pasos += 1
    print(f"Niveles con masa superviviente y poda proporcional: {pasos}.")


if __name__ == "__main__":
    incrementos()
    niveles()
    podas()
