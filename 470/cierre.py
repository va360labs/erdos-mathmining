"""Último primo en una familia acotada. Ensayo, sin pretensión de récord."""

from itertools import product
from capas import es_primo


def buscar():
    # m lleva 3 y primos de 5 a 31, todos con exponente 0, 1 o 2 salvo el 3.
    otros = [p for p in range(5, 32) if es_primo(p)]
    deficientes = inmediatos = candidatos = 0
    minimo = None
    for exponentes in product(range(1, 7), *[range(3) for p in otros]):
        m = s = 1
        for p, e in zip([3] + otros, exponentes):
            if e:
                m *= p**e
                s *= (p**(e+1)-1)//(p-1)
        d = 2*m-s
        if d <= 0:
            continue
        deficientes += 1
        # Para un primo q>31, el exceso es s-d*q. Solo 2 queda entre 2 y 3.
        q, resto = divmod(s-2, d)
        if q <= 31:
            continue
        inmediatos += 1
        if resto == 0:
            candidatos += 1
            if es_primo(q):
                if s*(q+1) != 2*m*q+2:
                    raise ArithmeticError("Identidad del exceso")
                print("Posible testigo", m, q, exponentes)
        # Diagnóstico sin condición de primalidad. Evitar el exceso 1.
        if q % 2 == 0:
            q -= 1
        if q > 31:
            minimo = min(minimo or (s-d*q, m, q), (s-d*q, m, q))
    print("Deficientes, cierres sobre 31, cocientes exactos",
          deficientes, inmediatos, candidatos)
    print("Mínimo de (exceso, m, q) con q impar, sin exigir primo", minimo)


if __name__ == "__main__":
    buscar()
