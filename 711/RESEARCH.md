# Registro de investigación del problema 711(i)

30 de diciembre de 2026. [Demostración](PRUEBA.md) y [programa de comprobación](verificar.py).

## Pregunta y estado

El [tablero de Erdős Problem a Day](https://erdosproblemaday.com/problem/711), la [base comunitaria](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L13862) y la [formulación en Lean](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/711.lean) permiten distinguir las dos partes. El premio registrado es de 1000 rupias. Se define $f(n,m)$ como el menor entero $h$ tal que en el intervalo abierto $(m,m+h)$ quepan múltiplos distintos de $1,\ldots,n$, uno por cada módulo. La primera pregunta pide probar $\max_m f(n,m)\le n^{1+o(1)}$. [Van Doorn](https://doi.org/10.5281/zenodo.18154085) ya resolvió la segunda, sobre la diferencia con el inicio $m=n$. En el problema vecino 710 encontramos una [solución formalizada](https://erdosproblems.ai/problems/710). Por eso se eligió el primero.

## Antecedentes y alcance

- [Chen y Korsky](https://arxiv.org/abs/2607.26450v2) y [Shin](https://github.com/La5u/erdos-711/blob/2fb09395ff8c05374229210a0979ffa41f727a47/paper/erdos711.tex) obtienen cotas uniformes. La de Shin es $O(n^{4/3}/(\log(2n))^{1/3})$. Nuestra nota solo mejora la información sobre la frecuencia de los fallos por debajo del exponente $4/3$.
- [Rosales](https://github.com/Iro007/erdos-711-exceptional-sets/blob/16cb654ad5a954a772efe3f10c3b13a69c05865f/paper.tex) y su [evaluación](https://erdosproblemaday.com/submission/jzso1a) son el antecedente directo. Su prueba cuenta elecciones de primos entre los cocientes de una fila. Su apartado (ii) sobre bloques iniciales de cualquier longitud es distinto de la comparación del teorema 1(i) para bloques trasladados.
- El argumento usa el lema de filas de Shin y para el primer tramo la [proposición 3 de Montero Canete](https://github.com/mocca95/erdos-711-distinct-multiples/blob/c609a46cf0a577b331b10ba21695dd415c73bbf1/moderate.tex). La [evaluación publicada](https://erdosproblemaday.com/submission/vktcqp) especifica los pasos que examinó de esa proposición. El manuscrito admite inicios arbitrarios en el resultado utilizado. Sin esa proposición sigue habiendo una mejora por encima de $1/4$ y el umbral superior se desplaza como se indica en la prueba.
- [Davis y Codex](https://itsdavis.com/solved-conjectures/results/erdos-pomerance-mean-matching/proof/) estudian la media en periodos completos a otra escala. También se consultaron los resultados de [Koch](https://doi.org/10.5281/zenodo.25695166) y las [cotas para inicios pequeños](https://github.com/palmentropyc/erdos-711). No se localizó un antecedente de la comparación bilateral con el soporte mínimo. Esta búsqueda no garantiza prioridad.
- La novedad propuesta es relacionar el coste de grupos de primos disjuntos repartidos por el bloque con el tamaño mínimo del conjunto de primos que intervienen en una obstrucción de Hall. Para los primos se conserva la longitud exacta. Para todos los módulos se acorta el bloque al obtener la cota superior en función del soporte. Con $\lambda=0{,}31$ se obtiene cualquier exponente de cola $c<0{,}93$ siempre que haya al menos $\exp(n^c)$ inicios consecutivos en la muestra.

## Intentos y límites

El recuento por una única fila no explota la totalidad de la familia. Agrupar todos los divisores sin separar los factores pequeños tampoco funciona, porque un primo pequeño alcanza muchas posiciones de la misma fila. Primero se apartan esos primos, después se fija la parte de los módulos formada por factores sin marcar. El coste de fijarla se compensa eligiendo un subbloque.

Se intentó deducir la ausencia de fallos de su frecuencia en un periodo. El periodo puede crecer como $\exp((1+o(1))n)$, mientras que los exponentes obtenidos para la cola son menores que uno. Una sola clase excepcional podría sobrevivir. La cota inferior de (1) muestra la relevancia de conocer cuántos primos necesita esa clase. Tampoco se puede usar el producto de todos los primos elegidos si se repite uno en varias posiciones.

## Controles finitos

Desde esta carpeta basta Python 3.10 o posterior sin dependencias.

~~~text
python -B -X utf8 -O verificar.py
~~~

El programa recorre periodos para $2\le n\le10$ y $1\le H\le2n+1$. En 117 pares y 122980 ternas hay 67297 fallos generales, de ellos 31746 también para primos. Entre los pares con algún fallo general, los tamaños mínimos de soporte 1, 2 y 3 aparecen 43, 32 y 6 veces. El programa comprueba las cotas inferiores de (1).

En el ejemplo de $n=32767$ y $H=98301$, 297 primos distintos tienen sus múltiplos repartidos en solo 224 posiciones. La construcción en base cuatro y el cálculo de un inicio compatible están en el programa. Se marcan 297 primos para grupos de uno y 294 para grupos de dos permitiendo repetir posiciones. La minimalidad de esta obstrucción no se afirma.

Con seis intervalos trasladados y repetición de posiciones permitida se comprobaron 50690 elecciones y 90104 incidencias con inicios. Un control negativo reutiliza el primo 2 en dos grupos y produce 100 apariciones frente al límite incorrecto de 51. Los experimentos son pruebas finitas de los recuentos, independientes de la demostración asintótica.

Dos agentes de IA revisaron el manuscrito de forma adversarial e independiente sin recibir un veredicto previo. Se precisaron el orden de los cuantificadores, el carácter entero de $t$, la ubicación de las filas y las atribuciones a Rosales y Chen y Korsky. No quedaron objeciones matemáticas abiertas en esas lecturas. No hay revisión humana ni verificación en Lean de esta nota.

## Siguiente paso

Investigar si una obstrucción mínima con módulos compuestos obliga a que una proporción fija de sus primos intervenga en muchas posiciones de alta multiplicidad. Esto permitiría intentar conservar $H$ en ambos lados de (1). Para el problema completo se necesita además una restricción determinista que excluya las obstrucciones en los peores inicios.
