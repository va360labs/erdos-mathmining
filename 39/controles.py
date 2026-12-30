"""Pruebas auxiliares de capas.md. Solo biblioteca estándar, Python 3.10+.

Se comprueban identidades exactas en Q(raíz de dos), un ejemplo finito
con alturas y márgenes reducidos, y la selección por esperanzas en un
árbol finito de bits. El experimento no genera la sucesión del teorema.
"""

from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
from math import isqrt


def verificar(condicion, texto):
    if not condicion:
        raise ArithmeticError(texto)


@dataclass(frozen=True)
class Numero:
    """Número racional a + b por la raíz positiva de dos."""
    a: Q
    b: Q = Q(0)

    def __add__(self, otro):
        return Numero(self.a+otro.a, self.b+otro.b)

    def __mul__(self, otro):
        return Numero(self.a*otro.a+2*self.b*otro.b, self.a*otro.b+self.b*otro.a)

    def positivo(self):
        if self.b >= 0:
            return self.a > 0 or self.a <= 0 and 2*self.b**2 > self.a**2
        return self.a > 0 and self.a**2 > 2*self.b**2


def constantes():
    uno = Numero(1)
    c, rho = Numero(-1, 1), Numero(0, Q(1, 2))
    r, delta = Numero(9, -6), Numero(-9, 7)
    h = Numero(3)+Numero(4)*rho
    verificar((uno+rho)*c == rho, "Corte")
    verificar(c*(uno+Numero(2)*rho) == uno, "Potencia crítica")
    verificar(h*r == Numero(3), "Logaritmos")
    verificar(r+delta == uno+c, "Normalización del recuento")
    verificar((h+Numero(-5)).positivo(), "Margen logarítmico")
    margen = Q(1, 1000)
    for a, tolerancia in [(c, c), (Numero(Q(2, 5)), Numero(Q(27, 80)))]:
        verificar((Numero(Q(17, 20))+Numero(-2)*a).positivo(), "Corte de etiquetas")
        verificar((tolerancia+Numero(Q(3, 40))+Numero(-1)*a).positivo(), "Bordes")
        verificar((tolerancia+Numero(Q(37, 40)-2*margen)
                   + Numero(-3-margen)*a).positivo(), "Máximo único")
        verificar((Numero(2)*tolerancia+Numero(-1)*a
                   + Numero(-margen)).positivo(), "Discrepancia individual")
    verificar((Numero(1)+Numero(-2)*c+Numero(-3*margen)).positivo(), "Pares I")
    verificar(Q(27, 80)-Q(1, 3) > margen, "Pares II")
    verificar(Q(27, 80)+1-Q(2, 5) == Q(15, 16), "Huecos")


def es_primo(x):
    return x >= 2 and all(x % d for d in range(2, isqrt(x)+1))


def modulo(n):
    # Ejemplo finito. El factor 4 sustituye a 1000 para ver un salto.
    d = 1
    while d < 4*n:
        d *= 3
    return d


def datos(n):
    # Intervalos pequeños disjuntos de etiquetas menores que la raíz de N.
    # Enumeración por potencias sucesivas, sin parámetros del régimen asintótico.
    N = 2**n
    pares = []
    p = 1
    for v in range(N):
        if 2**(n-2) < p*p < N and p % 8 == 5 and es_primo(p):
            pares.append((p, v))
        p = (5*p) % (4*N)
    pares.sort()
    verificar(len(pares) == len(set(p for p, _ in pares)), "Repetición de etiqueta")
    difs = {(v-u) % N for _, v in pares for _, u in pares if u != v}
    verificar(len(difs) == len(pares)*(len(pares)-1), "Diferencias de exponentes")
    return pares


def marcas(tabla, t):
    for n, etiquetas in tabla.items():
        N, D = 2**n, modulo(n)
        grupos = 2*modulo(n+1)//D - 1
        for indice, (p, v) in enumerate(etiquetas):
            h = 1 + indice % grupos
            z = t*pow(D, -1, N)*v % N
            y = n+D*(h*N+z)
            verificar(D*N <= y < 2*N*modulo(n+1), "Localización")
            verificar((y-n-t*v) % N == 0 and y % D == n, "Congruencias")
            verificar(pow(5, v, 4*N) == p, "Compatibilidad")
            yield y, n


