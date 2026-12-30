"""Comprobación de K = p^5 con los árboles de unico.py.

Ejecutar con python -B cinco.py (Python 3.8 o posterior).

La demostración de unico.md se aplica con los siguientes cambios.

* En el prefijo hay a lo sumo b + 5 hojas que piden factores impares.
  Los caminos de estas hojas cuestan hasta 2(b + 5)/(m - 1), los de las
  demás hasta 4/(m - 1), y las dos raíces hasta 2/(m - 1). Por tanto el
  coeficiente 2b + 16 sigue dentro del 2b + 18 usado en el programa.
* El árbol impar pide a lo sumo cuatro copias de p, pues al pedir cinco
  su contribución a la abundancia sería al menos dos. Así 1 <= d <= 5.
  En cualquier etapa mezcla a lo sumo cuatro hojas pendientes mayores
  que p, porque su producto es menor que p^5. Se usa e = 5 en impar().
* No cambia la prueba del cierre par. Se incluyen en b todas las copias
  de p aún disponibles. El programa ensaya todas las configuraciones que
  hayan pasado el árbol impar, sin indicar de antemano el valor de p.

El caso ya conocido se reproduce sin usar tablas ni certificados externos.
"""

from math import prod

from unico import Busqueda, candidato, exponente, raiz, siguientes, subconjuntos


def raiz_entera(n, d):
    """Para d = 5 se aplica Newton entero desde una cota superior.

    La media de t, t, t, t y n/t^4 es al menos la raíz quinta de n.
    Redondear hacia abajo preserva la cota superior sobre su parte entera.
    Mientras t^5 > n la iteración disminuye estrictamente.
    """
    if d < 5:
        return raiz(n, d)
    if n < 2:
        return n
    t = 2 ** ((n.bit_length() + 4) // 5)
    while True:
        siguiente = (4 * t + n // (t ** 4)) // 5
        if siguiente >= t:
            return t
        t = siguiente


class Quinta(Busqueda):
    def prefijo(self, simples=(), puntas=(), N=1, M=2):
        """Genera los prefijos anteriores a p y prueba N*C/M < p^d < C."""
        self.prefijos += 1
        ultimo = simples[-1] if simples else 1
        U = 1 + (2 * len(puntas) + 18) * M // (M - N)
        self.cota = max(self.cota, U)
        if U <= ultimo:
            return
        inicio = max(ultimo, N // (M - N))
        for z, nuevas, _, g in siguientes(puntas, 1, 0, inicio, U):
            self.prefijo(simples + (z,), nuevas, N * 2 ** g, 2 * prod(nuevas))
        for D, elegidas, libres in subconjuntos(puntas):
            for d in range(1, 6):
                h = exponente(D, ultimo ** d)
                C = D * 2 ** h
                maximo = (U ** d * M - 1) // N
                while C <= maximo:
                    primero = max(ultimo, raiz_entera(C * N // M, d)) + 1
                    fin = min(U, raiz_entera(C - 1, d))
                    for p in range(primero | 1, fin + 1, 2):
                        if not candidato(p):
                            continue
                        self.casillas[d] += 1
                        self.primos.add(p)
                        Q = p ** 5 + 1
                        P = C * p ** (5 - d)
                        for grandes in self.impar(p, 5, Q, elegidas, 5 - d, h, P):
                            self.validos[p, 5] += 1
                            self.completos.append((simples, grandes, p, 5, d,
                                                   libres, N * 2 ** h,
                                                   2 * prod(libres) * p ** d))
                    h += 1
                    C *= 2


def main():
    b = Quinta()
    b.prefijo()
    print("Prefijos:", b.prefijos)
    print("Cota máxima:", b.cota)
    print("Casos tras la criba para d = 1, 2, 3, 4, 5:",
          [b.casillas[d] for d in range(1, 6)])
    print("Bases distintas tras la criba:", len(b.primos))
    print("Nodos del árbol impar:", b.arboles[5])
    print("Configuraciones impares:", len(b.completos), flush=True)
    for entrada in b.completos:
        simples, grandes, p, e, d, libres, N, M = entrada
        bloques = simples + grandes + (p ** e,)
        if 2 * prod(bloques) * N != M * prod(x + 1 for x in bloques):
            raise ArithmeticError("El índice de la configuración no coincide.")
        print("Configuración (prefijo, grandes, p, e, d, libres, N, M):", entrada,
              flush=True)
        b.par(*entrada)
    print("Nodos del árbol par:", sum(b.pares.values()))
    print("Cierres:", b.soluciones)
    if b.soluciones:
        raise ArithmeticError("Revisar las configuraciones que alcanzan el cierre.")


if __name__ == "__main__":
    main()
