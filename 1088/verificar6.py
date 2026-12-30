"""Verifica con aritmética entera el certificado de seis puntos, sin dependencias."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import json
import sys


def monomials(weight, count):
    if count == 0:
        if weight == 0:
            yield ()
        return
    for i in range(weight // count + 1):
        for prefix in monomials(weight - count*i, count - 1):
            yield prefix + (i,)


def degree(m):
    return sum(i * k for i, k in enumerate(m, 1))


def plus(a, b):
    return tuple(i + j for i, j in zip(a, b))


def components():
    # Determinante de Sylvester entre polinomios mónicos con raíces X y Z.
    R = [Counter() for _ in range(17)]
    for p in permutations(range(8)):
        offsets = [j - i % 4 for i, j in enumerate(p)]
        if min(offsets) < 0 or max(offsets) > 4:
            continue
        neg = sum(offsets) + sum(a > b for i, a in enumerate(p) for b in p[i+1:])
        x = tuple(offsets[:4].count(i) for i in range(1, 5))
        z = tuple(offsets[4:].count(i) for i in range(1, 5))
        assert degree(x) + degree(z) == 16
        R[degree(x)][x, z] += (-1)**neg
    assert R[0][(0,0,0,0), (0,0,0,4)] == 1
    return R


def gram():
    R = components()
    labels = list(monomials(15, 4))
    indices = {k:i for i,k in enumerate(labels)}
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("certificado6.json")
    entries = json.loads(path.read_text(encoding="utf-8-sig"))
    K = Counter()
    for j, a, b, weight in entries:
        assert len(a) == len(b) == 4 and type(weight) is int
        assert all(type(u) is int and u >= 0 for u in a + b)
        assert j + degree(a) == 15 and 16 - j + degree(b) == 15
        for (x,z), q in R[j].items():
            K[indices[plus(a,x)], indices[plus(b,z)]] += weight * q
    support = [i for i in range(len(labels)) if any(K[i,j]+K[j,i] for j in range(len(labels)))]
    G = [[K[i,j] + K[j,i] for j in support] for i in support]
    return [labels[i] for i in support], G


def check():
    labels, G = gram()
    assert len(G) == 18
    zero = {(5,0,2,1):2, (5,1,0,2):1, (4,0,1,2):1}
    v = [zero.get(k,0) for k in labels]
    assert sum(v) == 4
    assert all(sum(a*b for a,b in zip(row,v)) == 0 for row in G)
    assert (0,0,1,3) in labels and (0,0,1,3) not in zero
    keep = [i for i, a in enumerate(v) if a != 2]
    A = [[G[i][j] for j in keep] for i in keep]
    last = 1
    digits = []
    for k in range(len(A)):
        pivot = A[k][k]
        assert pivot > 0
        digits.append(len(str(pivot)))
        for i in range(k+1,len(A)):
            for j in range(k+1,len(A)):
                d,r = divmod(pivot * A[i][j] - A[i][k] * A[k][j],last)
                assert r == 0
                A[i][j] = d
        last = pivot
    print("Matriz 18 x 18 semidefinida positiva, rango 17.")
    print("Cifras de los 17 menores principales positivos",digits)
    print("La coordenada e3 e4^3 se anula en el núcleo.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    check()
