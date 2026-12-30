# Registro de investigación del problema 552(i)

30 de diciembre de 2026 · Resultado parcial para evaluación externa.

## Elección y antecedentes

Consulté el [catálogo de Erdős Problem a Day](https://erdosproblemaday.com/problem/552) y el [registro de problemas de Tao](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml). El problema pide determinar $f(n)=R(C_4,K_{1,n})$ y plantea también una cuestión asintótica. El parámetro $n$ cuenta las hojas. El objetivo aquí es una nueva familia de valores exactos. La [nota](PRUEBA.md) reúne las referencias, la construcción y la demostración.

[Zhang, Chen y Cheng](https://doi.org/10.1016/j.ffa.2016.11.012) obtuvieron un intervalo de desplazamientos. [Beltran](https://erdosproblemaday.com/submission/exzh01) exhibió configuraciones para bases concretas y extensiones. [Ameztoy](https://erdosproblemaday.com/submission/1rhdoe) dio una barrera para el método de las dos rectas. El interés de esta nota es alcanzar esa barrera con fórmulas uniformes en característica no acotada. Las búsquedas por resultado y por número, incluidas las entregas recientes, no identificaron esa condición general. Pueden existir antecedentes sin localizar.

## De la búsqueda a la prueba

La búsqueda de listas de puntos por separado en cada cuerpo solo producía casos aislados. Para cada absoluto exterior hay que conservar al menos una de sus dos intersecciones. Parametrizar los absolutos por $w$ permitió expresar ese requisito con las dos medias de un elemento y su inverso. Se ensayó la razón $r$ de orden ocho. La identidad de la sección 4 permite trasladar seis excepciones de una recta a cinco valores de la otra. El obstáculo restante era garantizar un vecino en las rectas a cada punto conservado. La prueba lo reduce a que $2c$ sea cuadrado.

La congruencia $q\equiv1\bmod8$ por sí sola no basta para esta receta. Para $q=97$ el grado mínimo es 95 en vez de 96. Esto descarta esa configuración, sin descartar el valor de Ramsey por otro método. La hipótesis de cuarta potencia garantiza la condición necesaria en el argumento.

## Reproducción

Ejecutar desde esta carpeta con Python 3.10 o posterior, sin dependencias.

~~~sh
python -X utf8 verificar.py
~~~

El [programa](verificar.py) enumera los puntos de cada polar y excluye lazos. Para 73 comprueba además todos los pares con vecino común. Los resultados del recuento por grados se muestran en la tabla. El primer caso es un control conocido.

| $q$ | $n$ | $f(n)$ | Grado $q-1$ | Grado $q$ | Grado $q+1$ |
|---:|---:|---:|---:|---:|---:|
| 73 | 5216 | 5289 | 3006 | 2144 | 138 |
| 233 | 53936 | 54169 | 28366 | 25264 | 538 |
| 257 | 65660 | 65917 | 34376 | 30944 | 596 |
| 281 | 78536 | 78817 | 40968 | 37188 | 660 |

El programa solo trata cuerpos primos. La demostración sobre potencias de primos es algebraica y no depende de la tabla. Un agente de IA distinto revisó adversarialmente la prueba sin conocer un veredicto previo y no dejó objeciones pendientes. Otra revisión de IA contrastó antecedentes. Pendiente de evaluación externa. No hay formalización en Lean.

## Siguiente paso

Estudiar si un cambio de las listas excepcionales preserva el número de puntos eliminados cuando $2$ es cuadrado pero no cuarta potencia. Para superar el límite de dos rectas habrá que cambiar el soporte de las eliminaciones. El problema general sigue abierto.
