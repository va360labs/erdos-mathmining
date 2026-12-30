"""Comprobación independiente de la parte repetida 5² q², con q primo > 20000.

Ejecutar con Python 3.8 o posterior. Solo usa enteros y la biblioteca estándar.
Los filtros necesarios de primalidad pueden conservar compuestos. Un resultado
vacío descarta toda solución en el rango, sujeto a las cotas del argumento.
"""

from functools import lru_cache
from math import gcd, isqrt, prod


MINIMO_Q = 20001
PEQUENOS = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
            53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
CRIBA = prod(PEQUENOS)


def posible_primo(n):
    """Condiciones necesarias para un primo impar, incluidos los pequeños."""
    if n < 100:
        return n in PEQUENOS
    if n % 2 == 0 or gcd(n, CRIBA) != 1:
        return False
    return n < 10000 or (pow(2, n - 1, n) == 1 and pow(3, n - 1, n) == 1)


primo_prefijo = lru_cache(maxsize=65536)(posible_primo)


def consume(q, D, h, i, j):
    """Sigue el único hijo posible > q y coteja las demandas totales."""
    disponibles = D
    x = q * q
    while True:
        resto = x + 1
        dos = (resto & -resto).bit_length() - 1
        h -= dos
        if h < 0:
            return False
        resto //= 2 ** dos
        while resto % 5 == 0:
            i -= 1
            resto //= 5
        while resto % q == 0:
            j -= 1
            resto //= q
        if i < 0 or j < 0:
            return False
        usados = gcd(resto, disponibles)
        disponibles //= usados
        resto //= usados
        if resto == 1:
            return (disponibles, h, i, j) == (1, 0, 0, 0)
        if not h or resto <= q or gcd(resto, D) != 1 or not posible_primo(resto):
            return False
        # Para un hijo primo mayor que q no hay sitio para otro en x+1.
        x = resto


def subconjuntos(puntas):
    """Pares (producto elegido, puntas conservadas) de todos los subconjuntos."""
    lista = [(1, ())]
    for p in puntas:
        lista = ([(D * p, resto) for D, resto in lista] +
                 [(D, resto + (p,)) for D, resto in lista])
    return lista


def primer_exponente(base, minimo):
    """Menor h positivo tal que base * 2**h >= minimo."""
    return max(1, ((minimo - 1) // base).bit_length())


class Replica:
    def __init__(self):
        self.prefijos = 0
        self.terminales = 0
        self.maximo = 0
        self.datos = {1: [0] * 5, 2: [0] * 5}
        self.supervivientes = []

    def probar_q(self, simples, N, M, inferior, superior, D, i, d):
        # N/M es la mitad de la abundancia parcial. Por tanto
        # inferior**d <= C < superior**d * M/N, donde C = D * 5**i * 2**h.
        datos = self.datos[d]
        base = D * 5 ** i
        h = primer_exponente(base, inferior ** d)
        C = base * 2 ** h
        tope = (superior ** d * M - 1) // N
        while C <= tope:
            datos[0] += 1
            excluido = C * N // M
            bajo = max(inferior, 1 + (isqrt(excluido) if d == 2 else excluido))
            alto = min(superior, isqrt(C) if d == 2 else C)
            if bajo <= alto:
                datos[1] += 1
                datos[2] += alto - bajo + 1
                impares = range(bajo | 1, alto + 1, 2)
                datos[3] += len(impares)
                for q in impares:
                    if posible_primo(q):
                        datos[4] += 1
                        if consume(q, D, h, i, 2 - d):
                            self.supervivientes.append((simples, q, D, h, i, d))
            h += 1
            C *= 2

    def visitar(self, simples=(), puntas=(), f=2, N=16, M=25):
        # Los bloques 25, 13 y 7 ya están contabilizados. El cociente N/M
        # se actualiza cancelando las puntas usadas y las copias de 5.
        assert N < M and M == prod(puntas) * 5 ** f
        self.prefijos += 1
        ultimo = simples[-1] if simples else 1
        U = 1 + (2 * len(puntas) + 18) * M // (M - N)
        self.maximo = max(self.maximo, U)
        minimo_q = max(MINIMO_Q, ultimo + 1)
        if minimo_q <= U:
            self.terminales += 1
        if U <= ultimo:
            return

        # El siguiente primo simple debe tener p > N/(M-N) y p > ultimo.
        minimo_p = max(ultimo, N // (M - N)) + 1
        for D, conservadas in subconjuntos(puntas):
            for i in range(f + 1):
                if minimo_q <= U:
                    for d in (1, 2):
                        self.probar_q(simples, N, M, minimo_q, U, D, i, d)

                base = 5 ** i * D
                h = primer_exponente(base, minimo_p + 1)
                p = base * 2 ** h - 1
                while p <= U:
                    if p not in (5, 7, 13) and primo_prefijo(p):
                        self.visitar(simples + (p,), conservadas + (p,), f - i,
                                     N * 2 ** h, M // base * p)
                    h += 1
                    p = 2 * p + 1

    def informar(self):
        print("Prefijos visitados:", self.prefijos)
        print("Prefijos con rango para q:", self.terminales)
        print("Máxima cota U:", self.maximo)
        print("d | valores de C | intervalos no vacíos | enteros | impares | tras criba")
        for d in (1, 2):
            print(d, *self.datos[d], sep=" | ")
        print("Total", *(sum(fila) for fila in zip(*self.datos.values())), sep=" | ")
        print("Supervivientes (simples, q, D, h, i, d):", len(self.supervivientes))
        for caso in self.supervivientes:
            print(caso)


if __name__ == "__main__":
    replica = Replica()
    replica.visitar()
    replica.informar()
