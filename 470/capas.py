"""Controles finitos de la elevación simultánea del problema de Erdős 470(i).

Ejecutar con Python 3.8 o posterior mediante python capas.py.
La demostración general de la desigualdad (3) es independiente de estos ejemplos.
"""

from math import isqrt, prod


def es_primo(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def comprobar_ejemplo():
    """Comprueba el intervalo inicial y el hueco que deja cada primo por separado."""
    u = 5005
    divisores = [d for d in range(1, u) if u % d == 0]
    sumas = {0}
    for d in divisores:
        sumas |= {s + d for s in sumas}

    orden = sorted(sumas)
    S = sum(divisores)
    R = max(b - a for a, b in zip(orden, orden[1:]))
    T = 1 + max(set(range(S // 2 + 1)) - sumas)
    L = S - 2 * T + 1

    assert (len(divisores), S, len(sumas), T, R, L) == (15, 3059, 3026, 58, 4, 2944)
    assert all(v in sumas for v in range(T, S - T + 1))

    P = 1000
    primos = [p for p in range(1009, 1224) if es_primo(p)]
    assert len(primos) == 8 * R and 2 * P <= L and S >= 4 * T
    for p in primos:
        assert P < p <= 2 * P and u % p != 0 and p * S >= 2 * u
        # Ningún divisor mayor o igual que u puede entrar en una suma inferior a u.
        menores = [d for d in range(1, u) if (u * p) % d == 0]
        assert set(menores) == set(divisores) | {p}
        assert sum(menores) <= 4282 < u - R
        assert p * R > L

    print(f"u = {u}, S = {S}, T = {T}, R = {R}, L = {L}")
    print(f"{len(sumas)} sumas distintas y {len(primos)} primos en el bloque.")
    print("Cada elevación individual deja sin cubrir los enteros de 4283 a 5004.")


def comprobar_desigualdad(P, primos, exponente):
    """Verifica 8 P V >= r t para todo divisor compuesto t del producto indicado."""
    r = len(primos)
    assert P > 2 and r == len(set(primos)) and exponente >= 1
    assert all(P < p <= 2 * P and es_primo(p) for p in primos)

    divisores = [1]
    for p in primos:
        divisores = [d * potencia for potencia in (p**j for j in range(exponente + 1))
                     for d in divisores]
    divisores.sort()
    assert len(divisores) == (exponente + 1) ** r
    assert divisores[-1] == prod(primos) ** exponente

    # Dos factores superan 2P. Antes de ellos solo aparecen 1 y los primos.
    assert divisores[:r + 1] == [1] + sorted(primos)
    V = 0
    comprobados = 0
    for t in divisores:
        if t > 2 * P:
            assert 8 * P * V >= r * t, (P, primos, exponente, t, V)
            comprobados += 1
        V += t
    assert comprobados == len(divisores) - r - 1
    return comprobados


def main():
    if not __debug__:
        raise RuntimeError("Ejecute el programa sin la opción -O para activar los controles.")
    comprobar_ejemplo()
    # La desigualdad (3) se puede aislar y comprobar en bloques más pequeños
    # que los necesarios para aplicar el lema de elevación a u = 5005.
    bloques = [
        (10, [11, 13, 17, 19]),
        (52, [53, 59, 61, 67, 71, 73, 79, 83]),
        (100, [101, 103, 107, 109, 113, 127, 131, 137, 139, 149]),
    ]
    total = sum(comprobar_desigualdad(P, primos, a)
                for P, primos in bloques for a in range(1, 4))
    assert total == 1_181_280
    print(f"Desigualdad (3) comprobada para {total} divisores compuestos.")


if __name__ == "__main__":
    main()
