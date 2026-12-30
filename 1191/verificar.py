"""Pruebas finitas para Erdős 1191. No certifican las afirmaciones asintóticas."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import cos, isqrt, pi
from random import Random


def comprobar(condicion):
    if not condicion:
        raise ArithmeticError("Falló una comprobación")


def campos(k):
    """Genera comienzo, longitud original y longitud libre de cada tramo."""
    h, prev, inicio = 1, 0, 0
    while prev <= k:
        n, f = 2**(h*h), 2*h+1
        yield inicio, n-prev, f
        inicio += n-prev+1+f+8
        prev, h = n, h+1


def W(k):
    m = isqrt(k.bit_length()-1)
    return m*m+11*m


def codigo(a, desplazamiento=0):
    b = 0
    for pos, longitud, f in campos(a.bit_length()-1):
        b += (a % (1 << longitud)) << pos
        a >>= longitud
        b += (desplazamiento % (1 << f)) << (pos+longitud+1)
        desplazamiento >>= f
    comprobar(a == desplazamiento == 0)
    return b


def leer_suma(total, k):
    resultado = origen = 0
    for pos, longitud, _ in campos(k):
        resultado += ((total >> pos) % (1 << (longitud+1))) << origen
        origen += longitud
    return resultado


def probar_codigo():
    aleatorio = Random(1191)
    casos = 0
    for k in [8, 15, 16, 17, 63, 64, 511, 512, 513, 2048]:
        for i in range(160):
            a = 2**(k+1)-1 if i < 2 else 2**k+aleatorio.getrandbits(k)
            b = a if i % 4 == 0 else 1+aleatorio.randrange(a)
            u = k//8-1 if i % 3 == 0 else aleatorio.randrange(k//8)
            v = u if b == a else 0
            x, y = codigo(a, u), codigo(b, v)
            comprobar(1 << (k+W(k)) <= x < 1 << (k+W(k)+1))
            comprobar((x-codigo(a))**3 < 1 << k)
            comprobar(leer_suma(x+y, k) == a+b)
            casos += 1
    print("Sumas decodificadas correctamente", casos)


def es_primo(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n)+1, 2))


def sidon(A):
    return len(set(A)) == len(A) and len({x+y for x, y in
        combinations_with_replacement(A, 2)}) == len(A)*(len(A)+1)//2


def ejemplo():
    # Tres bloques pequeños con una traslación por bloque, para comprobar
    # la separación. La demostración agrupa muchos bloques grandes.
    rng = Random(20261230)
    A, P, marcas = [], [], []
    for k in [8, 10, 12]:
        X = 1 << (k+W(k))
        grupo = []
        for a in range(2**k, 2**(k+1)):
            if sidon(A+[a]):
                grupo.append(a)
                A.append(a)
            if len(grupo) == 10:
                break
        for _ in range(200):
            t = rng.randrange(10*X, 15*X)
            marca = (t >> 6) % 256
            if any(min((marca-z) % 256, (z-marca) % 256) < 4 for z in marcas):
                continue
            s = F(7, 2)*t
            comprobar(32*X <= s <= 64*X)
            salidas = [(7*codigo(a)+2*s)//2 for a in grupo]
            exitos = [p for p in salidas if es_primo(p)]
            if len(exitos) >= 2:
                P.extend(exitos)
                marcas.append(marca)
                break
        else:
            raise ArithmeticError("No se encontró el ejemplo")
    comprobar(sidon(A) and sidon(P))
    print("Campos de identificación", marcas)
    print("Ejemplo finito de primos de Sidon", P)


def ventanas(A, H, Q):
    """Identidad exacta por clases y ventanas de la nota VENTANAS."""
    frecuencias = {}
    for a in A:
        for i in range(a-H, a):
            clave = (a % Q, i)
            frecuencias[clave] = frecuencias.get(clave, 0)+1
    observado = sum(f*f for f in frecuencias.values())
    esperado = H*len(A)+2*sum(max(0, H-(b-a)) for a, b in combinations(A, 2)
                               if (b-a) % Q == 0)
    comprobar(observado == esperado)
    comprobar(observado <= H*len(A)+2*sum(H-d for d in range(Q, H, Q)))


def espectro():
    """Un patrón de tres bandas de la nota de Fourier."""
    A = [1, 2, 4, 8, 13, 21, 31, 45, 66, 81, 97, 123, 148, 182, 204, 252, 290]
    comprobar(sidon(A))
    H = 39
    for q in [1, 2, 6, 30]:
        ventanas(A, H, q)
    U = [[a for a in A if l < a <= r] for l, r in [(80, 99), (180, 206), (250, 291)]]
    D = [{x-y for x in B for y in B if x != y} for B in U]
    V = [(x, y, z) for x, y, z in product(range(H), repeat=3) if min(x, y, z) == 0
         and x-y in D[0] and y-z in D[1] and x-z in D[2]]
    comprobar(len(V) == 2)
    print("Vectores normalizados", V)
    # Transformada real. La verificación con coseno solo es numérica.
    N = 4*H
    T = [[sum((H-abs(d))*cos(2*pi*d*i/N) for d in B)/(H*N)
          for i in range(N)] for B in D]
    for i, fila in enumerate(T):
        comprobar(min(fila) >= -len(U[i])/N-1e-12)
    aproximado = sum(u*v*w for u, v, w in zip(*T))
    exacto = sum(F((H-abs(x-y))*(H-abs(y-z))*(H-abs(x-z)), H**3*N**2)
                 for x, y, z in V)
    comprobar(abs(aproximado-float(exacto)) < 1e-12)
    print("Media triangular exacta", exacto)
    print("Error numérico de Fourier menor que 1e-12")


if __name__ == "__main__":
    probar_codigo()
    ejemplo()
    espectro()
