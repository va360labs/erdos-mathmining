"""Certificado racional para las desigualdades numéricas de canal.md."""

from fractions import Fraction as Q
from math import comb, factorial


def comprobar(condicion, mensaje):
    if not condicion:
        raise ArithmeticError(mensaje)


def serie_z(a):
    """Encierra Z(a) con a entero no negativo, truncando después de j = 14."""
    b = Q(1)
    total = Q(0)
    for j in range(15):
        if j and j % 2 == 0:
            b /= 1 - Q(1, 2**j)
        total += (-1)**j * b / 2**(a*j + j*(j-1)//2)
    # b_j <= 3/2. Al quitar b_j, la razón de la cola es como máximo 2^-15.
    error = Q(3, 2) / 2**105 / (1 - Q(1, 2**15))
    comprobar(error < Q(1, 10**28), "Error de la serie Z")
    return total - error, total + error


Z_INF, Z_SUP = zip(*(serie_z(j) for j in range(17)))
Z0 = Z_INF[0]
DELTA = Z_INF[1] - Z_SUP[0]
GAMMA_SUP = Q("0.7430320221")


def exp_negativa(x, grado):
    """Suma inferior para grado impar y superior para grado par si 0 <= x < 1."""
    return sum((-x)**j / factorial(j) for j in range(grado + 1))


def cola_exponencial(x):
    """Cota superior para la suma de x^j / j! desde j = 15."""
    return x**15 / factorial(15) / (1 - x/16)


def doble_f_superior(x):
    return (exp_negativa(x, 14)
            + sum(Z_SUP[j] * x**j / factorial(j) for j in range(15))
            + cola_exponencial(x))


def doble_f_inferior(x):
    return (exp_negativa(x, 13)
            + sum(Z_INF[j] * x**j / factorial(j) for j in range(14)))


def cota_nucleo(x, aristas, polinomio):
    """Cota superior de A_i(x) a partir del polinomio de emparejamientos."""
    total = Q(0)
    for c in range(15):
        s = sum(comb(c, j) * coef * Z_SUP[j + h]
                for j in range(c + 1) for h, coef in enumerate(polinomio))
        total += x**c / factorial(c) * max(0, s - 2**(c + aristas) * Z0)
    return total + 2**aristas * cola_exponencial(2*x)


def cota_a(x):
    w = Q(".082")
    return (cota_nucleo(x, 0, (1,))
            + w * cota_nucleo(x, 2, (1, 2))
            + 2 * Q(".57")**2 * cota_nucleo(x, 3, (1, 3, 1))
            + w**2 / 2 * cota_nucleo(x, 4, (1, 4, 4)))


def comprobar_transiciones():
    """Reconstruye los canales en una malla, incluidos los dos extremos."""
    for i in range(65):
        for j in range(65):
            s0, s1 = Q(i, 64), Q(j, 64)
            beta = s0 + s1 - 1
            if abs(beta) == 1:
                theta = Q(0)
            elif beta >= 0:
                theta = (s1 - beta) / (1 - beta)
            else:
                theta = s1 / (1 + beta)
            comprobar(0 <= theta <= 1, (s0, s1, theta))
            marca_roja = max(0, beta)
            sin_marca = 1 - abs(beta)
            comprobar(marca_roja + sin_marca * (1 - theta) == s0, (i, j, 0))
            comprobar(marca_roja + sin_marca * theta == s1, (i, j, 1))
    print("Las 4225 transiciones reproducen exactamente ambas probabilidades.")


def verificar():
    comprobar_transiciones()
    comprobar(Z0 > Q(".52") and DELTA > Q(".126"), "Cotas para z y delta")
    comprobar(doble_f_superior(Q(".19706258")) < 2*GAMMA_SUP, "Cota para gamma")
    for margen, nombre in [(Q(".34") * DELTA, "b"), (Q(".082") * Z0, "w")]:
        comprobar((2*GAMMA_SUP - margen)**2 < 4*Z0, f"Cota para {nombre}")

    x = Q(".57")
    exp_inferior = sum(x**j / factorial(j) for j in range(14))
    comprobar(Z0 * exp_inferior > exp_negativa(x, 14), "Crecimiento desde 0,57")
    comprobar(exp_negativa(x, 13) + Z0 * exp_inferior > 2*GAMMA_SUP, "Cota para x")

    x = Q(".35")
    derivada = sum(Z_INF[j+1] * x**j / factorial(j) for j in range(14))
    comprobar(derivada > exp_negativa(x, 14), "Crecimiento de F desde 0,35")
    for extremo, cota, margen in [(".35", ".096", ".021"),
                                    (".45", ".154", ".058"),
                                    (".57", ".254", ".129")]:
        x = Q(extremo)
        comprobar(cota_a(x) < Q(cota), f"Cota para A en {extremo}")
        comprobar(doble_f_inferior(x) - 2*GAMMA_SUP > Q(margen),
                  f"Cota para 2F menos 2 gamma en {extremo}")
    comprobar(Q(".096") < Q(".126"), "Primer intervalo")
    comprobar(Q(".34") * (Q(".154") - Q(".126")) < Q(".021"), "Segundo intervalo")
    comprobar(Q(".34") * (Q(".254") - Q(".126")) < Q(".058"), "Tercer intervalo")
    print("Todas las desigualdades de canal.md quedan verificadas con fracciones exactas.")


if __name__ == "__main__":
    verificar()
