"""Controles finitos de Erdős 161. Ejecutar python -B -X utf8 verificar.py.

Python 3.10+ sin dependencias. Se toma t=n-k>=2. Los bits en cada testigo
corresponden, de menor a mayor peso, a los k-subconjuntos en orden lexicográfico.
Un bit 1 significa signo +1, un bit 0 significa signo -1. El color de un
t-subconjunto es el signo de su complemento.

Las máscaras se localizaron mediante programación entera (HiGHS a través de
SciPy, con órbitas de permutaciones en algunos casos). La aceptación de los
testigos y las exclusiones no dependen de la respuesta del optimizador.
Este programa también realiza una búsqueda exhaustiva propia en casos pequeños.
"""

from collections import Counter
from itertools import combinations, product
from math import comb


def exigir(condicion, detalle):
    if not condicion:
        raise AssertionError(detalle)


# Se omiten solo los tres pares descartados por la identidad de cuadrados.
TESTIGOS = {
    (4, 2): 0x31,
    (5, 2): 0x299,
    (6, 2): 0x6703,
    (7, 2): 0x13c05d,
    (8, 2): 0x4b4f4b1,
    (9, 2): 0x7b0a5e817,
    (10, 2): 0x1896c2f235c5,
    (11, 2): 0x7724311cdaf131,
    (12, 2): 0x3726ca55a66d0ca65,
    (5, 3): 0x313,
    (6, 3): 0x5c5c5,
    (7, 3): 0x1c961a6d9,
    (8, 3): 0xd095b83f16f20d,
    (9, 3): 0x3b323aaacaaa47a4f5171,
    (10, 3): 0x7325ea28cc4bb6c9d139a4d62ee4a5,
    (11, 3): 0x1682e74eb62d5547e46571a3f10361f13c65a6d265,
    (12, 3): 0x6b12a725f1078eeb86256c6c78f153655e9659634d2b4e1e8f266c1,
    (7, 4): 0x4d1c2a6b9,
    (8, 4): 0x1589a9cae1cd4d706b,
    (9, 4): 0x1c8d699989c2e3bd293af38138f65499,
    (10, 4): 0x1cc9712dcce6630ab97228fcb851cda991ed68aa2e469e534ceb4,
    (11, 4): 0x1f71232ab31495d7384c4d17973cc6ca912cbcf066f325d9d848db122eb25da398b2fab2294de4d6287,
    (12, 4): 0x295ca92375ee80726f413fa4f8232ceaafa03b97054f84e68d9e344eec17c3e81b92793d0d187633ae2b18bdf01d0bf25d9223b946786f21ce685d472b71,
    (8, 5): 0x1752b3b8913b1d,
    (10, 5): 0xea8a49a0bacadd4e4a6f616f62e4932869b636ea7c2751331959b4961703d7c,
    (11, 5): 0x314b6269d68eb85d472a2f2e850f3bc135d5ab03d8cac31b54e992ac9727ae8708f1cf4d3d293612e3b331c9a265d95c4cd971346e64ec8da761,
    (12, 5): 0x170b9faa81cd635be947628a1b87652f9628bae611d1f6c2c44e87be07ce48bbd34c6d13009fb6e52640e927f6dc9313898f343b7704dd5e442c78ef4c692b91cb299ea0a50eea8ef34b8d2c81f5611ee5aaccac1cb546a97b3907b4e7813365b6624b,
}


def objetivos(n, k):
    resultado = []
    for j in range(k + 1):
        cantidad = comb(n - j, k - j)
        resultado.append(1 if cantidad % 2 else (2 if 1 in resultado else 0))
    return tuple(resultado)


def grados(n, k, mascara):
    """Calcula cada grado sumando directamente sobre los bloques incidentes."""
    exigir(0 <= mascara < 1 << comb(n, k), "Longitud de máscara incorrecta")
    sumas = [Counter() for _ in range(k+1)]
    for i, bloque in enumerate(combinations(range(n), k)):
        signo = 1 if (mascara >> i) & 1 else -1
        for j in range(k+1):
            for cara in combinations(bloque, j):
                sumas[j][cara] += signo
    return sumas


def comprobar(n, k, mascara):
    """Verifica el perfil exacto en todos los niveles y el recuento en el dual."""
    objetivo = objetivos(n, k)
    sumas = grados(n, k, mascara)
    exigir(tuple(max(map(abs, fila.values())) for fila in sumas) == objetivo,
           ("Perfil incorrecto", n, k))
    universo = frozenset(range(n))
    dual = {universo.difference(bloque): 1 if mascara & (1 << i) else -1
            for i, bloque in enumerate(combinations(range(n), k))}
    comprobadas = 0
    for j, fila in enumerate(sumas):
        exigir(len(fila) == comb(n, j), "Cara sin comprobar")
        for cara, grado in fila.items():
            # Los t-conjuntos en el subconjunto de n-j puntos son precisamente
            # los disjuntos de la cara. Este recuento no utiliza la acumulación.
            inducido = sum(signo for t, signo in dual.items() if t.isdisjoint(cara))
            exigir(inducido == grado, ("Desacuerdo en el dual", n, k, cara))
            comprobadas += 1
    return comprobadas


