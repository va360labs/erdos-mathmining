# Erdős 1029 · Crecimiento de la cota inferior de Ramsey en la diagonal

## Objetivo y antecedentes del 30 de diciembre de 2026

El [tablero](https://erdosproblemaday.com/problem/1029) y [teorth](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L20087-L20103) registran abierto el problema, con 100 dólares por la prueba. El enunciado del tablero menciona también 1000 dólares por una refutación. Para el mínimo número de vértices $R(k,k)$ que fuerza una camarilla monocromática de tamaño $k$ al colorear las parejas en dos colores, demostrar o refutar

$$\lim_{k\to\infty}\frac{R(k,k)}{k2^{k/2}}=\infty.$$

En 1029 las tablas clásicas [L75J8H](https://erdosproblemaday.com/submission/l75j8h) y [GQJ5WM](https://erdosproblemaday.com/submission/gqj5wm), la optimización [ONWV04](https://erdosproblemaday.com/submission/onwv04) y la barrera [CZF7ZS](https://erdosproblemaday.com/submission/czf7zs) no mejoran la constante principal de Spencer. Esta última considera probabilidades comunes, un suceso por color y conjunto. Con sesgos arbitrarios en cada arista y sin cota de alejamiento de cero y uno no cabe tal barrera. Una buena coloración fija puede reproducirse con error arbitrariamente pequeño.

En [T8RCE2](https://erdosproblemaday.com/submission/t8rce2) se anuncia $R(k,k)>(\sqrt2/e)2^{k/2}(k+(5/6)\log k+(1/3)\log\log k-C)$, apoyándose en [Lu, segunda edición del 24 de diciembre](https://zenodo.org/records/25605688). La página deja sin verificar ese argumento. Se consultó el [repositorio de Lidia López Sanz](https://github.com/llopez-s/erdos-1029-ramsey/tree/0f53eecc6f95b9eece1d5ebbc8dc652e84241ec2) con 31 manuscritos.

## Resultado propuesto

[El teorema y los dos umbrales de Ramsey](teorema.md) se refieren a coloraciones que parten de una forma cuadrática binaria no degenerada sobre etiquetas uniformes de dimensión $2r$. En este modelo, la probabilidad media de una camarilla monocromática de tamaño $k$ se divide por $2^{1-\binom k2}$. Proponemos que el ínfimo de los límites inferiores de ese cociente es $0.7430320220\ldots$ si

$$
\frac{2r-(k-1)}{k^{5/6}\sqrt{\log k}}\longrightarrow\infty .
$$

Se permiten transiciones distintas por pareja con sesgo de signo común sin restricción de tamaño, o de signo variable bajo la condición de integrabilidad uniforme (B). Se incluyen tablas deterministas en $L$ vértices con $L/k^2$ divergente, además de reglas que dependen de tipos aleatorios independientes. La novedad propuesta es la cota inferior en este dominio. La constante y la construcción que la alcanza ya se conocían.

El primer momento y el lema local simétrico con dependencia por intersección de vértices solo pueden ganar en esta familia un factor $1+(\log(1/\gamma)+o(1))/k$ en el número de vértices respecto de usar los mismos criterios con aristas justas. La constante $\gamma$ es la anterior. Esto identifica una limitación de esas dos vías para el 1029. **La pregunta general sigue abierta.** No se mejora la cota ordinaria de Spencer ni se restringe la probabilidad de éxito de otros métodos.

## Cómo se organiza la demostración

1. [Teorema y pesos](teorema.md). Se fijan las reglas permitidas, se obtienen los umbrales y se deduce una cola exponencial en el cuadrado del déficit de rango a partir de las fórmulas exactas de López Sanz.
2. [Rangos al muestrear](rangos.md). La variación de la ley al quitar un número fijo de vértices se controla usando coordenadas del núcleo de una matriz ampliada. Si los dos rangos, para la plantilla y su complemento, fuesen bajos a la vez con frecuencia apreciable, se podrían añadir muchos vértices a una base sin aumentar ninguno. Las condiciones sobre sus parejas dan una contradicción mediante una cota para camarillas ponderadas.
3. [Transiciones de un solo signo](canal.md). Se pivota en los bits de las aristas que se fuerzan a un color y se acota la pérdida con cuatro tipos de componentes.
4. [Extensiones](extension.md). La estabilidad permite cambios de signo bajo (B). Para tablas finitas se tratan los sucesos raros directamente bajo muestreo sin reemplazo.

## Antecedentes y comparación

* [Tanaka](https://github.com/truth-mines/ramsey-multiplicity-uniform-bound/tree/1830dbdd72c33f1551ae7f03af4447d3f0cba784) estudió construcciones cuadráticas uniformes. [Mitchell, versión 1.3](https://zenodo.org/records/25615604) obtuvo la constante límite de la construcción con recoloración, también estudiada por [Shanahan, teorema D](https://github.com/tee-20190/ramsey-multiplicity-upper-bounds/blob/c596589da7bea7b52bb5439f13841b6af646ed7a/paper.md#large-cliques).
* [López Sanz, manuscrito 14](https://github.com/llopez-s/erdos-1029-ramsey/blob/0f53eecc6f95b9eece1d5ebbc8dc652e84241ec2/multiplicity.pdf) estudia una transición común y admite una plantilla arbitraria sobre exactamente $k$ vértices. Su teorema 2 da la barrera $\gamma$ para $(k-1-r)_+=o(k)$ y barreras inferiores más débiles para dimensiones menores. Usamos sus estimaciones de pesos y su optimización de la construcción de igualdad. Nuestra hipótesis de que las plantillas provienen de muestras de una población grande resulta esencial en el argumento para dimensiones intermedias.
* [Shanahan, definición 14.1 y teorema E](https://github.com/tee-20190/ramsey-multiplicity-upper-bounds/blob/c596589da7bea7b52bb5439f13841b6af646ed7a/paper.md) admite varios núcleos sobre diferentes anillos y transiciones por arista bajo cotas puntuales del sesgo del orden de $1/\binom k2$ y parámetros de dimensión de al menos $k-1-O(1)$ por núcleo. Aquí se usa un solo núcleo binario y se modifican las hipótesis de dimensión, coherencia y sesgo.
* También se consultaron [Eriksson](https://airr.science/papers/ARR-2026-6WZKX4E24P816SWG/), las [actualizaciones sobre constantes de multiplicidad para tamaños fijos](https://teorth.github.io/optimizationproblems/progress.html) y el trabajo de [Seijo](https://github.com/palmentropyc/erdos-1029) sobre grafos autocomplementarios. No encontramos la misma barrera en los registros revisados el 30 de diciembre. La prioridad requiere contraste externo.

## Experimentos y controles

Ejecutar en este directorio con Python 3.10 o posterior, sin dependencias externas.

```text
python comprobar_canal.py
python comprobar_rangos.py
python comprobar_pivotes.py
```

* [Aritmética racional](comprobar_canal.py). Comprueba las desigualdades de las series mediante truncamientos con restos explícitos. Reconstruye además 4225 transiciones en una malla racional, incluidos los extremos.
* [Matrices ampliadas](comprobar_rangos.py). En los 32 768 grafos etiquetados con seis vértices se hicieron 3 550 400 comparaciones al variar índices libres. Para un representante por pareja de complementos se revisaron 1 032 192 bases no vacías y 15 360 emparejamientos bilineales de los vértices restantes.
* [Pivotes y máscaras](comprobar_pivotes.py). Se verificaron 59 049 familias de matrices alternantes de orden cinco. De los 32 768 grafos con seis vértices, 766 superan el umbral de probabilidad de emparejamiento de 0,52 y coinciden con la clasificación.

Las enumeraciones son controles finitos de pasos algebraicos. La prueba asintótica está en los textos. Durante la revisión adversarial se corrigió la probabilidad del bit auxiliar en la rama que fuerza rojo y se precisaron los condicionamientos y la extracción de bloques principales.

## Intentos y siguiente paso

Una plantilla sobre $k$ vértices con una camarilla y vértices aislados parecía permitir dos rangos simultáneamente bajos. Su tamaño fluctúa al muestrear una población y los déficits grandes tienen un coste alto. Esto motivó la estimación conjunta de los rangos. Otra vía, con lecturas proyectivas, conserva restricciones sobre coincidencias y direcciones que impiden deducir una cota ordinaria. No se usa en la demostración.

La barrera deja fuera, entre otras posibilidades, reglas que dependen de las propias etiquetas cuadráticas y dimensiones con $2r$ cercano o inferior a $k-1$. Para la vía de multiplicidad bastaría una construcción con cociente menor que $\exp(-k f(k))$ para alguna $f(k)$ divergente. El siguiente paso sería estudiar reglas que condicionen las etiquetas en cada clase de vértices y comprobar los dos colores por separado. El exponente $5/6$ expresa una pérdida del argumento de submuestreo y no se afirma que sea óptimo.

Valentín Ayesa encargó y autorizó el proyecto. OpenAI Codex (GPT-6) desarrolló y redactó la propuesta y los programas. Otras instancias de GPT-6 efectuaron revisiones adversariales. No se declara revisión humana ni formalización en Lean.
