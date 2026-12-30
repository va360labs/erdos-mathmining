"""Verificación exacta de las constantes y de un ejemplo de capas emparejadas.

Utiliza solo la biblioteca estándar de Python 3.8 o posterior. Las cotas
asintóticas y la existencia del prefijo se demuestran en las notas.
"""

from fractions import Fraction as Q
from math import prod
from capas import es_primo


def verificar(condicion, texto):
    if not condicion:
        raise ArithmeticError(texto)


def logaritmo(x, n=160):
    """Extremos racionales de log x para x >= 1, por la serie de atanh."""
    verificar(x >= 1, "Se esperaba un argumento de al menos uno")
    t = (x - 1) / (x + 1)
    verificar(isinstance(t, Q), "Se requieren fracciones exactas")
    bajo = 2 * sum(t**(2*j + 1) / (2*j + 1) for j in range(n))
    alto = bajo + 2 * t**(2*n + 1) / ((2*n + 1) * (1 - t*t))
    return bajo, alto


def constantes():
    eta = Q(1, 16)
    alfa = (Q(1, 2) - 4*eta**2/(1 - eta)**2) / (1 - eta)
    verificar(alfa == Q(1736, 3375), "Error en la densidad local")
    # Se evitan logaritmos en coma flotante al comprobar 2^alfa > 1,428.
    verificar(2**1736 * 250**3375 > 357**3375, "Error en el coeficiente")

    # Al poner y=2/u-1 la integral de Regnier es
    # 2 int_0^z -log(1-y)/(1+y) dy. Integrar 18 términos en el numerador,
    # 19 en el denominador (mayorante por paridad) y acotar el resto.
    a, b, delta = Q(43, 25), Q(161, 80), Q(9, 1000)
    z = 2/a - 1
    integral = 2 * sum(
        (-1)**j * z**(i+j+1) / (i*(i+j+1))
        for i in range(1, 19) for j in range(19)
    )
    integral += 2*z**20 / (19*20*(1-z))
    kappa = (Q(1, 2) - 8*delta/(1-delta)**2) * logaritmo(b/a)[0] - integral
    C = 2 * logaritmo((1 - a*(1-delta)/b)/delta)[1]
    margen = kappa/(1+C) - logaritmo(b/2)[1]
    verificar(margen > Q(1, 100000), "Falta margen para la franja impar")
    print("Densidad garantizada en el límite", alfa)
    print("Coeficiente superior a 1,428. Margen de la franja superior a 0,00001.")


def ejemplo():
    """Construye la ventana sin materializar el conjunto final de sumas."""
    m = 5005
    D = [d for d in range(1, m) if m % d == 0]
    S = sum(D)
    sumas = {0}
    for d in D:
        sumas |= {s+d for s in sumas}
    orden = sorted(sumas)
    R = max(b-a for a, b in zip(orden, orden[1:]))
    B = max(set(range(S//2+1)) - sumas) + 1
    verificar((S, R, B) == (3059, 4, 58), "Parámetros iniciales")
    verificar(all(a in sumas and S-a in sumas for a in range(B, S-B+1)),
              "Cobertura de los coeficientes emparejados")
    primos = [p for p in range(6200, 7200) if es_primo(p)]
    P = primos[:11] + [primos[-1]]
    p, q = P[0], P[-1]
    g = q-p
    verificar(p > S and g <= S-2*B+1, "Las capas deben entrar emparejadas")
    z = prod(P)
    escalas = [1]
    for factor in P:
        escalas += [factor*d for d in escalas]
    escalas.sort()
    verificar(len(set(escalas)) == 2**len(P), "Hay escalas repetidas")

    # El intervalo inicial se traslada por p*S + g*a con B <= a <= S-B.
    L = B + p*S + g*B
    masa = S*(1+p+q)
    verificar(masa-2*L == (1+g)*(S-2*B), "Error en la simetría")
    # Para el ejemplo finito usamos el hueco real R en lugar de la cota B.
    previos = 0
    for t in escalas:
        if t >= 2*6200:
            verificar(8*6200*previos >= len(P)*t, "Fallo en (6) de PREFIJO.md")
        previos += t
        if t not in (1, p, q):
            verificar(t*R <= masa-2*L+1, f"No entra la capa {t}")
            masa += S*t
    for t in escalas[:-1]:
        verificar(m*t <= masa-2*L+1, f"No entra el peso final {m*t}")
        masa += m*t
    verificar(masa == (m+S)*prod(r+1 for r in P) - m*z, "Faltan pesos")
    print("Pareja", p, q, "y escalas verificadas", len(escalas))
    print("Radio final", L, "y suma de los divisores propios", masa)


if __name__ == "__main__":
    constantes()
    ejemplo()
