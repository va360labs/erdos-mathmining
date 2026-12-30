"""Testigo exacto del óptimo de la relajación finita de la sección 6."""

from fractions import Fraction
from itertools import accumulate


def perfiles():
    mitad = [
        218, 70, 148, 104, 54, 80, 130, 132, 70, 182, 36, 36, 0, 2, 51, 51,
        47, 77, 38, 100, 30, 72, 70, 218, 36, 0, 36, 36, 92, 64, 64, 32,
        32, 64, 64, 128, 36, 36, 0, 36, 182, 70, 36, 36, 0, 70, 122, 96,
        0, 36, 0, 0, 34, 2, 0, 36, 43, 49, 30, 34, 34, 30, 30, 2,
    ]
    cola = [
        2, 28, 2, 28, 4, 30, 4, 30, 2, 28, 34, 34, 30, 30, 2, 2,
        30, 30, 34, 34, 30, 49, 79, 0, 0, 0, 36, 0, 36, 0, 36, 36,
        0, 0, 0, 0, 17, 0, 49, 0, 62, 0, 64, 0, 120, 0, 192, 0,
        0, 0, 36, 0, 36, 0, 0, 0, 72, 0, 0, 0, 0, 0, 0,
    ]
    p = list(accumulate(mitad + mitad[::-1], initial=0))
    f = p.copy()
    for i, t in zip((30, 31, 32, 33, 72, 74, 75, 76, 77, 78, 79, 80),
                    (96, 32, 36, 40, 36, 36, 70, 36, 36, 36, 36, 36)):
        f[i] += t
    f.extend([p[128]]*65)
    f.extend(p[128]+s for s in accumulate(cola))
    return f, p


def exigir(condicion, pista):
    if not condicion:
        raise ArithmeticError(pista)


def comprobar(f, p):
    exigir(len(f) == 257 and len(p) == 129, "dimensiones")
    exigir(f[0] == p[0] == 0 and f[128] > 0, "origen y normalización")
    exigir(f == sorted(f) and p == sorted(p), "monotonía")
    for a in range(257):
        for b in range(257-a):
            exigir(f[a+b] <= f[a]+f[b], ("subaditividad", a, b))
            if b <= a and 2*a+b <= 256:
                exigir(f[2*a+b] >= f[a]+f[b], ("separación", a, b))
    for i in range(129):
        exigir(p[i]+p[128-i] == f[128], ("simetría", i))
        for j in range(i+1):
            exigir(p[i]-p[j] <= f[i-j], ("intervalo", i, j))
    total = 0
    for k in range(65):
        for u in range(1, 129):
            for w in range(u):
                y = u-w
                x = min((128+k-u)//2, 128+k-u-y)
                z = min((k+w)//2, k+w-y)
                if min(x, z) < 0:
                    continue
                exigir(x+z <= 128 and 128+k-u-x >= max(x, y)
                       and k+w-z >= max(y, z), ("geometría", k, x, u, w, z))
                exigir(f[128+2*k] >= p[x]+p[u]-p[w]+p[z], ("ventana", k, x, u, w, z))
                total += 1
    razon = Fraction(f[256], f[128])
    exigir(razon == Fraction(123, 104), razon)
    print("Configuraciones maximales comprobadas", total)
    print("Cociente en la relajación", razon)


if __name__ == "__main__":
    comprobar(*perfiles())
