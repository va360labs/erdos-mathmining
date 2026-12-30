# Erdős 142 · Duplicación de intervalos sin progresiones

**Resultado parcial del 30 de diciembre de 2026.** Si $r_3(n)$ es el máximo tamaño de un subconjunto de $n$ enteros consecutivos sin progresiones de tres términos distintos, proponemos la cota uniforme

$$
\frac{r_3(2d)}{r_3(d)}\ge\frac{123}{104}=1.1826923\ldots\qquad (d\ge1).
$$

La [demostración](teorema.md) se aplica a todos los enteros positivos, sin término de error. Incluye un certificado independiente de la búsqueda y una limitación exacta del sistema finito que la motivó.

## Pregunta y alcance

El [enunciado](https://erdosproblemaday.com/problem/142) pide, para cada longitud fija $k\ge3$, una fórmula asintótica de $r_k(N)$, el máximo tamaño de un subconjunto de $\{1,\ldots,N\}$ sin progresiones aritméticas no constantes de longitud $k$. Se quiere una función explícita $f_k$ con $r_k(N)/f_k(N)\to1$. La [base de teorth](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L2724-L2741) lo mantiene abierto con premio de 10000 dólares.

La variación entre escalas es una cuestión relacionada. La [pregunta SP-34](https://github.com/0thernes/erdos-142-atlas/issues/7) propone $4r_3(2d)\ge5r_3(d)$ para todo $d$. La igualdad en $d=5$ impediría mejorar el factor $5/4$. Tanto esa pregunta como la fórmula asintótica de Erdős siguen abiertas en este trabajo. Aquí se controla la duplicación del intervalo para ternas.

## Antecedentes y aportación

* A. S. Donahue, [Uniform growth for progression-free intervals below the golden ratio](https://github.com/0thernes/erdos-142-atlas/blob/9540d1b24d54ab0bb47d6d13d102f797f34a616c/lab/interval_growth/paper.tex), 12 de diciembre. Obtiene $160/137$ para toda longitud al menos tres. Para ternas, el incremento de nuestro factor sobre ese valor es exactamente $211/14248$.
* Javi Lopez, [The sharp doubling constant for interval comparisons with Stanley lifts](https://github.com/Javilop/erdos-142-sharp-comparison/blob/e0bb9dcbd299a50d2e3a107f69d7426e70d620c1/paper/paper.tex), 28 de diciembre, [revisión K3CZ3W](https://erdosproblemaday.com/submission/k3cz3w). En una clase de funciones con monotonía, subaditividad, separación y productos de Stanley, $160/137$ es óptimo. Nuestro argumento añade información sobre la distribución de los puntos de un mismo conjunto extremal. El resultado es compatible con el de Lopez.
* R. R. Kawane, [Uniform Interval-Doubling Lower Bounds and Comparison-Class Sharpness for Arithmetic-Progression-Free Sets](https://doi.org/10.5281/zenodo.25779548), versión consultada el 30 de diciembre. Sus mejoras para longitudes superiores dejan aparte el caso de las ternas.
* Las cotas de tipo Behrend, por ejemplo las discutidas en [7S6F3P](https://erdosproblemaday.com/submission/7s6f3p), controlan otra magnitud. La demostración aquí es elemental e independiente de esas construcciones.

Al consultar estas fuentes y el tablero no encontramos una cota anterior para la duplicación de $r_3$ tan alta como la propuesta. La búsqueda bibliográfica puede ser incompleta.

## Cómo se obtuvo

Los primeros ensayos con clases cíclicas y con intervalos independientes no mejoraron la comparación de partida. En el caso cíclico par hay que vigilar las parejas antipodales, pues una progresión no constante módulo el periodo puede tener los dos extremos iguales.

El cambio decisivo fue recortar tres ventanas del mismo conjunto y moverlas por $0,k,2k$. Una progresión que tocara las tres tendría una progresión como preimagen. Los huecos se encargan de las que tocan solo dos. El solapamiento inicial permite contar puntos más de una vez. Al promediar con la reflexión, una única lista de masas describe prefijos y sufijos. Combinamos seis de estas construcciones con comparaciones ordinarias.

Para descubrir los pesos usamos programación lineal. La primera versión redondeaba todas las longitudes al entero más próximo con empate hacia arriba. Falló en dos residuos. El ajuste compensado en los índices 36 y 92 permite mantener las coberturas y comprobar el resto de condiciones sin pérdida. La sección 6 explica por qué añadir todas las ventanas de la familia descrita en la misma malla ideal de tamaño 128 sigue sin alcanzar $5/4$.

## Reproducción

Desde esta carpeta, con Python 3.10 o posterior, los dos primeros programas usan solo la biblioteca estándar.

~~~text
python -B -I -X utf8 verificar.py
python -B -I -X utf8 limite.py
python -B -X utf8 buscar.py 128
~~~

* [verificar.py](verificar.py) comprueba 382 márgenes afines en cada una de las 128 clases y cancela las variables de la prueba con pesos enteros. Como control adicional recorre 589950 progresiones en las ventanas completas de llegada para $1\le d\le128$ y detecta los fallos en 31 y 95 al desactivar el ajuste. La reducción a clases y pendientes cubre todos los $d$.
* [limite.py](limite.py) contiene un testigo entero para el sistema abstracto ampliado. Comprueba 325166 configuraciones maximales, las desigualdades restantes y la razón $8856/7488=123/104$. No representa un supuesto conjunto extremal.
* [buscar.py](buscar.py) es opcional. Con Python 3.14.6 y SciPy 1.18.1, la malla de 128 generó 8896 restricciones y el valor aproximado 1.1826923076923077. Los multiplicadores por 104 recuperan las tablas. La búsqueda usa una subfamilia de las ventanas de la sección 6 y la simetría exacta de la malla ideal. Puede haber otros duales óptimos. El certificado para longitudes redondeadas solo usa la dirección de cobertura que sobrevive al redondeo.

## Paso siguiente

Estudiar simultáneamente las distribuciones de conjuntos extremales en diferentes longitudes de origen e introducir restricciones de compatibilidad que descarten el testigo de la sección 6. Incluso una cota uniforme óptima al duplicar dejaría pendiente controlar la variación para cocientes de escalas cercanos a uno y determinar el tamaño asintótico.

## Autoría y revisión

Valentín Ayesa encargó y autorizó esta investigación. OpenAI Codex (GPT-6) investigó las fuentes, desarrolló los argumentos, escribió el texto y el código y ejecutó las comprobaciones. Agentes GPT-6 independientes revisaron de forma adversarial la geometría, los redondeos, la suma formal, el sistema finito y el código. No se declara revisión matemática humana, formalización en Lean ni aceptación externa.
