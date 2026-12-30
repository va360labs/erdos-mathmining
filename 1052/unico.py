"""Clasificación para K = 1 o p^e con e = 2, 3, 4. Python 3.8 o superior.

Ejecutar con python unico.py. La demostración y los recuentos están en unico.md.
No requiere archivos de datos ni paquetes externos.
"""

from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod


PRIMOS = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
          53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
CRIBA = prod(PRIMOS)


@lru_cache(maxsize=131072)
def candidato(n):
    """Filtros necesarios que pueden dejar pasar algún compuesto."""
    if n < 100:
        return n in PRIMOS
    if n % 2 == 0 or gcd(n, CRIBA) != 1:
        return False
    return n < 10000 or (pow(2, n - 1, n) == 1 and pow(3, n - 1, n) == 1)


def raiz(n, d):
    """Parte entera de n elevado a 1/d, d entre 1 y 4."""
    if n < 2 or d == 1:
        return n
    if d == 2:
        return isqrt(n)
    if d == 4:
        return isqrt(isqrt(n))
    assert d == 3
    t = 2 ** ((n.bit_length() + 2) // 3)
    while True:
        siguiente = (2 * t + n // (t * t)) // 3
        if siguiente >= t:
            return t
        t = siguiente


def subconjuntos(puntas, limite=None):
    """Producto elegido, puntas elegidas y puntas descartadas."""
    pares = [(1, (), ())]
    for z in puntas:
        pares = ([(D * z, si + (z,), no) for D, si, no in pares
                  if limite is None or D * z <= limite] +
                 [(D, si, no + (z,)) for D, si, no in pares])
    return pares


def exponente(base, tope):
    """Menor g positivo con base * 2^g > tope."""
    return max(1, (tope // base).bit_length())


def siguientes(puntas, p, f, desde, hasta, presupuesto=None):
    """Genera simples z con desde < z <= hasta, mediante los factores de z+1."""
    if hasta <= desde:
        return
    for D, _, libres in subconjuntos(puntas, (hasta + 1) // 2):
        base = D
        for i in range(f + 1):
            g = exponente(base, desde + 1)
            z = base * 2 ** g - 1
            while z <= hasta and (presupuesto is None or g <= presupuesto):
                if candidato(z):
                    yield z, libres + (z,), f - i, g
                z = 2 * z + 1
                g += 1
            base *= p


def comprobar_solucion(valor, bloque, p, e, simples):
    """Comprobación directa por la definición, incluida la primalidad exacta."""
    bases = simples + ((p,) if e else ())
    potencias = (bloque,) + simples + ((p ** e,) if e else ())
    if not (bloque >= 2 and bloque & (bloque - 1) == 0):
        raise ArithmeticError("El primer bloque debe ser potencia de dos.")
    if len(set(bases)) != len(bases):
        raise ArithmeticError("Se repite una base.")
    for z in bases:
        if z < 3 or any(z % j == 0 for j in range(2, isqrt(z) + 1)):
            raise ArithmeticError("La base no es prima.")
    if prod(potencias) != valor or prod(x + 1 for x in potencias) != 2 * valor:
        raise ArithmeticError("La igualdad unitaria no se cumple.")


class Busqueda:
    def __init__(self):
        self.prefijos = 0
        self.cota = 0
        self.casillas = Counter()
        self.primos = set()
        self.arboles = Counter()
        self.validos = Counter()
        self.completos = []
        self.soluciones = []
        self.pares = Counter()

    def cierre(self, simples, N, M, p=1, e=0):
        bloque, resto = divmod(N, M - N)
        if resto == 0 and bloque >= 2 and bloque & (bloque - 1) == 0:
            resultado = bloque * prod(simples) * p ** e
            self.soluciones.append((resultado, bloque, p, e, tuple(sorted(simples))))

    def impar(self, p, e, Q, puntas, f, h, P, grandes=()):
        """Q = p^e + 1. P = 2^h p^f por el producto de las puntas."""
        self.arboles[e] += 1
        if P == Q:
            yield grandes
            return
        if P < Q or h < 2:
            return
        desde = grandes[-1] if grandes else p
        hasta = min(Q // 2, 1 + 2 * (e - 1) * P // (P - Q))
        for z, nuevas, j, g in siguientes(puntas, p, f, desde, hasta, h - 1):
            yield from self.impar(p, e, Q, nuevas, j, h - g, P // (z + 1) * z,
                                  grandes + (z,))

    def par(self, simples, grandes, p, e, f, puntas, N, M, ultimo=None):
        """Cierre del árbol par de una configuración impar verificada."""
        self.pares[p, e] += 1
        if ultimo is None:
            ultimo = p
        if M - N <= N:
            self.cierre(simples + grandes, N, M, p, e)
        presupuesto = 2 * (len(puntas) + f) + 4
        hasta = 1 + presupuesto * M // (M - N)
        desde = max(ultimo, N // (M - N))
        if hasta <= desde:
            return
        # Para un mínimo z, todas las hojas pequeñas deben estar entre los
        # candidatos de [z, corte]. Las mayores cuestan presupuesto / corte.
        corte = 4 * hasta
        hojas = sorted(siguientes(puntas, p, f, desde, corte), reverse=True)
        suma = presupuesto
        for z, nuevas, j, g in hojas:
            if z in grandes:
                continue
            suma += (2 * corte + z - 2) // (z - 1)
            if z <= hasta and suma * M > corte * (M - N):
                self.par(simples + (z,), grandes, p, e, j, nuevas, N * 2 ** g,
                         2 * prod(nuevas) * p ** j, z)

    def prefijo(self, simples=(), puntas=(), N=1, M=2):
        """N/M es la mitad de la abundancia parcial de los bloques conocidos."""
        self.prefijos += 1
        self.cierre(simples, N, M)
        ultimo = simples[-1] if simples else 1
        U = 1 + (2 * len(puntas) + 18) * M // (M - N)
        self.cota = max(self.cota, U)
        if U <= ultimo:
            return
        inicio = max(ultimo, N // (M - N))
        for z, nuevas, _, g in siguientes(puntas, 1, 0, inicio, U):
            self.prefijo(simples + (z,), nuevas, N * 2 ** g, 2 * prod(nuevas))
        for D, elegidas, libres in subconjuntos(puntas):
            for d in (1, 2, 3, 4):
                # El índice del bloque impar con sus simples mayores que p
                # exige N*C/M < p^d < C, con C = D * 2^h.
                h = exponente(D, ultimo ** d)
                C = D * 2 ** h
                maximo = (U ** d * M - 1) // N
                while C <= maximo:
                    primero = max(ultimo, raiz(C * N // M, d)) + 1
                    fin = min(U, raiz(C - 1, d))
                    for p in range(primero | 1, fin + 1, 2):
                        if not candidato(p):
                            continue
                        self.casillas[d] += 1
                        self.primos.add(p)
                        for e in range(max(2, d), 5):
                            Q = p ** e + 1
                            P = C * p ** (e - d)
                            for grandes in self.impar(p, e, Q, elegidas, e - d, h, P):
                                self.validos[p, e] += 1
                                self.completos.append((simples, grandes, p, e, d,
                                                       libres, N * 2 ** h,
                                                       2 * prod(libres) * p ** d))
                    h += 1
                    C *= 2


def main():
    caso = Busqueda()
    caso.prefijo()
    print("Prefijos:", caso.prefijos)
    print("Cota máxima:", caso.cota)
    print("Casos tras la criba para d = 1, 2, 3, 4:",
          [caso.casillas[d] for d in range(1, 5)])
    print("Bases distintas tras la criba:", len(caso.primos))
    print("Nodos del árbol impar para e = 2, 3, 4:",
          [caso.arboles[e] for e in range(2, 5)])
    print("Configuraciones impares:", len(caso.completos), flush=True)
    for entrada in sorted(caso.completos, key=lambda a: (a[3], a[2])):
        caso.par(*entrada)
    print("p | e | configuraciones | nodos del árbol par")
    for p, e in sorted(caso.validos, key=lambda k: (k[1], k[0])):
        print(p, e, caso.validos[p, e], caso.pares[p, e], sep=" | ")
    print("Nodos totales del árbol par:", sum(caso.pares.values()))
    print("Soluciones verificadas:")
    for solucion in sorted(caso.soluciones):
        comprobar_solucion(*solucion)
        print(solucion)
    esperados = [6, 60, 90, 87360, 146361946186458562560000]
    if sorted(x[0] for x in caso.soluciones) != esperados:
        raise ArithmeticError("El control positivo dio un conjunto inesperado.")


if __name__ == "__main__":
    main()