def borrar(puntos):
    sumas = defaultdict(list)
    for par in combinations_with_replacement(puntos, 2):
        sumas[par[0][0]+par[1][0]].append(par)
    borrar_en = set()
    for grupo in sumas.values():
        for par1, par2 in combinations(grupo, 2):
            cuatro = par1+par2
            ultimo = max(n for _, n in cuatro)
            borrar_en.update(x for x, n in cuatro if n == ultimo)
    return sorted(x for x, _ in puntos if x not in borrar_en)


def es_sidon(xs):
    diferencias = {y-x for x, y in combinations(xs, 2)}
    return len(diferencias) == len(xs)*(len(xs)-1) // 2 and 0 not in diferencias


def ejemplo():
    tabla = {n: datos(n) for n in range(10, 19, 2)}
    # La capa 20 muestra el cambio de módulo con los cinco grupos ocupados.
    salto = {20: datos(20)}
    verificar(2*modulo(21)//modulo(20)-1 == 5 and len(salto[20]) >= 5,
              "Falta el salto de módulo o algún grupo")
    ensayos = 0
    for t in range(1, 256, 2):
        for familia in (tabla, tabla | salto):
            puntos = list(marcas(familia, t))
            verificar(es_sidon(borrar(puntos)), "Suma repetida")
            ensayos += 1
    # Forzamos un doble y colisiones entre capas para comprobar los borrados.
    artificial = [(1, 1), (2, 1), (3, 2), (4, 3), (10, 4)]
    verificar(borrar(artificial) == [1, 2, 10], "Borrado por capa superior")
    # Añadimos 5 fuera del intervalo de datos(8). Las dos capas dan
    # la misma diferencia 2106 y obligan a quitar ambos puntos de la mayor.
    repetida = list(marcas({8: [(5, 1), (13, 239)],
                            17: [(293, 115161), (349, 57067)]}, 1013))
    verificar(repetida[0][0]-repetida[1][0] == repetida[3][0]-repetida[2][0] == 2106,
              "Falta la coincidencia entre capas")
    verificar(borrar(repetida) == [26819, 28925], "Borrado entre dos capas")
    print("Ejemplos finitos de marcas:", ensayos, "y dos pruebas de borrado.")


def seleccion():
    # Para todas las listas en {0,1,2}^7 y curvas monótonas con incrementos
    # de cero o uno se prueba la cota exacta de déficit de la selección.
    from itertools import product
    casos = 0
    for oferta in product(range(3), repeat=7):
        for meta in product(range(2), repeat=7):
            objetivo = elegidas = 0
            error = maximo = 0
            for disponibles, incremento in zip(oferta, meta):
                objetivo += incremento
                elegidas += min(disponibles, objetivo-elegidas)
                error = max(error+incremento-disponibles, 0)
                maximo = max(maximo, error)
            deficit = max(sum(meta[i:j])-sum(oferta[i:j])
                          for j in range(8) for i in range(j+1))
            verificar(maximo == deficit and objetivo-elegidas == error, "Selección")
            casos += 1
    print("Pruebas de selección:", casos)


def condicionales():
    # Árbol pequeño con sucesos artificiales de prueba y truncación 2k.
    tope = 14
    def sucesos(t, n):
        return (3*t+7) % (2**n) < 2**(n//2)
    def potencial(t, k, limite):
        return sum(Q(sum(sucesos(u, n) for u in range(t, 2**max(n, k), 2**k)),
                     2**max(0, n-k)) for n in range(2, limite+1))
    t = 1
    for k in range(1, tope):
        limite = min(2*k, tope)
        hijos = (t, t+2**k)
        valores = [potencial(h, k+1, limite) for h in hijos]
        verificar(sum(valores) == 2*potencial(t, k, limite), "Media condicional")
        siguiente = hijos[valores.index(min(valores))]
        cola = 2**k*(potencial(1, 1, tope)-potencial(1, 1, limite))
        verificar(potencial(siguiente, k+1, tope) <= potencial(t, k, tope)+cola,
                  "Coste de truncación")
        t = siguiente
    print("Árbol de control de", tope, "bits verificado.")


if __name__ == "__main__":
    constantes()
    ejemplo()
    seleccion()
    condicionales()
