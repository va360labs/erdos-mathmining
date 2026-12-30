# Registro de investigación del problema 1088

30 de diciembre de 2026. [Nota principal y lema de transferencia](PRUEBA.md), [seis puntos](SEIS.md) y [extensión del método a otros tamaños](GENERAL.md).

## Pregunta y estado

El problema pide el crecimiento, en función de la dimensión $d$, del menor número $f_d(n)$ de puntos en $\mathbb R^d$ que obliga a encontrar $n$ con todas sus distancias entre pares distintas. Pregunta en particular si ese número crece como $2^{o(d)}$ para $n$ fijo.

La [ficha de Erdős Problem a Day](https://erdosproblemaday.com/problem/1088), la [base de Tao](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L21230) y la [formulación de Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1088.lean) se deben leer junto a los resultados recientes. El [informe del 21 de diciembre](https://erdosproblemaday.com/day/1088-polynomial-in-the-dimension-lean-rebuilt) y la [verificación de la entrega de Kandipati](https://erdosproblemaday.com/submission/kp29ye) recogen avances posteriores a la fecha de la base. La pregunta subexponencial ya está contestada y existe una cota polinómica formalizada. Se eligió únicamente la cuestión que sigue abierta sobre el crecimiento óptimo.

## Antecedentes y propuesta

La referencia directa es la [versión 2 de Kandipati](https://doi.org/10.5281/zenodo.25771665), del 29 de diciembre, en particular las [secciones 1 a 3](https://github.com/pk2008uno-jpg/erdos-1088-polynomial-bound/blob/main/paper/Erdos-1088.tex). Usamos sus momentos con signo, el test de colisiones para dos puntos variables y la dimensión de los polinomios restringidos a una esfera. La [entrega de Beltran](https://erdosproblemaday.com/submission/v88rgr) trata cotas inferiores en el plano. No encontramos en las fuentes consultadas una cota anterior que igualase las nuevas potencias superiores para cinco o seis puntos. La búsqueda no acredita prioridad.

| Tamaño buscado | Grado de la construcción inferior | Grado superior previo | Grado superior propuesto | Parámetros $(h,L)$ |
|---|---:|---:|---:|---|
| 4 | 5 | 10 | 10 | $(11,2)$ |
| 5 | 9 | 29 | 27 | $(28,5)$ |
| 6 | 14 | 59 | 58 | $(59,9)$ |

La construcción inferior usa vectores binarios de peso $\binom n2-1$ en dimensión $d+1$, todos en un hiperplano afín. Para $n$ fijo y $p=h-1$ la nueva cota tiene término principal $d^p/p!$. En general se puede tomar $h=n\binom{n-1}2$ y $L=\binom{n-1}2$. El lema de transferencia elimina del término principal de la cota por esferas el factor $\binom{\binom n2}2$. Los exponentes de crecimiento exactos de las tres filas permanecen abiertos en este trabajo.

## Intentos y cambios de estrategia

- Para cinco puntos, una sola componente extrema del resultante no daba la forma cuadrática positiva que se necesitaba. En bidegrado $(8,8)$ se consiguió primero una identidad de cuadrados. Al combinar tres componentes en bidegrado $(7,7)$ se obtuvo la identidad explícita de §3 y se ahorró otro grado.
- Para seis puntos la búsqueda directa de un cuadrado de un monomio en funciones simétricas elementales no produjo certificado. Se buscó en cambio una forma semidefinida positiva. Se impusieron ceros de filas sin diagonal disponible y una dirección del núcleo sugerida por el cálculo numérico. Tras restringir a las otras 17 dimensiones se encontró una forma definida positiva y se tomaron coeficientes enteros. El certificado se comprueba por separado, sin confiar en autovalores numéricos. No se afirma que sea imposible reducir el bidegrado.
- Al sustituir el producto escalar por menos la mitad de la distancia al cuadrado, la parte de grado dos solo contiene las coordenadas espaciales. La anulación de un momento puramente espacial no basta para una interpolación completa en las coordenadas ampliadas. La inducción de §5.1 recupera también los momentos con hasta $L$ potencias de la coordenada adicional. La cobertura por esferas de §5.3 limita el número de grados adicionales que hay que contar.

## Reproducción

Los dos verificadores y el cálculo de las cotas solo necesitan Python 3.10 o posterior. Ejecutar dentro de esta carpeta, sin la opción de optimización que desactiva las aserciones.

~~~text
python -B -X utf8 verificar.py
python -B -X utf8 verificar6.py
python -B -X utf8 cotas.py 5 100
python -B -X utf8 cotas.py 6 100
~~~

El [primer verificador](verificar.py) desarrolla 512 elecciones en nueve factores, obtiene 328 monomios y comprueba la igualdad en las 1296 posiciones de bidegrado $(7,7)$. Hay 144 coeficientes no nulos. Se comprueba también que suprimir cualquiera de las tres contribuciones estropea la identidad.

El [segundo verificador](verificar6.py) usa las 642 filas de [certificado6.json](certificado6.json). Verifica con enteros la dirección nula y la positividad de 17 menores de una matriz de tamaño 18. El [cálculo de cotas](cotas.py) determina el techo del cociente de logaritmos sin redondeo de coma flotante. En dimensión 100 obtiene como cotas superiores 6315124714763083238116853711 para cinco puntos y 181673313599292923034176605339909422490501381 para seis.

Para reproducir además la búsqueda del certificado se puede usar [buscar6.py](buscar6.py), con NumPy. Esta parte es opcional. Se usó NumPy 2.5.2 en una reconstrucción que dio exactamente las mismas 642 filas. La búsqueda puede variar según la biblioteca numérica. El verificador admite el nombre de un candidato alternativo y lo examina con las mismas condiciones.

~~~text
python -B -X utf8 buscar6.py > candidato.json
python -B -X utf8 verificar6.py candidato.json
~~~

## Revisión y límite

Agentes de IA separados revisaron los modelos de etiquetas, la simetrización, los descensos, la cobertura de esferas y los grados. Se contrastaron las tres componentes de cinco puntos con una evaluación independiente en una malla entera. Para seis puntos una segunda construcción por multiplicación en un cociente de polinomios reprodujo las 324 entradas de la matriz y un cálculo del polinomio característico confirmó su signo y rango. Se incluyó la precisión de que solo se parte de listas admisibles cuando existen. Estas revisiones internas y los certificados de identidades finitas no son una formalización de toda la prueba ni una revisión humana.

El siguiente paso es comprobar si el bidegrado $(6,6)$ para cinco puntos admite una identidad positiva usando multiplicadores en todas las coordenadas espaciales o restricciones adicionales sobre los tensores de momentos. La búsqueda restringida no resuelve esa pregunta. Incluso una reducción de otro grado dejaría distancia hasta el exponente inferior conocido.
