"""Cuentas finitas de SALIDAS.md y evaluación de las constantes de COCIENTES.md.

La primera parte usa solo racionales y enteros. La segunda es orientativa.
Ejecutar con python -I -B coste.py, sin dependencias externas.
"""
from fractions import Fraction as F
from math import comb, exp, log


def comprobar(condicion):
    if not condicion:
        raise ArithmeticError("Falló una identidad del certificado")


def f(y):
    return y*y + F(71, 10)*y - 149*y/(10*(3+y))


def derivada(y):
    return 2*y + F(71, 10) - F(447, 10)/(3+y)**2


def verificar():
    a, b, d, h = F(7, 10), F(54, 100), F(69, 100), F(1, 2)
    gamma, cota = F(8, 5), F(227, 100)
    w = F(7, 5)
    comprobar(F(15, 28) < b < d < F(30, 43) < a and w*d < 1)
    comprobar(derivada(F(0)) == F(32, 15))

    def integral(k):
        return (d**(k+1)-b**(k+1))/(k+1)

    # Momentos de orden cero y uno sobre el dominio h < s < r, b < r < d.
    p = 1-a + w*(integral(1)-h*integral(0))
    r = w*(integral(2)-h*integral(1))
    s = w*(integral(2)-h*h*integral(0))/2
    simple = (1-a*a)/2
    A, B = (simple+r+s)/p, (simple+s)/p
    comprobar(p == F(6483, 20000))
    comprobar(A == F(189271, 216100) and B == F(179107, 216100))
    inferior, media = F(0), F(1)
    for k in range(1, 5):
        media = A+B*media
        peso = p**k*(1-p if k < 4 else 1)
        inferior += gamma*peso*f(media-1)
    comprobar(inferior > cota)
    print("Cota inferior de Jensen:", inferior)
    print("Margen sobre 227/100 en millonésimas, por defecto:",
          (inferior-cota)*10**6 // 1)

    coef = [102, -417, 870, -429, -26, 40]

    def evaluar(coefs, y):
        return sum(x*y**k for k, x in enumerate(coefs))

    # Tras eliminar los denominadores el grado es como máximo cinco.
    # Seis evaluaciones exactas determinan todos los coeficientes.
    for i in range(6):
        y = F(i)
        Q = (gamma-1)*f(y)+f(y+1)-(1+y)*derivada(y)
        comprobar(100*(3+y)**2*(4+y)*(cota-Q) == evaluar(coef, y))

    def trasladar(j):
        return [sum(coef[k]*comb(k, i)*j**(k-i) for k in range(i, 6))
                for i in range(6)]

    for j in range(3):
        t = trasladar(j)
        if j < 2:
            # Sustitución y = j + z/(1+z), multiplicada por (1+z)^5.
            t = [sum(t[k]*comb(5-k, i-k) for k in range(i+1))
                 for i in range(6)]
        comprobar(min(t) > 0)
        print("Coeficientes positivos en el tramo", j, t)


def aproximaciones():
    # Valores orientativos al tomar el límite t = 30/43 por la derecha.
    t, z = 30/43, 15/28
    m = t-z-log(t/z)/2
    l = (t*t-z*z-t+z)/2
    j = (t*t-z*z)/4-log(t/z)/8
    b = (1-t*t)/2
    q = 1+t*log(t)-(0.5-t*t-t*t*log(1/(2*t*t)))
    w = exp(-0.57721566490153286)
    u = 1/t
    p1 = w*(2*u-u*log(u)-2)
    p2 = 1-w-p1

    def entropia(x):
        return (1-x)*log((1-x)/p1)+x*log(x/p2)

    print("Aproximaciones de COCIENTES.md, sin redondeo certificado")
    for nombre, coste, prob in [
        ("Simples", (1+2*t-t*t)/(1+t*t), q),
        ("Con dobles", (t-m+b+l+j)/(1-b-j), q+m*log(1/t)),
    ]:
        print(nombre, "coste, probabilidad y entropía", coste, prob, entropia(prob))


if __name__ == "__main__":
    verificar()
    aproximaciones()
