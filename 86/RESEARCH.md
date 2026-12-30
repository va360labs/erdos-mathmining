# Investigación del problema 86 de Erdős

## Estado al 30 de diciembre de 2026

El [catálogo de Erdős Problem a Day](https://erdosproblemaday.com/problem/86) y la [base comunitaria de teorth](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml) mantienen abierta la pregunta de si la densidad máxima de aristas de un subgrafo del hipercubo sin ciclos de longitud cuatro tiende a $1/2$. El catálogo recoge un premio de 100 dólares. [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/86.lean) proporciona la formulación en Lean.

**Resultado parcial.** [PRUEBA.md](PRUEBA.md) aplica una extracción de subespacios comunes y privados a direcciones que dependen de listas de cuadráticas sobre el cuerpo de dos elementos. [APENDICE.md](APENDICE.md) trata listas de cúbicas y mediante un resultado previo de Haramaty y Shpilka incluye todas las direcciones cuyo indicador tiene grado a lo sumo cuatro. En esas clases se obtiene el límite $1/2$, también bajo una fracción de cambios que tiende a cero. La prueba es teórica, sin búsqueda computacional en sus premisas.

Quedan sin resolver el límite sin restricciones y la posibilidad de generalizar la extracción a todos los grados fijos. No hay demostración formal en Lean de los resultados de esta nota ni revisión por matemáticos humanos. La búsqueda de antecedentes no garantiza prioridad.

## Antecedentes y elección del método

- [Zhou y colaboradores](https://arxiv.org/abs/2611.27284) obtienen una cota general menor que 0,59088405 y valores exactos en las dimensiones siete y ocho. La cuestión general permanece abierta.
- [Blair](https://github.com/derekblair/math-proofs/pull/293) estudia barreras para las reglas afines y cuadráticas, las funciones de pocas paridades y la estabilidad bajo modificaciones. [Peng](https://hexagonmath.org/pdf/2612.01960v1) obtiene el error óptimo de orden inverso de la raíz de la dimensión para reglas cuadráticas y exhibe en su proposición 1.5 el fallo de la correlación no positiva para reglas cúbicas. El objetivo aquí es extender el límite a una clase mayor, sin mejorar su tasa para cuadráticas.
- Se contrastaron las entregas del [problema 86](https://erdosproblemaday.com/problem/86), incluidas las [cotas para coloraciones de dos colores](https://erdosproblemaday.com/submission/qv8p8v), las [restricciones aritméticas en configuraciones frustradas](https://erdosproblemaday.com/submission/lue5fv) y los [certificados de subgrafos en dimensiones concretas](https://erdosproblemaday.com/submission/jpnhh4). No se encontró allí una extensión de este tipo.
- [Haramaty y Shpilka](https://arxiv.org/pdf/0908.2853) demostraron las reducciones de sesgo en los grados tres y cuatro, respectivamente en sus teoremas 1 y 3. La sección 4 de nuestra nota proporciona por comodidad una prueba cualitativa elemental para el grado tres. El apéndice usa su teorema 3 como resultado externo para la conclusión sobre indicadores de grado cuatro.

## Vías que no bastaron

**Signos en los cuadrados.** Si el producto de los signos de las cuatro aristas de cada cara es negativo, los dos caminos de longitud dos entre esquinas opuestas se cancelan en el cuadrado de la matriz de adyacencia con signos. En el problema original se admiten caras vacías y caras con dos aristas, que rompen esa cancelación. La traslación directa del método espectral no da la cota buscada.

**Correlaciones por parejas.** El ejemplo de Peng impide exigir correlación no positiva para toda pareja de indicadores cúbicos densos. El programa adjunto busca otro par directamente por tablas de verdad. La salida permite verificar el fallo sin optimizar el número total de aristas. La prueba pasa a una pareja seleccionada por Ramsey dentro de una familia grande y usa el desplazamiento de fibras, sin imponer el signo de las correlaciones.

**Desplazar solo una de las listas.** Con factores compartidos no se puede tratar la información de dos direcciones como si fuera independiente. Para los factores comunes cúbicos se conserva también la segunda diferencia mixta. Una tercera dirección obliga a que las dos traslaciones actúen igual sobre los datos lineales que intervienen en el cociente. Este es el paso de la sección 2 del apéndice.

## Reproducción de los controles

Desde esta carpeta basta Python 3.10 o posterior, sin dependencias.

~~~text
python -X utf8 comprobar.py
~~~

El programa coteja los siguientes cálculos.

1. Un modelo finito del cociente del apéndice tiene 512 estados. Se prueban las dos elecciones del bit libre de la segunda diferencia, con traslaciones privadas distintas. Las aplicaciones permutan los estados e identifican sus fibras.
2. Las tablas de polinomios de grado a lo sumo tres en cuatro bits producen 256 patrones de pares de aristas opuestas. Un ejemplo en doce dimensiones da exactamente una cara completa de cada 1024 para dos direcciones concretas, mostrando que el argumento local de soporte alcanza su límite.
3. En dimensión cinco, las tablas enteras 1919 y 14463 de dos direcciones, con las demás vacías, tienen media $5/8$, no comparten una cara completa y dan correlación $4/32$ entre signos. El bit de índice $x+8j$ de la primera tabla decide la primera dirección y el de índice $x+8i$ de la segunda decide la segunda, con $0\le x<8$ y bits $i,j$.
4. En el modelo de la sección 3 del texto principal se recorren las funciones booleanas densas y todos los datos afines compatibles para tres tamaños pequeños. Se exige que una elección de datos funcione para todos los desplazamientos de los bits cuadráticos privados. Las cantidades de sistemas comprobados son 1116, 1263984 y 2106640.

Estos controles son pruebas de consistencia locales. No verifican por sí solos el paso de Ramsey ni establecen el límite.

## Revisión

Un agente de IA distinto del que desarrolló la demostración intentó refutar por separado la prueba inicial y la extensión al grado cuatro, sin conocer el dictamen del autor. Se precisaron las transformaciones de las fibras, la expansión por caracteres y la atribución de los resultados previos de Haramaty y Shpilka y de Blair. No quedaron objeciones matemáticas abiertas en esas lecturas.

## Próximo paso

Para aplicar el argumento a funciones de listas de cuárticas, la segunda diferencia mixta del nivel común ya es cuadrática. Habría que describir su imagen sobre cada fibra de los niveles anteriores y sustituir la igualdad de clases afines de la sección 2 del apéndice. Incluso una solución para cada grado fijo necesitaría, para responder al problema completo, una idea adicional que controle indicadores de complejidad creciente.

### Por qué falla el mismo argumento en el nivel siguiente

Se puede probar que el obstáculo del cociente es real, incluso con simetría entre direcciones y rango cúbico o cuártico arbitrariamente alto en los niveles previos. Sean $s\ge5$ bits de dirección $x_i$ y tres bits auxiliares propios $a_{ij},b_{ij},c_{ij}$ por cada par no ordenado. En el cubo de todas esas variables definimos la lista común de tres cuárticas

$$
 T=\sum_{i<j}x_ix_j\,\Phi(a_{ij},b_{ij},c_{ij}),\qquad
 \Phi(a,b,c)=(ab,ac,bc).
$$

Para cada pareja se tiene $D_iD_j T=\Phi(a_{ij},b_{ij},c_{ij})$. Su imagen es exactamente
$\{000,100,010,001,111\}$. Tiene cinco elementos, de modo que no es una clase de ningún subespacio afín sobre $\mathbb F_2$.

La obstrucción persiste después de fijar arbitrariamente $T,D_i T,D_j T$. En efecto, fijamos $x_i=x_j=0$, otros tres bits de dirección a uno y los restantes a cero. Los tres pares entre los bits activos permiten fijar $T$, ya que la imagen de $\Phi$ contiene cero y los tres vectores de la base. Los tres pares de $i$ con los activos permiten fijar $D_i T$, y lo mismo para $j$ con otros tres pares distintos. Los bits del par $ij$ siguen libres. El programa comprueba las 512 elecciones para cinco direcciones.

**Tampoco desaparece al exigir rango grande.** Fijemos una combinación lineal no nula de $T$. Tomemos un emparejamiento de $m=\lfloor s/2\rfloor$ pares y anulemos los bits auxiliares de los demás pares. En cada pareja elegida conservemos los dos bits correspondientes a un producto con coeficiente uno y anulemos el tercero. Queda una suma $P$ de $m$ monomios de grado cuatro en bloques disjuntos de cuatro variables. En una combinación no trivial de $D_i T$ se obtiene análogamente una suma de $s-1$ monomios cúbicos en bloques disjuntos usando las parejas incidentes en $i$.

Para $d=3,4$, sea $P$ una suma de $m$ productos de $d$ bits en bloques disjuntos. Para todo polinomio $Q$ de grado menor que $d$, aplicando $d$ veces Cauchy y Schwarz a la media de $(-1)^{P+Q}$ se obtiene

$$
 |\mathbb E(-1)^{P+Q}|^{2^d}
 \le \mathbb E_{x,h_1,\ldots,h_d}(-1)^{D_{h_1}\cdots D_{h_d}P(x)}
 \le (1-2^{1-d^2})^m.
$$

La primera desigualdad se obtiene cuadrando una media y escribiéndola como media sobre una traslación, con la desigualdad de Cauchy y Schwarz aplicada a los desplazamientos ya introducidos antes del siguiente cuadrado. La última media se factoriza por bloques. Cada factor es no negativo porque, fijados los primeros $d-1$ desplazamientos, al promediar el signo de una forma lineal en el último se obtiene cero o uno. En un bloque los $d$ desplazamientos coinciden con la base ordenada con probabilidad $2^{-d^2}$, y entonces la diferencia de orden $d$ vale uno. Si $P$ fuese función de $r$ polinomios de grado menor que $d$, el desarrollo del signo de esa función en caracteres tendría suma de valores absolutos de coeficientes a lo sumo $2^r$. Al multiplicar por $(-1)^P$ y promediar resultaría $1\le2^r(1-2^{1-d^2})^{m/2^d}$. Así $r$ debe crecer y lo mismo ocurre antes de la restricción, que no puede aumentar el rango.

Este ejemplo descarta sustituir el nivel afín del apéndice por una afirmación de que toda segunda diferencia de la lista común recorre una clase afín tras condicionar los niveles superiores. No descarta buscar únicamente un valor alcanzable que funcione en todas las fibras pertinentes. De hecho, en este ejemplo concreto el cero sirve para todas. Faltaría justificar cómo elegir valores compatibles cuando las variables privadas también condicionan las segundas diferencias, y conservar las biyecciones de la sección 3 del apéndice. No es un contraejemplo a la conjetura de Erdős.
