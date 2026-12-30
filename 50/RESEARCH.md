# Erdős 50 · Derivada de la distribución de los cocientes de Euler

Selección del 30 de diciembre de 2026. La [ficha oficial de trabajo](https://erdosproblemaday.com/problem/50) y [teorth/erdosproblems](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L946-L960) señalan 250 dólares y estado abierto. El enunciado matemático pregunta si existe algún punto en el que la función de distribución de $\varphi(n)/n$ tenga derivada finita estrictamente positiva. La singularidad casi por todas partes, ya conocida, deja abierta la posibilidad de puntos excepcionales.

## Desarrollo y resultado propuesto

La pregunta sobre la derivada finita positiva permanece abierta. Se considera la distribución usual, extendida por 0 a la izquierda de 0 y por 1 a la derecha de 1. Los extremos no pueden tener derivada bilateral positiva en esa extensión. Para el enfoque lateral se consultó también el [dictamen sobre los extremos y el criterio de corte finito](https://erdosproblemaday.com/submission/igke05).

En el interior sea $\mu$ la ley de $S=\sum_p B_p\log(p/(p-1))$ con $B_p$ independientes de media $1/p$ y valores en $\{0,1\}$. La función de distribución del enunciado es la de $e^{-S}$. Las siguientes notas forman un único trabajo parcial.

1. [Coste de salida](SALIDAS.md). Para conjuntos acotados de puntos con ambas pendientes locales en una tolerancia relativa fija suficientemente pequeña, con pendientes de referencia en la misma banda diádica y escala inicial común, demostramos la convergencia de $\int_1^\infty t^{3/5}\mu(A_{\exp(-t)})\,dt$. En particular la medida de Hausdorff con calibre $h(\log(1/h))^{8/5}$ se anula en el conjunto de derivadas finitas positivas.
2. [Cocientes de logaritmos de primos](COCIENTES.md). Las secciones 1 a 4 y 7.1 a 7.2 dan la ley necesaria para la primera nota. En particular se permiten pasos dobles. La convergencia bilateral para esos patrones se prueba sobre soportes compactos interiores. La nota también deduce condiciones sobre el producto y la entropía de los prefijos en un punto hipotético de derivada positiva finita.
3. [Construcción por cadenas](construccion.md). En sentido complementario, para cualquier intervalo abierto de longitud $h$ en un compacto interior se obtiene una masa de al menos una constante positiva multiplicada por $h/(\log(1/h))^{11/3}$. El argumento es independiente del de salidas.

## Antecedentes contrastados

* El [dictamen del trabajo de Italiano](https://erdosproblemaday.com/submission/chd8y6) se refiere a la cota inferior con exponente 5. Consultamos también su [prueba de ganancia de potencia](https://github.com/tanoy2k/erdos-50-partial-bounds/blob/8f16040/proofs/power_gain.md), que da $1+\delta$ para entornos con $\delta>0$ sin fijar y $1+\delta/2$ para el calibre. Allí están el planteamiento por estratos, la ampliación de radios y el registro de las salidas. Las nuevas estimaciones se basan en transportar la ley de varios primos a esas salidas, con una ponderación en todas las escalas y una función de coste racional.
* El [trabajo de Moreno Ruiz](https://erdosproblemaday.com/submission/daa4ll) estudia entornos con hipótesis superiores. La estimación de esta propuesta exige también cotas inferiores coordinadas. Se revisaron las demás entregas enlazadas desde la ficha y las [notas de Left to Solve](https://lefttosolve.com/p/Erdos50.erdos_50.R3.H1).
* [Cassidy y colaboradores](https://github.com/eliottcassidy2000/math/blob/3f4fdb4cb9f0c7f2c78e2a272740fc42e969cf88/05-knowledge/results/erdos50_finite_mesh_information_and_derivative_gauge_erdos_20261211.md) estudian la información finita y los calibres. Para los criterios de tangencia y la dependencia de los primos se consultaron también el [texto corregido de Zhu](https://github.com/vzhu08/math-results/blob/main/results/totient-tangents/README.md) y los antecedentes precisados en la sección 6 de la nota de cocientes.
* El [apéndice sobre dos pasos de Cassidy](https://github.com/eliottcassidy2000/math/blob/main/05-knowledge/results/erdos50_two_step_almost_all_prime_renewal_20261211.md) obtiene exponente 4,53 en la cota inferior. La modificación consiste en conservar información de la escala anterior en todas las transiciones y usar el tamaño de los conjuntos excepcionales.
* Las estimaciones sobre primos proceden de [Guth y Maynard, corolarios 1.3 y 1.4](https://arxiv.org/pdf/2405.20552) y [Gafni y Tao, versión 1](https://arxiv.org/pdf/2505.24017v1). En cada aplicación se explicitan los márgenes de los exponentes.

La búsqueda realizada hasta el 30 de diciembre de 2026 no localizó una solución completa convincente ni los dos exponentes anteriores para estas afirmaciones. La prioridad queda sujeta a revisión.

## Intentos y verificación

El intento de obtener una contradicción a partir de un prefijo de masa comparable con la ventana falla si la masa se reparte entre muchos prefijos ligeros. Iterar una deconvolución manteniendo siempre la resolución final exigiría recuentos en intervalos demasiado cortos. En su lugar se transfirió la estimación de una banda a la siguiente cambiando la resolución. Para un solo salto se necesita el resultado uniforme sobre primos. Con dos se pueden muestrear los intervalos excepcionales y controlar las dos desigualdades. La cota inferior por sí sola resultaba insuficiente para integrar una derivada de signo variable en el transporte a las salidas.

En el coste de salida se exploraron primero funciones polinómicas y aproximaciones lineales por tramos. La selección de la función racional fue experimental. Con cuatro pasos de un solo primo ya se obtenía el exponente $3/2$. El peso inferior racional de los pasos dobles permite llegar a $8/5$ con cuatro pasos en total. El cálculo final prescinde del optimizador.

~~~text
python -I -B coste.py
python -I -B construccion.py
~~~

El [primer programa](coste.py) certifica con fracciones el margen de Jensen superior a 4964 millonésimas y las identidades de polinomios. Al final evalúa en coma flotante las constantes de la nota de cocientes a título orientativo. El [segundo](construccion.py) certifica con enteros y fracciones 849 tipos y 512199 transiciones, con razón de renovación al menos 1,004399. Los programas verifican las partes finitas. Los pasos de análisis requieren las pruebas escritas. Agentes de IA separados contrastaron las hipótesis, buscaron errores de uniformidad y de frontera y recalcularon las constantes. Es una revisión interna, sin formalización en Lean.

## Bloqueo y siguiente paso

Para un único punto con derivada positiva la masa de su entorno de radio $\exp(-t)$ sería del orden de $\exp(-t)$. Esa tasa cumple holgadamente el criterio integral. La cota inferior de las cadenas también es compatible con tal punto. En la vía local, si los dos exponentes relativos son inferiores a $1/2$, el intervalo aritmético puede contener menos de una unidad de longitud y el argumento de separación deja de controlar el muestreo.

Un paso concreto sería separar, en la ley condicional de la ventana, los prefijos cuyo mayor primo es menor que $T^{1/2}$ y comparar su contribución en dos subintervalos disjuntos de la ventana. Habría que controlar la suma ponderada de aciertos de muchos prefijos, incluso si cada uno aporta individualmente una fracción despreciable. Las estimaciones actuales no proporcionan ese control.
