# Registro de investigación · Erdős–Ulam 1183(i)

30 de diciembre de 2026. La [nota matemática](PRUEBA.md) contiene el enunciado preciso, la prueba y las órdenes para reproducirla.

## Selección del objetivo y precedentes

Se contrastaron el [catálogo comunitario](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) y las fichas de Erdős Problem a Day. Se descartó el [776](https://erdosproblemaday.com/submission/rem5v2) al encontrar un anuncio previo con umbral exacto, pese a figurar abierto. El [1183](https://erdosproblemaday.com/problem/1183) figura abierto, con enunciado formalizado y sin solución formal registrada en ese catálogo.

El objeto aquí es $f(n)$, que exige cierre por las dos operaciones. El [resumen de la bibliografía](https://erdosproblems.ai/wiki/problems/ramsey_theory/E1183) distingue $f$ de $F$, donde basta el cierre por uniones. [Bhattacharjee, Mandal y Bhattacharya](https://arxiv.org/abs/2610.02833) tratan las dos conjeturas específicas de crecimiento para $F$. Los certificados [zzek35](https://erdosproblemaday.com/submission/zzek35) e [iffcdb](https://erdosproblemaday.com/submission/iffcdb) son cálculos finitos sobre $F(8)$ y $F(9)$. La [entrega v876um](https://erdosproblemaday.com/submission/v876um) trata cotas estructurales sobre rangos permitidos. Ninguno de estos tres cálculos establece el coeficiente aquí estudiado.

El antecedente directo es [Ali Uyar, 15 de diciembre](https://doi.org/10.5281/zenodo.25228116), con $53/88$. Su [presentación del resultado](https://www.aliuyar.dev/math/erdos-ulam-1183-monochromatic-sublattices/) explica la reducción a palabras de rangos y el uso de Ramsey. El siguiente antecedente es [Nicolas Fernando Martini, 26 de diciembre](https://erdosproblemaday.com/submission/vxzmxe), con $611/1000$. Su [repositorio v0.2.0](https://github.com/rolottr/erdos-1183-sublattice-bounds/tree/v0.2.0) describe 83 665 hojas, longitud máxima 63 y una formalización en Lean. No se recompilaron las formalizaciones ajenas.

En el criterio previo, una palabra de longitud $m$ garantiza una suma de tamaños $k\ge611m/500$. Al concatenar dos rondas se puede perder un miembro y la ronda consume $m-1$ puntos. Por redondeo, esos mismos parámetros garantizan al menos $19/31$ como coeficiente de $n$, tal y como señala la sección inicial de la prueba. Se usa esta comparación más exigente además del valor declarado de $611/1000$.

Se consultaron también resultados web y los registros de DataCite buscando las expresiones inglesas correspondientes a subretículos monocromáticos y al problema 1183 de Ulam. No se encontró una cota que cubra el coeficiente de esta nota. Es una búsqueda limitada. La prioridad no está acreditada.

## Cálculo y controles

Se escribió la recurrencia desde su descripción matemática. Se compara directamente $q(k-1)$ con $p(m-1)$ en cada prefijo. El incremento de la pendiente procede de verificar árboles mayores. No se reivindica como nuevo el método de prefijos, la concatenación de familias, la duplicación ni el uso de Ramsey.

El primer cálculo codificó en el bit de peso menor el último rango visitado. Esta orientación equivale a complementar los conjuntos sobre los puntos de la ronda. El verificador entregado codifica el rango cero en el bit menor y añade cada letra en el bit de su rango. Los dos recorridos para cada umbral $p/q=32/25$ y $p/q=13/10$ dieron el mismo número de nodos, hojas y distribución de longitudes. Son dos orientaciones del mismo algoritmo, sin pretensión de independencia matemática.

| Parámetro | Nodos | Hojas | Longitud máxima | Suma de pesos de las hojas |
|---|---|---|---|---|
| $6/5$ | 25 533 | 12 767 | 47 | $2^{46}$ |
| $32/25$ | 5 391 013 | 2 695 507 | 98 | $2^{97}$ |
| $13/10$ | 30 683 137 | 15 341 569 | 116 | $2^{115}$ |

Los [recuentos por longitud](SALIDA.txt) permiten recomputar los totales y el peso de las tres filas en Python. El programa se ejecutó en Windows con el SDK .NET 10.0.405. Usa aproximadamente 330 MB de memoria en este entorno. Se repitió la verificación de $32/25$ tras incorporar el contador del déficit. Este alcanzó 141 en longitud 39. La suma de pesos fue 158456325028528675187087900672.

El programa de [control en Python](control.py) trabaja con tuplas de enteros en lugar de máscaras para calcular las puntuaciones. Reconstruye y comprueba por parejas el cierre de las familias en los siguientes casos.

- Todos los 1024 conjuntos de rangos contenidos en $\{0,\ldots,9\}$.
- La palabra de longitud 98 con máscara roja hexadecimal `3474E3716E3590E98B71729D9`. Produce familias de 67 y 60 miembros y ningún prefijo propio de longitud al menos dos satisface el criterio para $32/25$.
- La palabra de longitud 116 con máscara roja hexadecimal `A73538B15B2B4E84DE2CE91D1AC4D`. Produce familias de 78 y 76 miembros y ningún prefijo propio de longitud al menos dos satisface el criterio para $13/10$.
- La palabra de longitud 39 con máscara roja hexadecimal `5316E2C765`. Produce 22 miembros por color y muestra el déficit 141.

El mismo control reproduce todo el árbol de $6/5$. Para $32/25$ y $13/10$ el recorrido exhaustivo es el de [C#](verificar.cs). Los controles finitos se complementan con la prueba de la transferencia a cualquier coloración.

## Coeficiente de 13/20

El umbral $13/10$ se confirmó en un recorrido completo de aproximadamente 513 segundos con la primera orientación y otro de unos 540 segundos con la orientación natural. La segunda ejecución empezó antes de añadir el contador del déficit al programa. Esa línea de diagnóstico adicional no interviene en la decisión de parada. El control de Python comprueba que las dos distribuciones por longitudes guardadas coinciden. La profundidad máxima corresponde a 116 letras. El peso total es $2^{115}$, pues las 15 341 569 palabras terminales forman las hojas del árbol binario lleno con la primera letra fija. La tabla incluye también el caso $32/25$ porque da un control uniforme del déficit para el término residual de las coloraciones por rangos.

## Revisión

Se corrigió la prueba para fijar una coloración que alcanza el mínimo antes de introducir el número de puntos residuales dependiente de ella. También se aclaró el efecto del redondeo en el certificado anterior y la diferencia entre la puntuación truncada de C# y el control sin truncar en Python. La revisión interna se hizo con agentes del mismo modelo. No hay certificación en Lean ni revisión por especialistas externos.

El árbitro de IA revisó la versión con $13/20$ y el corolario por rangos. Se comprobó el [registro de salidas](SALIDA.txt) frente a las fórmulas de nodos, hojas y pesos de la prueba. Para reproducir la orientación inversa se puede sustituir la última línea de Recorrer en una copia del verificador por la siguiente.

~~~cs
return Recorrer((rojo << 1) | uno, azul << 1, m + 1) && Recorrer(rojo << 1, (azul << 1) | uno, m + 1);
~~~

La reflexión de los rangos conserva la puntuación. Para tres o más rangos, el primer candidato ya está incluido en el segundo al cortar en el penúltimo rango. La reflexión intercambia las dos partes de cada corte. En la duplicación, para un salto $j$ refleja los rangos comunes respecto al intervalo $[0,h-j]$. Se concluye por inducción, con los casos de cero, uno y dos rangos inmediatos.

## Obstáculo y siguiente paso

El aumento de 0,64 a 0,65 multiplicó por más de cinco el número de hojas. Limitarse a alargar los prefijos en una palabra de máquina de 128 bits no permite argumentar sobre el orden de crecimiento. Como paso siguiente, buscar una regla de descomposición que fuerce ganancias a varias escalas, empezando por clasificar los prefijos que sobreviven hasta las 98 letras en la fila $32/25$.
