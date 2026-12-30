"""Certificado racional de la renovación del exponente 11/3 en Erdős 50.

Solo comprueba las desigualdades finitas de construccion.md.
No formaliza las estimaciones analíticas ni los teoremas de primos.
"""
from bisect import bisect_right
from fractions import Fraction as F

PASO = 1000
INDICES = range(2, 851)
ESCALA = 10**9
ETA = F(1, 100000)


def exponente(t):
    """Mayorante de la medida excepcional de Gafni y Tao para beta=1-t."""
    if t < F(1, 2):
        return max(F(1, 7) + 6*t/5, 3*t/2)
    return max(
        t,
        F(2, 5) + 9*t/13,
        F(13, 25) + 9*t/17,
        F(3, 5) + 9*t/22,
        min(3*t/2, F(7, 10) + 3*t/10),
    )


def raiz_cubica(n):
    a, b = 0, 1 << ((n.bit_length()+2)//3)
    while b-a > 1:
        m = (a+b)//2
        if m**3 <= n:
            a = m
        else:
            b = m
    if not a**3 <= n < (a+1)**3:
        raise ArithmeticError("Raíz cúbica entera incorrecta")
    return a


def verificar():
    altos = [1 + F(i, PASO) for i in INDICES]
    cotas = [exponente(v-1+ETA) for v in altos]
    costes = [c+v-1 for c, v in zip(cotas, altos)]
    if costes != sorted(costes) or max(cotas)+ETA >= F(99, 100):
        raise ArithmeticError("Falló la cota de los exponentes")
    # Cada entrada cuenta los tipos admitidos, empezando por el tipo 2.
    cortes = [bisect_right(costes, (2-F(1, 10000))/u) for u in altos]
    if min(cortes) == 0:
        raise ArithmeticError("Fila vacía")
    for u, k in zip(altos, cortes):
        if u*(costes[k-1]+ETA) >= 2-F(1, 20000):
            raise ArithmeticError("Falta margen para la poda")
    # Peso inferior de cada intervalo a partir de su extremo izquierdo.
    pesos = [raiz_cubica(ESCALA**3 * (PASO+i-1)**5 // PASO**5)
             for i in INDICES]

    def aplicar(f):
        acumulados = [0]
        for x, w in zip(f, pesos):
            acumulados.append(acumulados[-1] + x*w)
        return [acumulados[k] for k in cortes]

    f = [1]*len(altos)
    for _ in range(12):
        f = aplicar(f)
    siguiente = aplicar(f)
    if min(f) <= 0:
        raise ArithmeticError("Peso no positivo")
    margen = min((10**6*y)//(PASO*ESCALA*x) for x, y in zip(f, siguiente))
    if margen < 1002000:
        raise ArithmeticError("La desigualdad de renovación no se cumple")
    print("Tipos:", len(altos))
    print("Transiciones:", sum(cortes))
    print("Mínimo y máximo de tipos admitidos:", min(cortes), max(cortes))
    print("Mayor exponente excepcional:", max(cotas))
    print("Cota inferior de renovación en millonésimas:", margen)


if __name__ == "__main__":
    verificar()
