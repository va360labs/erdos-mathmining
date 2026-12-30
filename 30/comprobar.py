"""Controles exactos del núcleo trigonométrico y de los coeficientes del diámetro.

Python 3.10 o posterior. Solo usa la biblioteca estándar.
No comprueba las estimaciones asintóticas del manuscrito.
"""

from fractions import Fraction as Q


def comprobar(condicion, detalle):
    if not condicion:
        raise ArithmeticError(detalle)


def momentos(p):
    """Sustituye pi² por p en las recurrencias de integración por partes."""
    b2 = 4*p/9 - Q(5, 3)
    b = (1+b2)/2
    # C[n] integra x^n cos(2 pi x) sobre [0,1].
    # S[n] integra x^n sin(2 pi x)/(2 pi) sobre [0,1].
    coseno = [Q(0)]
    seno = [Q(0)]
    for n in range(1, 4):
        seno.append((n*coseno[n-1] - 1)/(4*p))
        coseno.append(-n*seno[n-1])
    # Usamos directamente la autocorrelación (2) de promedio.md.
    m = [Q(2, (i+1)*(i+2)) + 2*b*(coseno[i]-coseno[i+1])
         + 2*(1+b)*seno[i] for i in range(3)]
    comprobar(m[0] == 1, "Masa")
    comprobar(m[1] == 0, "Primer momento")
    comprobar(m[2] == -(p+3)/(18*p), "Segundo momento")
    comprobar(1+b == 2*(p+3)/9, "Altura")
    # Se multiplica la identidad del coste por Y y se sustituye Y³.
    y3 = 32*p/81
    coste_por_y = 8*(1+b)/81 - m[2]*y3/2
    comprobar(coste_por_y == Q(8, 81) + y3/12, "Coste")
    comprobar(16*p/81 == y3/2, "Cancelación del primer armónico")


def norma():
    a, mu = Q(4, 3), Q(4, 9)
    primitivo = lambda i: a**(i+2)/((i+1)*(i+2))
    comprobar(a**3/3 == Q(8, 9)**2, "Norma de la rampa")
    comprobar(primitivo(1)/primitivo(0) == mu, "Baricentro")
    derivada = primitivo(2) - 2*mu*primitivo(1) + mu**2*primitivo(0)
    comprobar(derivada / Q(8, 9) == Q(8, 81), "Corrección de la norma")
    comprobar(a - Q(8, 9) == mu, "Término principal")
    comprobar(4*mu == Q(16, 9), "Coeficiente lineal")


def arctan_inverso(n, pares=12):
    """Encierra arctan(1/n) entre dos sumas parciales consecutivas."""
    inferior = sum(Q((-1)**i, (2*i+1)*n**(2*i+1)) for i in range(2*pares))
    superior = inferior + Q(1, (4*pares+1)*n**(4*pares+1))
    return inferior, superior


def cotas():
    a, b = arctan_inverso(5)
    c, d = arctan_inverso(239)
    # Identidad de Machin.
    pi_inf, pi_sup = 16*a-4*d, 16*b-4*c
    y_inf, y_sup = Q("1.57394022577797"), Q("1.57394022577799")
    comprobar(1 < pi_inf**2*2/9 - Q(1, 3), "Signo de la autocorrelación")
    comprobar(y_inf**3 < 32*pi_inf**2/81, "Extremo inferior de Y")
    comprobar(32*pi_sup**2/81 < y_sup**3, "Extremo superior de Y")
    coste_inf = 8/(81*y_sup) + y_inf**2/12
    coste_sup = 8/(81*y_inf) + y_sup**2/12
    inferior, superior = "0.2691910867592", "0.2691910867593"
    comprobar(Q(inferior) < coste_inf < coste_sup < Q(superior) < Q(8, 27),
              "Cotas finales")
    print(f"{inferior} < C < {superior} < 8/27")


if __name__ == "__main__":
    # Después de multiplicar las identidades por p², ambos lados son
    # polinomios de grado a lo sumo cuatro. Se prueban seis valores.
    for valor in (1, 2, 4, 7, 9, 10):
        momentos(Q(valor))
    norma()
    cotas()
