"""Búsqueda numérica de las desigualdades activas. No se usa en la prueba."""

from fractions import Fraction
from sys import argv

from scipy.optimize import linprog
from scipy.sparse import coo_matrix


def buscar(d):
    # Dos familias de variables F[0..2d], P[0..d]. Aquí d es el tamaño
    # de la malla ideal, sin los redondeos del teorema para intervalos reales.
    if d < 1:
        raise ValueError("El tamaño de la malla debe ser un entero positivo")
    n = 2*d
    columnas = n+d+2
    filas, indices, valores, etiquetas = [], [], [], []

    def agregar(nombre, terminos, *datos):
        for factor, indice in terminos:
            filas.append(len(etiquetas))
            indices.append(indice)
            valores.append(factor)
        etiquetas.append((nombre, *datos))

    def p(i):
        return n+1+i

    # Todas las filas tienen lado derecho 0 y sentido <=.
    for a in range(1, n+1):
        agregar("monotonía F", [(1, a-1), (-1, a)], a)
        for b in range(1, min(a, n-a)+1):
            if a+b == d:
                agregar("partir", [(1, d), (-1, a), (-1, b)], a, b)
            if 2*a+b <= n:
                agregar("separar", [(1, a), (1, b), (-1, 2*a+b)], a, b)
    for i in range(d+1):
        for s in (-1, 1):
            agregar("cubrir" if s < 0 else "reverso",
                    [(s, p(i)), (s, p(d-i)), (-s, d)], i)
        if i:
            agregar("monotonía P", [(1, p(i-1)), (-1, p(i))], i)
            agregar("acotar", [(1, p(i)), (-1, p(0)), (-1, i)], i)

    # Familia de prueba. Se fija la ventana final y la longitud central.
    # Elegir el menor w admisible a la derecha y el mayor x a la izquierda.
    k = d//2
    for z in range(1, min(d, n//5)+1):
        for y in range(1, n//5+1):
            w = max(0, z+max(y, z)-k)
            u = w+y
            x = min((d+k-u)//2, d-z, d+k-u-y)
            if x <= 0 or u > d:
                continue
            agregar("ventanas", [(1, p(x)), (1, p(u)), (-1, p(w)),
                                  (1, p(z)), (-1, n)], x, u, w, z)

    matriz = coo_matrix((valores, (filas, indices)),
                        shape=(len(etiquetas), columnas)).tocsc()
    limites = [(0, None)]*columnas
    limites[0] = limites[p(0)] = (0, 0)
    limites[d] = (1, 1)
    objetivo = [0]*columnas
    objetivo[n] = 1
    r = linprog(objetivo, A_ub=matriz, b_ub=[0]*len(etiquetas),
                bounds=limites, method="highs-ds")
    if not r.success:
        raise RuntimeError(r.message)
    print("Malla", d, "Filas", len(etiquetas), "Objetivo", r.fun,
          "Candidato", Fraction(float(r.fun)).limit_denominator(10**6))
    for etiqueta, v in zip(etiquetas, r.ineqlin.marginals):
        if v < -1e-8:
            print(*etiqueta, Fraction(-float(v)).limit_denominator(10**6))


if __name__ == "__main__":
    buscar(int(argv[1]) if len(argv) > 1 else 128)
