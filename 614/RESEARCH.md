# Registro de investigación del problema 614

## Estado al 30 de diciembre de 2026

Resultado parcial presentado para revisión interna. El [catálogo de Erdős Problem a Day](https://erdosproblemaday.com/problem/614) y [teorth/erdosproblems](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L11947) registran abierto el problema. El [enunciado formal](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/614.lean) pide determinar el mínimo de aristas de un grafo de orden $n$ en el que cada conjunto de $k+2$ vértices induce grado máximo al menos $k$.

La prueba en [PRUEBA.md](PRUEBA.md) determina todos los grafos que alcanzan el mínimo o lo superan en $j$ aristas en el intervalo $k\ge500$, $k+2\le n\le3k-2$, $0\le j\le \lfloor k/2\rfloor+b$, con $b$ entre cero y dos. Además los cuenta sobre un conjunto etiquetado de vértices. Queda abierta la pregunta general. El valor del mínimo en el intervalo tratado ya estaba anunciado en la literatura y la demostración incluye una derivación independiente de esos valores a partir de la clasificación.

## Antecedentes y vías descartadas

- El [informe de julio](https://erdosproblemaday.com/day/614-induced-min-degree-turan) resume la reducción de Tang y Ma y el obstáculo de los números de Turán de ciclos pares cuando se fija $k$. En particular $k=2$ requiere calcular el máximo de aristas de un grafo sin ciclos de longitud cuatro, así que no cabe extrapolar la fórmula cercana a la diagonal a todo $n$.
- El [intervalo de David Balsa](https://erdosproblemaday.com/submission/gqjqwg) para $f(14,6)$ parecía ofrecer un objetivo concreto. Una búsqueda preliminar por extensiones de vértice de grado mínimo omitía cliques densas al imponer a cada subgrafo una cota de grado que solo correspondía al orden final. Eliminada esa poda, la exploración encontró 14 clases de complementos de 29 aristas. La [tabla de Ovul](https://github.com/tunaovul/erdos614-certified-values) ya recoge $f(14,6)=62$ y más valores. Descartamos esta vía. La exploración no interviene en la prueba.
- [Ivaj](https://erdosproblemaday.com/submission/49pmyv) cubre los valores hasta $2k+1$. La [tabla de umbrales de Ovul](https://github.com/tunaovul/erdos614-certified-values/blob/f9ce18b7a65b09dfc3e0f7888fcddf9df623ad56/THRESHOLDS.md) recoge los tres primeros saltos y otros posteriores, y compara sus resultados con los de [Koch](https://zenodo.org/records/25134963) y [Henriksson](https://zenodo.org/records/24988474). No se verificaron todas esas pruebas.
- La [nota del 29 de diciembre de aperezlillo](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/c447d3023d1ad1cdf0d69aadf9fa83eb3beef380/PROOF.md) y [su revisión](https://erdosproblemaday.com/submission/ovoj3r) presentan el método de estabilidad empleado aquí y cuentan los minimizadores en las primeras dos bandas. El límite de su intervalo precede en un vértice al primer theta. Para ir más lejos hubo que ajustar el grado de eliminación, excluir una cuarta ruta usando ciclos que cubren las aristas con multiplicidad controlada y contar simultáneamente las restricciones sobre etiquetas. Para los casos por encima del mínimo se tuvieron que incluir tanto las aristas ausentes en el núcleo como los bosques desconectados.
- No localizamos el recuento en estas fuentes. La búsqueda no establece prioridad ni excluye trabajo simultáneo.

## Reproducción

La prueba teórica es independiente de los programas. Para obtener el mínimo y el número exacto de grafos etiquetados con $j$ aristas adicionales se ejecuta el siguiente comando con Python 3.10 o posterior desde esta carpeta. Los argumentos son $k,n,j$.

~~~text
python cuenta.py 500 1250 1
~~~

El mínimo es 654624 y la cuenta para 654625 aristas da 392228484 al reducirla módulo 1000000007. Algunos controles adicionales para el recuento total, sin fijar el núcleo, son los siguientes.

| k | n | j | Residuo módulo 1000000007 |
|---:|---:|---:|---:|
| 500 | 502 | 0 | 251502 |
| 500 | 1001 | 0 | 643459858 |
| 500 | 1250 | 0 | 718717665 |
| 500 | 1498 | 0 | 58155225 |
| 500 | 1498 | 252 | 84348081 |
| 501 | 1253 | 0 | 591654036 |
| 502 | 1504 | 1 | 939535467 |

La segunda implementación necesita igraph y NetworkX. Puede reproducirse sin instalarlas en el entorno principal.

~~~text
uv run --no-project --python 3.12 --with igraph==1.0.0 --with networkx==3.7 python comprueba.py
~~~

El programa recupera las cuatro cuentas de minimizadores con núcleo fijado de aperezlillo para $(k,q)=(5,5),(5,6),(6,6),(6,7)$. Para las siguientes cinco cuentas genera los grafos conexos contraídos desde árboles libres añadiendo aristas cuando los ciclos posibles miden al menos $k$. Sigue siendo exhaustivo en la clase evaluada porque se puede retirar una arista de ciclo sin desconectar ni acortar ciclos. Para los desconectados elimina puentes, dado que añadir puentes entre componentes no crea ciclos. Calcula las multiplicidades con automorfismos, expande la raíz por asignación directa de todas las etiquetas y decide la condición sobre los conjuntos de $k+2$ vértices por sus grados. Para una arista ausente en el núcleo se fija una pareja y se multiplica por el número de parejas, por simetría.

| k | q | s | Cuenta directa y fórmula con W fijado |
|---:|---:|---:|---:|
| 7 | 10 | 2 | 99187200 |
| 7 | 10 | 1 | 48392164800 |
| 7 | 11 | 2 | 32305996800 |
| 7 | 11 | 1 | 4101550992000 |
| 8 | 11 | 2 | 688564800 |

Estos ejemplos pequeños contrastan la fórmula de recuento condicionada a un conjunto $W$ fijo y una contracción simple de rango a lo sumo dos y ciclos de longitud al menos $k$. Se encuentran fuera de la hipótesis $k\ge500$. No prueban la estabilidad en esos órdenes ni el teorema general.

## Revisión

Un agente de IA distinto examinó adversarialmente la prueba de estabilidad, la exclusión de una cuarta ruta, la suficiencia de las restricciones y los factores de recuento. La revisión interna concluyó sin objeciones abiertas. También se reprodujeron los ocho residuos de ejemplo y las comprobaciones con una segunda implementación. La evaluación externa sigue pendiente.

## Siguiente paso

Para llegar a $q=2k-2$ hay que tratar las contracciones de rango tres. En la prueba actual, la contradicción para una cuarta ruta depende de que su unión use todos los vértices, incluida la raíz, en la única posibilidad de igualdad. Al añadir un vértice ese argumento deja de bastar. El siguiente paso es enumerar las subdivisiones de $K_4$ y los pares de ciclos disjuntos en aristas que sobreviven, con todas sus posibles posiciones de la raíz.