def imposible(n, k):
    """Obstrucción exacta que no requiere recorrer las 2^binom(n,k) máscaras.

    Sean B y A las sumas de cuadrados de los grados de las (k-1)-caras y
    de las (t-1)-caras en el dual, respectivamente. B-A=(k-t)*binom(n,k).
    Al expandir los cuadrados, cada par de bloques distintos aporta igual
    en ambas sumas. Los pares diagonales aportan k y t. Se comprueba abajo
    para todos los tamaños de intersección posibles.
    """
    t = n - k
    for h in range(max(0, k-t), k+1):
        original = comb(h, k-1)
        dual = comb(t-k+h, t-1)
        exigir(original - dual == (k-t if h == k else 0), "Identidad de coeficientes")
    diferencia = (k-t) * comb(n, k)
    techo = comb(n, k-1) * objetivos(n, k)[k-1] ** 2
    if diferencia > techo:
        return True
    if diferencia != techo:
        return False

    # La igualdad obliga a A=0 y se anulan todos los grados del dual
    # de orden menor que t, sumando los grados de las extensiones.
    # Por inclusión-exclusión, para j<t también se anulan las sumas de
    # signos de bloques duales DISJUNTOS de cada j-cara. Si C_j es impar,
    # esa suma no puede ser cero.
    return any(comb(n-j, k-j) % 2 for j in range(min(t, k+1)))


def buscar(n, k):
    """Búsqueda binaria exacta sin usar los testigos precalculados."""
    bloques = list(map(frozenset, combinations(range(n), k)))
    limites = []
    for j, d in enumerate(objetivos(n, k)[:-1]):
        cantidad = comb(n-j, k-j)
        for cara in combinations(range(n), j):
            fila = sum(1 << i for i, bloque in enumerate(bloques) if bloque.issuperset(cara))
            limites.append((fila, (cantidad-d)//2, (cantidad+d)//2))

    def recorrer(mas, pendientes):
        while pendientes:
            antes = pendientes
            for fila, minimo, maximo in limites:
                positivos = (fila & mas).bit_count()
                libres = fila & pendientes
                posibles = positivos + libres.bit_count()
                if positivos > maximo or posibles < minimo:
                    return None
                if positivos == maximo:
                    pendientes ^= libres
                elif posibles == minimo:
                    mas |= libres
                    pendientes ^= libres
            if pendientes == antes:
                break
        if not pendientes:
            if all(a <= (fila & mas).bit_count() <= b for fila, a, b in limites):
                return mas
            return None
        bit = pendientes & -pendientes
        rama = recorrer(mas | bit, pendientes ^ bit)
        return rama if rama is not None else recorrer(mas, pendientes ^ bit)

    # Invertir todos los signos no cambia las discrepancias absolutas.
    return recorrer(1, (1 << len(bloques)) - 2)


def emparejamientos(puntos):
    if not puntos:
        yield ()
        return
    for i in range(1, len(puntos)):
        pareja = (puntos[0], puntos[i])
        for resto in emparejamientos(puntos[1:i] + puntos[i+1:]):
            yield (pareja,) + resto


def octaedros():
    """Prueba el cambio aditivo de grados para un movimiento de peso ±1.

    En una familia 0/1 es el cambio de incidencias. Al intercambiar dos
    colores codificados por signos, el cambio de la suma de signos es doble.
    """
    casos = incidencias = 0
    for k in range(1, 6):
        for l in range(1, k+1):
            fijos = tuple(range(2*l, k+l))
            # Se incluyen dos puntos que no están en ningún bloque del movimiento.
            n = k + l + 2
            for parejas in emparejamientos(tuple(range(2*l))):
                cambios = Counter()
                esperados = {}
                for bits in product((0, 1), repeat=l):
                    cara = tuple(sorted(par[e] for par, e in zip(parejas, bits)))
                    signo = (-1)**sum(bits)
                    esperados[cara] = signo
                    bloque = cara + fijos
                    for j in range(l+1):
                        for subcara in combinations(bloque, j):
                            cambios[subcara] += signo
                exigir(len(esperados) == 2**l, "Octaedro degenerado")
                for j in range(l+1):
                    for cara in combinations(range(n), j):
                        exigir(cambios[cara] == esperados.get(cara, 0), (k, l, parejas, cara))
                        incidencias += 1
                casos += 1
    print(f"Octaedros, {casos} movimientos y {incidencias} grados verificados")


def main():
    testigos = caras = busquedas = 0
    excepciones = []
    for k in range(1, 6):
        for n in range(k+2, 13):
            mascara = (1 << (n//2)) - 1 if k == 1 else TESTIGOS.get((n, k))
            exigir(imposible(n, k) == (mascara is None), ("Caso sin certificar", n, k))
            if mascara is None:
                excepciones.append((n, k))
            else:
                caras += comprobar(n, k, mascara)
                testigos += 1
            if k <= 2 or (k == 3 and n <= 11) or n <= 7 or (n, k) == (8, 5):
                encontrada = buscar(n, k)
                exigir((encontrada is None) == (mascara is None), ("Búsqueda", n, k))
                if encontrada is not None:
                    comprobar(n, k, encontrada)
                busquedas += 1
            if k >= 4:
                estado = "imposible" if mascara is None else "verificado"
                print(f"n={n}, k={k}, objetivos={objetivos(n, k)}, {estado}")

    exigir(excepciones == [(6, 4), (7, 5), (9, 5)], "Excepciones inesperadas")
    print(f"{testigos} testigos simultáneos, {caras} caras, {busquedas} búsquedas exactas")
    print("Excepciones certificadas (n,k)", excepciones)
    # Control negativo. Cambiar solo el primer bloque destruye el equilibrio.
    alterado = grados(12, 5, TESTIGOS[12, 5] ^ 1)
    exigir(abs(alterado[0][()]) == 2 > objetivos(12, 5)[0], "Faltó detectar la alteración")
    octaedros()
    print("Todos los controles finitos superados.")


if __name__ == "__main__":
    main()
