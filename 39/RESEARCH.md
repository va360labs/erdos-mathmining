# Erdős 39 · Regularidad y crecimiento de una sucesión de Sidon

## Problema

Un conjunto de Sidon tiene todas las sumas de dos elementos distintas salvo el orden, incluyendo las sumas de un elemento consigo mismo. Para $A\subseteq\mathbb N$ sea $A(X)=|A\cap[1,X]|$. Se pregunta si existe un **único** conjunto de Sidon infinito tal que para todo $\varepsilon>0$ se cumpla

$$
A(X)\gg_\varepsilon X^{1/2-\varepsilon}
$$

para todo $X$ suficientemente grande. Una sucesión distinta para cada exponente o una cota solo a lo largo de una subsucesión de escalas no bastarían. El [tablero](https://erdosproblemaday.com/problem/39) y [teorth](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L743-L757) lo dan abierto con premio de 500 dólares. Consulta del 30 de diciembre de 2026.

**Resultado parcial.** Estudiamos el exponente $c=\sqrt2-1$ desde dos perspectivas. Construimos sucesiones con recuento prescrito y estudiamos un impedimento para superar ese exponente con determinados productos. La existencia pedida sigue abierta.

## Qué se obtiene

**Recuento en todas las escalas.** La [prueba por capas](capas.md) propone, para cada racional fijo $0<\beta\le1$, una sucesión de Sidon con

$$
A(X)=\frac{X^c}{(\log_2 X)^{7\sqrt2-9}(\log_2\log_2 X)^\beta}
\left(1+O_\beta((\log_2\log_2 X)^{-5\beta})\right).
$$

En particular se prescribe un equivalente, incluido su coeficiente. Se da otra sucesión con

$$
A(X)=X^{2/5}+O(X^{27/80}),
$$

lo que garantiza marcas en intervalos de longitud $C X^{15/16}$ desde cada $X$ suficientemente grande, para alguna constante $C$. La regla determinista tiene tiempo polinómico en el valor de $X$, con exponente demasiado grande para una generación práctica.

**Restricción para un método de construcción.** La [prueba de dimensión](prefijos.md) trata productos bilineales simétricos sin divisores de cero en espacios crecientes. Si los productos entre vectores distintos de una base adaptada pertenecen individualmente a bloques independientes de dimensiones a lo sumo $d$, salvo una fracción que tiende a cero, el cociente entre dimensión de salida y dimensión de entrada tiene límite superior al menos

$$
\lambda_d=\left(1-\frac1{2\sum_{j=1}^d(2j-1)^{-1}}\right)^{-1/2}.
$$

Con la hipótesis explícita de coste de codificación del apartado 2 de esa prueba, el exponente inferior del recuento queda acotado por $1/(1+\lambda_d)$. Para $d=1$ es precisamente $c$. También se determina el mínimo del límite superior de colores por vértice en los prefijos de una coloración propia del grafo completo numerable. Es $\sqrt2$. La construcción de colores no produce por sí sola un producto sin divisores de cero.

## Antecedentes y diferencias

* Ruzsa obtuvo el exponente $c$ en 1998. Véanse [su revisión](https://doi.org/10.1112/jlms.70702) y la [construcción de Cilleruelo](https://arxiv.org/abs/1209.0326). La parte positiva usa la idea de las congruencias compatibles de Cilleruelo y Ruzsa.
* [Koch, versión 2 del 27 de diciembre](https://doi.org/10.5281/zenodo.25692409) ya obtiene orden de magnitud $X^c/(\log X)^{7\sqrt2-9}$ y completa las diferencias. Reutilizamos su discrepancia y su criba de colisiones. Las capas consecutivas, su tratamiento en los bordes, la selección por intervalos y la elección determinista de los bits dan el control de regularidad que buscamos. Se pierde un factor de logaritmo iterado frente al tamaño de Koch. No se mejora la potencia $c$, no se cubre $\beta=0$ y no se pretende completar las diferencias.
* La [nota del hilo 1350](https://github.com/1337isnot1337/solved-conjectures/blob/7dcffbfe2d13cb146f2d1e66bafde13cde425d94/research/erdos-39-infinite-sidon/FILTERED.md) ya obtiene un exceso de dimensión de orden raíz para productos generales. Nuestra cota es lineal en la clase con bloques de dimensión acotada. [5QEPRG](https://erdosproblemaday.com/submission/5qeprg) estudia una parábola sobre un cuerpo y admite dominios dispersos. La presente cota presupone prefijos completos del dominio.
* Se revisaron las entregas [CMFZ1O](https://erdosproblemaday.com/submission/cmfz1o) sobre gramáticas, [PLPLEU](https://erdosproblemaday.com/submission/plpleu) sobre tramos finitos y [5VBMBW](https://erdosproblemaday.com/submission/5vbmbw) sobre resultados clásicos. También se consultaron arXiv, GitHub y DataCite. La búsqueda no acredita prioridad absoluta.

## Intentos y preguntas pendientes

El primer intento proyectaba los coeficientes del producto ordinario de polinomios. En dimensión terminal $N$ la proyección debe ser inyectiva sobre todos los polinomios de grado menor que $N$, por multiplicación por uno. Se necesitan entonces $2m-1$ dimensiones de salida para prefijos $m\le N/2$. El recuento de rangos de un solo cociente tampoco mejoró la cota anterior. Pasamos a contar los grados de cada bloque simultáneamente en todos los prefijos. La suma de los pesos de incidencias obliga a pagar por las dimensiones que llegan tarde.

Para avanzar en el problema general quedan dos obstáculos. En las capas, al subir $a$ por encima de $c$, el término $a+2a^2/(1-a)-1$ se vuelve positivo. El control de las parejas mediante la media deja de garantizar que sobrevivan suficientes marcas. En la otra vía queda abierta la construcción de un producto con exceso sublineal sin restricciones de bloques, junto con una codificación que controle los acarreos en todas las escalas.

## Comprobaciones

Con Python 3.10 o posterior y solo la biblioteca estándar, desde este directorio,

```text
python -B -I -X utf8 controles.py
python -B -I -X utf8 colores.py
```

* [controles.py](controles.py) comprueba las identidades de exponentes, 256 ejemplos con parámetros reducidos y dos casos de borrado, uno con la misma diferencia 2106 en dos capas. También compara la selección entera con el déficit máximo en 279936 casos y prueba la truncación de las esperanzas condicionales en un árbol de 14 bits con sucesos artificiales.
* [colores.py](colores.py) calcula fechas exactas en $\mathbb Q(\sqrt2)$ y acota los grados por lote en tres prefijos. El mayor tiene 1024 vértices y 523776 aristas.

Estos controles finitos son auxiliares. No ejecutan la regla determinista a escala asintótica ni la coloración infinita. Las pruebas están en los dos textos matemáticos.

Valentín Ayesa encargó y autorizó la investigación y su envío. OpenAI Codex (GPT-6) desarrolló los argumentos, la redacción y los experimentos. Otras instancias de GPT-6 efectuaron revisiones adversariales. No se declara verificación matemática humana ni formalización en Lean.
