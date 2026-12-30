"""Comprobaciones exactas de la nota sobre el problema 982. Python 3.10+."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import isqrt
from random import Random


def exigir(condicion, mensaje):
    if not condicion:
        raise AssertionError(mensaje)


class Numero(tuple):
    """Coeficientes en Z[b] módulo un polinomio mónico, en orden creciente."""

    def __add__(u, v):
        return Numero(a+b for a, b in zip(u, v, strict=True))

    def __sub__(u, v):
        return Numero(a-b for a, b in zip(u, v, strict=True))

    def __neg__(u):
        return Numero(-a for a in u)

    def __mul__(u, v):
        d = len(u)
        # b = 1+sqrt(3) o bien b = 2 r cos(pi/8). Véase RESEARCH.md.
        pol = {2: (-2, -2), 4: (2, 4, -2, -4)}[d]
        w = [0]*(2*d - 1)
        for i, a in enumerate(u):
            for j, b in enumerate(v):
                w[i+j] += a*b
        for i in range(2*d-2, d-1, -1):
            for j, a in enumerate(pol):
                w[i-d+j] -= w[i]*a
        return Numero(w[:d])


def ejemplos(n):
    d = n//4
    cero = Numero([0]*d)
    uno = Numero([1]+[0]*(d-1))
    dos = uno + uno
    b = Numero([0, 1]+[0]*(d-2))
    if n == 8:
        base = [(dos, cero), (b, b)]
    else:
        raiz = -(b*b*b) + b*b*(dos+dos+uno) - dos*b - dos - dos
        exigir(raiz*raiz == dos, "Error en la raíz de dos")
        c = b*(raiz-uno)
        base = [(dos, cero), (raiz, raiz), (b, c), (c, b)]
    P = []
    for _ in range(4):
        P.extend(base)
        base = [(-y, x) for x, y in base]
    return P


def resta(a, b):
    return a[0]-b[0], a[1]-b[1]


def det(u, v):
    return u[0]*v[1] - u[1]*v[0]


def grupos(P):
    n = len(P)
    exigir(len(set(P)) == n, "Puntos repetidos")
    for x, y, z in combinations(P, 3):
        exigir(any(det(resta(y, x), resta(z, x))), "Tres puntos alineados")
    listas = []
    for p, centro in enumerate(P):
        dist = {}
        for i, punto in enumerate(P):
            if i != p:
                x, y = resta(centro, punto)
                dist.setdefault(x*x+y*y, []).append(i)
        exigir(len(dist) == n//2-1, "Patrón de radios inesperado")
        listas.append(list(dist.values()))
    return listas


def filas(P, listas, rng):
    J = []
    for p, grupos_p in enumerate(listas):
        for grupo in grupos_p:
            rng.shuffle(grupo)
            for x, y in zip(grupo, grupo[1:]):
                J.append({p: resta(P[y], P[x]), x: resta(P[x], P[p]),
                          y: resta(P[p], P[y])})
    return J


def comprobar_bloques(n, J):
    coinciden = Counter(par for fila in J for par in combinations(sorted(fila), 2))
    exigir(max(coinciden.values()) <= 6, "Demasiados bloques comunes")
    k = []
    for p in range(n):
        dirs = []
        for fila in J:
            if p not in fila:
                continue
            v = fila[p]
            for grupo in dirs:
                if not any(det(v, grupo[0])):
                    grupo.append(v)
                    break
            else:
                dirs.append([v])
        m = sum(map(len, dirs))
        k.append(min(m//2, m - max(map(len, dirs))))
    exigir(min(k) > 0, "Bloque degenerado")
    for j in range(1, n//4+1):
        exigir(sum(x < j for x in k) <= 2*j, "Falla la cota de bloques escasos")
    return min(k), max(k)


def rango_modular(P, J):
    # Una reducción no nula de un menor certifica que el menor original no es cero.
    n = len(P)
    pol = {8: (-2, -2, 1), 16: (2, 4, -2, -4, 1)}[n]
    for p in (101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151):
        exigir(all(p % j for j in range(2, isqrt(p)+1)), "Módulo no primo")
        for raiz in range(p):
            def evaluar(v):
                return sum(a*pow(raiz, i, p) for i, a in enumerate(v)) % p
            if evaluar(pol):
                continue
            matriz = []
            for fila in J:
                w = [0]*(2*n)
                for i, v in fila.items():
                    w[2*i:2*i+2] = map(evaluar, v)
                matriz.append(w)
            r = 0
            for j in range(2*n):
                i = next((i for i in range(r, len(matriz)) if matriz[i][j]), None)
                if i is None:
                    continue
                matriz[i], matriz[r] = matriz[r], matriz[i]
                inv = pow(matriz[r][j], -1, p)
                for i in range(r+1, len(matriz)):
                    c = matriz[i][j]*inv % p
                    if c:
                        matriz[i] = [(a-c*b) % p for a, b in zip(matriz[i], matriz[r])]
                r += 1
            if r == 2*n-4:
                return r, p, raiz
    raise AssertionError("No se encontró el menor de rango previsto")


def comprobar_subconjuntos(listas):
    # Solo se utiliza la condición necesaria de que A no contenga ternas
    # equidistantes desde B. Los subconjuntos no se presuponen subcuerpos.
    n = len(listas)
    mascaras = [[sum(1 << x for x in grupo) for grupo in grupos_p]
                for grupos_p in listas]
    validos = 0
    for a in range((1 << n)-1):
        b = n - a.bit_count()
        if any((grupo & a).bit_count() >= 3 for p in range(n)
               if not (a >> p) & 1 for grupo in mascaras[p]):
            continue
        validos += 1
        for p in range(n):
            if (a >> p) & 1:
                continue
            aristas = 0
            for grupo in mascaras[p]:
                m = (grupo & ~a).bit_count()
                aristas += max(0, m + int(bool(grupo & a)) - 1)
            exigir(2*aristas >= b, "Pocas aristas en la reconstrucción")
    return validos


@lru_cache(None)
def optimo(partes):
    if len(partes) <= 1:
        return 0
    mejor = 0
    for i, j in combinations(range(len(partes)), 2):
        resto = list(partes)
        resto[i] -= 1
        resto[j] -= 1
        mejor = max(mejor, 1+optimo(tuple(sorted(x for x in resto if x))))
    return mejor


def particiones(n, minimo=1):
    if not n:
        yield ()
    for i in range(minimo, n+1):
        for cola in particiones(n-i, i):
            yield (i,)+cola


def comprobar_constantes():
    cuenta = 0
    for n in range(1, 21):
        for partes in particiones(n):
            exigir(optimo(partes) == min(n//2, n-max(partes)), "Falla (2)")
            cuenta += 1
    print(f"Fórmula de emparejamiento, {cuenta} particiones comprobadas")
    for b in range(64, 100001):
        ejes = isqrt(4*b-1)+1
        exigir(ejes <= (b+3)//4, "Faltan ejes")
        exigir((2*ejes*ejes+8*b)**2 * 16 <= 33**2 * b * ejes**2,
               "Falla el presupuesto de ejes")
    print("Presupuesto de ejes comprobado para 64 ≤ b ≤ 100000")
    B = 24*(4+2*sum(Fraction(1, i) for i in range(1, 2500)))
    exigir(499 < B < 500, "Ejemplo de 10000 puntos")
    print(f"Cota para n = 10000 entre 499 y 500, aproximación {float(B):.6f}")


def comprobar_ciclo():
    # Cada punto se da por (abscisa, ordenada al cuadrado), con y >= 0.
    P = [(0, 0), (4, 0), (6, 28), (5, 39), (-1, 7), (-2, 4)]
    etiquetas = {(x*x+t, (x-4)**2+t) for x, t in P[2:]}
    exigir(etiquetas == {(a, b) for a in (8, 64) for b in (32, 40)}, "Falta el ciclo")
    # Cada determinante es lineal en las tres ordenadas y se acota por abajo.
    for (x, t), (y, u), (z, v) in combinations(P, 3):
        inferior = sum(a*isqrt(10**12*b) + min(a, 0)
                       for a, b in [(z-y, t), (x-z, u), (y-x, v)])
        exigir(inferior > 0, "Ciclo no convexo")
    print("Hexágono estrictamente convexo con ciclo de cuatro etiquetas confirmado")


if __name__ == "__main__":
    comprobar_constantes()
    comprobar_ciclo()
    rng = Random(982)
    for n in (8, 16):
        P = ejemplos(n)
        listas = grupos(P)
        rango = None
        for _ in range(12):
            J = filas(P, listas, rng)
            comprobar_bloques(n, J)
            rango, p, raiz = rango_modular(P, J)
        validos = comprobar_subconjuntos(listas)
        print(f"n = {n}, radios por punto {n//2-1}, 12 caminos por clase ensayados")
        print(f"  rango {rango}, último testigo módulo {p} con raíz {raiz}")
        print(f"  subconjuntos admisibles con complemento no vacío {validos}")
