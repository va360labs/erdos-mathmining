"""Controles finitos independientes para Erdős 711(i), Python 3.10+.

Ejecutar con python -B -X utf8 verificar.py. Solo biblioteca estándar.
Se cuentan H enteros m+1,...,m+H. En la notación de intervalo abierto
corresponden a (m,m+H+1). Se usa aritmética exacta, también con -O.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial, isqrt, lcm, prod


def exigir(condicion, detalle):
    if not condicion:
        raise AssertionError(detalle)


def primos(n):
    return tuple(p for p in range(2, n + 1)
                 if all(p % q for q in range(2, isqrt(p) + 1)))


def union(mascaras):
    resultado = 0
    for mascara in mascaras:
        resultado |= mascara
    return resultado


def fallo_hall(vecinos):
    """Devuelve un testigo de Hall o comprueba un emparejamiento saturante.

    Cada máscara es el conjunto de posiciones divisibles por un módulo.
    Los bits de las posiciones tienen índices x-1.
    """
    titular = {}

    def aumentar(k, vistos):
        if k in vistos:
            return False
        vistos.add(k)
        libres = vecinos[k]
        while libres:
            bit = libres & -libres
            libres ^= bit
            if bit not in titular or aumentar(titular[bit], vistos):
                titular[bit] = k
                return True
        return False

    for k in range(len(vecinos)):
        vistos = set()
        if not aumentar(k, vistos):
            cobertura = union(vecinos[i] for i in vistos)
            exigir(cobertura.bit_count() < len(vistos), "Testigo de Hall inválido")
            return tuple(sorted(vistos))
    exigir(sorted(titular.values()) == list(range(len(vecinos))), "Emparejamiento incompleto")
    exigir(all(vecinos[i] & bit for bit, i in titular.items()), "Arista inválida")
    return ()


def minimo_hall(vecinos):
    """Búsqueda exhaustiva por cardinalidad, independiente del emparejamiento."""
    for r in range(1, len(vecinos) + 1):
        for indices in combinations(range(len(vecinos)), r):
            if union(vecinos[k] for k in indices).bit_count() < r:
                return indices
    return ()


def posiciones(m, h, p):
    # La expresión da un inicio entre 1 y p, incluso si p divide m.
    return range(p - m % p, h + 1, p)


def verificar_marcas(m, n, h, obstruccion, s, b, repetir=False):
    """Marca grupos de b primos nuevos, con y sin repetición de posiciones."""
    nivel = h // n
    exigir(nivel >= 1 and b >= 1 and s <= len(obstruccion), "Parámetros de las marcas")
    listas = {}
    for p in obstruccion:
        xs = posiciones(m, h, p)
        exigir(len(xs) >= nivel, "Vecindad demasiado pequeña")
        for x in xs:
            listas.setdefault(x, []).append(p)
    exigir(len(listas) < len(obstruccion), "La familia elegida no es una obstrucción")

    marcas = []
    usados = set()
    for x in sorted(listas):
        nuevos = [p for p in listas[x] if p not in usados]
        for i in range(0, len(nuevos)-b+1, b):
            grupo = tuple(nuevos[i:i+b])
            marcas.append((x, grupo))
            usados.update(grupo)
            if not repetir:
                break

    exigir(len(usados) == b * len(marcas), "Se repite algún primo")
    exigir(all(1 <= x <= h and len(grupo) == b and all((m + x) % p == 0 for p in grupo)
               for x, grupo in marcas), "Marca inválida")
    if repetir:
        exigir(all(len(set(ps) - usados) < b for ps in listas.values()), "Marcado incompleto")
        faltan = len(obstruccion) - len(usados)
        exigir(nivel * faltan <= (b - 1) * len(listas), "Demasiados primos sin marcar")
        if nivel >= 4*b:
            exigir(4 * len(usados) >= 3 * s, "Se incumplen los tres cuartos")
    else:
        exigir(len({x for x, _ in marcas}) == len(marcas), "Posición repetida")
    exigir(2 * nivel * len(usados) >= s * (nivel - 2 * b), "Insuficientes marcas")
    return len(listas), len(usados)


def comprobar_soporte(n, periodo, ps, modulos, tabla, malos):
    """Minimiza el número de primos de la unión de los factores de los módulos.

    Para un soporte permitido basta probar toda la familia de módulos que
    únicamente usan esos primos. Si falla alguna subfamilia, falla la entera.
    """
    soportes = {k: {p for p in ps if k % p == 0} for k in modulos}
    for r in range(1, len(ps) + 1):
        for permitidos in combinations(ps, r):
            seleccion = [k for k in modulos if soportes[k].issubset(permitidos)]
            for m in sorted(malos):
                vecinos = tuple(tabla[k][m % k] for k in seleccion)
                indices = fallo_hall(vecinos)
                if not indices:
                    continue
                ds = [seleccion[i] for i in indices]
                exigir(set().union(*(soportes[k] for k in ds)) == set(permitidos),
                       "Se había omitido un soporte más pequeño")
                q = lcm(*ds)
                exigir(periodo % q == 0 and q <= n**r, "Periodo de un soporte")
                exigir(all(i in malos for i in range(m % q, periodo, q)), "Clase general")
                exigir(Fraction(len(malos), periodo) >= Fraction(1, q) >= Fraction(1, n**r),
                       "Densidad general insuficiente")
                return r
    raise AssertionError("Ningún soporte explica el fallo general")


def periodos():
    total = fallos = fallos_p = parciales = parametros = positivos = 0
    marcas = marcas_no_vacias = 0
    distribucion = Counter()
    generales = Counter()
    for n in range(2, 11):
        modulos = tuple(range(1, n + 1))
        ps = primos(n)
        periodo = lcm(*modulos)
        periodo_p = prod(ps)
        exigir(periodo % periodo_p == 0, "Periodos incompatibles")
        for h in range(1, 2 * n + 2):
            parametros += 1
            # Se tabulan los residuos sin resolver congruencias simultáneas.
            tabla = {k: tuple(sum(1 << (x - 1) for x in range(1, h + 1)
                                  if (r + x) % k == 0) for r in range(k))
                     for k in modulos}
            malos = {}
            for m in range(periodo_p):
                vecinos = tuple(tabla[p][m % p] for p in ps)
                indices = minimo_hall(vecinos)
                exigir(bool(indices) == bool(fallo_hall(vecinos)), "Desacuerdo para los primos")
                if indices:
                    malos[m] = tuple(ps[i] for i in indices)
            todos_malos = set()
            for m in range(periodo):
                vecinos = tuple(tabla[k][m % k] for k in modulos)
                falla = bool(fallo_hall(vecinos))
                if n <= 6:
                    exigir(falla == bool(minimo_hall(vecinos)), "Desacuerdo para todos los módulos")
                falla_p = m % periodo_p in malos
                exigir(not falla_p or falla, "El fallo primo no se conserva")
                if falla:
                    todos_malos.add(m)
                total += 1
                fallos += falla
                fallos_p += falla_p
                parciales += falla and not falla_p
            if todos_malos:
                s_gral = comprobar_soporte(n, periodo, ps, modulos, tabla, todos_malos)
                generales[s_gral] += 1
            if not malos:
                continue
            # s se elige sobre TODOS los inicios del periodo, no en cada fila.
            inicio = min(malos, key=lambda a: len(malos[a]))
            testigo = malos[inicio]
            s = len(testigo)
            exigir(s_gral <= s, "El soporte mínimo general no puede superar al primo")
            distribucion[s] += 1
            q = prod(testigo)
            clase = range(inicio % q, periodo_p, q)
            exigir(all(m in malos for m in clase), "No se propagó la obstrucción")
            exigir(len(clase) * q == periodo_p, "Tamaño de clase incorrecto")
            exigir(Fraction(len(malos), periodo_p) >= Fraction(1, q) >= Fraction(1, n ** s),
                   ("Densidad insuficiente", n, h, s))
            if h >= n:
                positivos += 1
                for m, familia in malos.items():
                    _, r = verificar_marcas(m, n, h, familia, s, 1)
                    verificar_marcas(m, n, h, familia, s, 1, repetir=True)
                    marcas += 1
                    marcas_no_vacias += r > 0
                print(f"n={n}, H={h}, periodo primo={periodo_p}, malos={len(malos)}, s={s}")

    exigir(fallos_p > 0 and parciales > 0 and marcas == marcas_no_vacias > 0, "Control vacío")
    print(f"Periodos completos, {parametros} pares (n,H), {total} ternas (n,H,m)")
    print(f"Fallos en todos los módulos {fallos}, de ellos {fallos_p} también en primos "
          f"y {parciales} solo al incluir otros módulos")
    print(f"Distribución de s entre los pares con fallo primo {dict(sorted(distribucion.items()))}")
    print(f"Distribución del soporte mínimo general {dict(sorted(generales.items()))}")
    print(f"Con H al menos n, {positivos} pares con fallo primo y {marcas} controles de marcas "
          "en sus periodos primos")


def ejemplo_positivo():
    """Un testigo construido fuera de los periodos pequeños, con H=3n.

    A consta de los cinco dígitos 0 o 1 en base 4. Para a en A y b en 2A se
    propone p=Q+6(a-b), con primera posición X+6b. La segunda posición es
    X+Q+6a y la tercera X+2Q+6(2a-b), de modo que muchas coinciden.
    """
    a_s = tuple(sum(v * 4**i for i, v in enumerate(digitos))
                for digitos in product((0, 1), repeat=5))
    q, x0 = 30 * 4**5 + 1, 18 * 4**5
    n = q + 6 * max(a_s)
    h = 3 * n
    ps = set(primos(n))
    familia = {}
    for a, c in product(a_s, repeat=2):
        b = 2 * c
        p = q + 6 * (a - b)
        if p in ps:
            exigir(p not in familia, "Se ha repetido una dirección")
            familia[p] = x0 + 6 * b

    # Se materializa un único inicio compatible. No se recorre el periodo grande.
    m, periodo = 0, 1
    for p, x in familia.items():
        m += periodo * ((-x - m) * pow(periodo, -1, p) % p)
        periodo *= p
    exigir(0 <= m < periodo, "Representante fuera de rango")
    for p, x in familia.items():
        exigir(tuple(posiciones(m, h, p)) == (x, x+p, x+2*p), "Progresión incorrecta")

    # El tamaño de este testigo acota s por arriba. Dado que aquí L=3 y b=1,
    # comprobar con ese tamaño es más exigente que hacerlo con el mínimo global.
    u, r = verificar_marcas(m, n, h, familia, len(familia), 1)
    _, r1 = verificar_marcas(m, n, h, familia, len(familia), 1, repetir=True)
    _, r2 = verificar_marcas(m, n, h, familia, len(familia), 2, repetir=True)
    exigir((n, len(familia), u) == (32767, 297, 224), "Ejemplo inesperado")
    print(f"Ejemplo no trivial n={n}, H={h}, {len(familia)} primos en {u} posiciones, "
          f"{r} marcados frente al umbral {Fraction(len(familia), 6)}")
    print(f"Con repetición de posición, {r1} marcados para b=1 y {r2} para b=2")


def grupos_disjuntos(restantes, b, j):
    if j == 0:
        yield ()
        return
    for elegidos in combinations(restantes, b):
        otros = tuple(p for p in restantes if p not in elegidos)
        for sufijo in grupos_disjuntos(otros, b, j - 1):
            yield (elegidos,) + sufijo


def conteo(n, h, b, j, inicio, longitud, repetir=False):
    ps = primos(n)
    r = b * j
    exigir(r <= len(ps) and j <= h, "Prueba sin asignaciones posibles")
    # Primera vía. Se recorre cada m y se enumeran las asignaciones que sí cumple.
    # Se distinguen los órdenes de las posiciones, nunca el orden dentro de un grupo.
    frecuencia = Counter()
    for m in range(inicio, inicio + longitud):
        posibles = []
        for x in range(1, h + 1):
            divisores = tuple(p for p in ps if (m + x) % p == 0)
            posibles.extend((x, grupo) for grupo in combinations(divisores, b))
        for asignacion in permutations(posibles, j):
            if not repetir and len({x for x, grupo in asignacion}) != j:
                continue
            if len({p for x, grupo in asignacion for p in grupo}) != r:
                continue
            frecuencia[asignacion] += 1

    # Segunda vía. Se recorren también las asignaciones con frecuencia cero.
    elegibles = suma = ausentes = 0
    cota_sumada = Fraction(0)
    for grupos in grupos_disjuntos(ps, b, j):
        q = prod(prod(grupo) for grupo in grupos)
        limite = Fraction(longitud, q) + 1
        rango = range(1, h + 1)
        posiciones_j = product(rango, repeat=j) if repetir else permutations(rango, j)
        for xs in posiciones_j:
            clave = tuple(zip(xs, grupos))
            cuenta = frecuencia.pop(clave, 0)
            exigir(cuenta <= limite, ("Exceso en una elección", clave, cuenta, limite))
            exigir(longitud // q <= cuenta <= (longitud + q - 1) // q,
                   "Recuento fuera del intervalo entre suelo y techo")
            if longitud >= n**r:
                exigir(cuenta * q <= 2 * longitud, "Cota larga por elección")
            suma += cuenta
            ausentes += cuenta == 0
            elegibles += 1
            cota_sumada += limite
    armonica = sum(Fraction(1, p) for p in ps)
    global_ = (longitud + n**r) * (h * armonica**b / factorial(b))**j
    exigir(not frecuencia and 0 < suma <= cota_sumada <= global_, "Desacuerdo global")
    if longitud >= n**r:
        exigir(suma <= 2 * longitud * (h * armonica**b / factorial(b))**j, "Cota larga")
    if longitud == 2:
        exigir(0 < ausentes < elegibles, "Falta el caso de frecuencia cero")
    num_posiciones = h**j if repetir else factorial(h) // factorial(h-j)
    teoricas = (num_posiciones * factorial(len(ps))
                // (factorial(len(ps)-r) * factorial(b)**j))
    exigir(elegibles == teoricas, "Faltan asignaciones")
    modalidad = "permitida" if repetir else "excluida"
    print(f"n={n}, H={h}, b={b}, j={j}, M={inicio}, T={longitud}, repetición {modalidad}, "
          f"{elegibles} elecciones, suma={suma}, techo de la cota={-(-global_ // 1)}")
    return elegibles, suma


def conteos_trasladados():
    ensayos = (
        (7, 6, 1, 2, 77, 601),
        (7, 8, 2, 2, 203, 2),
        (7, 8, 2, 2, 313, 5000),
        (11, 9, 2, 2, 4097, 2000),
        (13, 7, 3, 2, 1_234_567, 31_001),
        (13, 8, 2, 3, 713, 31_050),
    )
    resultados = [conteo(*fila) for fila in ensayos]
    print(f"Total {sum(a for a, _ in resultados)} elecciones y {sum(b for _, b in resultados)} "
          "incidencias de inicios")
    con_repeticion = [conteo(*fila, repetir=True) for fila in ensayos]
    exigir(all(c > a and d > b for (a, b), (c, d) in zip(resultados, con_repeticion)),
           "No se recorrieron posiciones repetidas")
    print(f"Con repetición permitida, {sum(a for a, _ in con_repeticion)} elecciones "
          f"y {sum(b for _, b in con_repeticion)} incidencias de inicios")

    # Las posiciones 1 y 3 comparten el primo 2. La condición tiene periodo
    # mcm(6,10)=30 y no 6*10=60. La cota que cuenta el primo repetido es falsa.
    inicio, longitud = 101, 3000
    observados = sum((m + 1) % 6 == 0 and (m + 3) % 10 == 0
                     for m in range(inicio, inicio + longitud))
    falsa = Fraction(longitud, 6 * 10) + 1
    exigir(observados == 100 > falsa == 51, "Falló el control de primo repetido")
    print(f"Primo 2 reutilizado, {observados} apariciones frente a la cota falsa {falsa}")


if __name__ == "__main__":
    periodos()
    ejemplo_positivo()
    conteos_trasladados()
    print("Todos los controles finitos superados.")
