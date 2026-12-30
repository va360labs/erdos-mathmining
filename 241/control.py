"""Control exacto de multiplicidades en ejemplos pequeños de conjuntos B_3."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product


def es_b3(a):
    s = list(map(sum, combinations_with_replacement(a, 3)))
    return len(s) == len(set(s))


def comprobar(a):
    k = len(a)
    r = Counter(u + v - w for u, v, w in product(a, repeat=3))
    for j in a:
        assert r[j] == 2*k-1
        del r[j]
    assert set(r.values()) <= {1, 2}
    assert sum(x == 1 for x in r.values()) == k*(k-1)
    assert sum(r.values()) == k*(k-1)**2
    assert sum(x*x for x in r.values()) == k*(k-1)*(2*k-3)


if __name__ == "__main__":
    for k in range(1, 6):
        casos = 0
        for a in combinations(range(1, 22), k):
            if es_b3(a):
                comprobar(a)
                casos += 1
        print(k, casos)


    for k in (5, 6, 8, 12):
        a = tuple(4**i for i in range(k))
        assert es_b3(a)
        comprobar(a)
        print(k, "base 4")
