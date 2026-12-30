# Erdős 30 · Conjuntos de Sidon en un intervalo

## Estado al 30 de diciembre de 2026

El [tablero](https://erdosproblemaday.com/problem/30) y [teorth](https://github.com/teorth/erdosproblems/blob/b3337ebac10945fd38acbd00db8a40ec67a26244/data/problems.yaml#L565-L581) lo mantienen abierto con 1000 dólares. Para $h(N)$, máximo tamaño de un subconjunto de $\{1,\dots,N\}$ en el que cada diferencia positiva tiene a lo sumo una representación, se pregunta si para todo $\varepsilon>0$

$$h(N)=\sqrt N+O_\varepsilon(N^\varepsilon).$$

En [WLE1WA](https://erdosproblemaday.com/submission/wle1wa) y [DTSRCQ](https://erdosproblemaday.com/submission/dtsrcq) se mejoran las cotas sobre huecos en dos bloques y en [5H3K8R](https://erdosproblemaday.com/submission/5h3k8r) se trata el valor en 587.

## Aportación parcial

[Demostración principal](teorema.md) y [elección y optimización del núcleo](promedio.md).

Si $k$ es el número esperado de puntos distintos de un conjunto aleatorio en $[0,H]$, y para cada $x\ge0$ el número esperado de pares a distancia a lo sumo $x$ no supera $x$, proponemos

$$
H\ge k^2-\frac{4\sqrt2}3 k^{3/2}+\frac{16}9 k-C(2k)^{5/6}-O(k^{3/4}).
$$

Con $Y=(32\pi^2/81)^{1/3}$ y $C=8/(81Y)+Y^2/12=0.269191086759\ldots$, la consecuencia para el problema 30 es

$$
h(N)\le\sqrt N+\frac{2\sqrt2}3 N^{1/4}+C(4N)^{-1/12}+O(N^{-1/8}).
$$

Se reduce el coeficiente del término de orden $N^{-1/12}$ desde $8/27$. La hipótesis acumulada permite diferencias repetidas. Por ejemplo, las tres marcas $0,2,4$ satisfacen el control acumulado pese a repetir la diferencia dos. La prueba incluye cardinal aleatorio y una relajación semidefinida en sitios reales fijos.

La mejora es asintótica. No damos un umbral explícito a partir del cual sea preferible a las cotas finitas publicadas. El exponente $1/4$ de la corrección principal y su coeficiente permanecen iguales. **El enunciado general sigue abierto.**

## Comparación y alcance

* [Carter, O'Bryant y Tao, v2](https://arxiv.org/abs/2610.36207v2) desarrollaron el método de ventana y tabla. [Cintioli, v3](https://arxiv.org/abs/2612.00687v3) determinó el óptimo de esa clase y dio una corrección lineal $8k/9$ al diámetro, con un resto de orden $\sqrt k$. [Voskresenskii](https://arxiv.org/abs/2612.41028) dio una cota con sumando $4/9$ para todo $N$. Véase también la [tabla 5a de Tao](https://teorth.github.io/optimizationproblems/constants/5a.html).
* [Majchrzak, 28 de diciembre](https://doi.org/10.5281/zenodo.25703283) usó traslaciones del residuo y ya obtuvo $16/9$ bajo la condición acumulada para cardinal fijo, con resto de orden $k^{11/12}$.
* [Garcia-Milà, 30 de diciembre](https://doi.org/10.5281/zenodo.25773358) dio $16/9$ con pérdida explícita $(8/27)(2k)^{5/6}+4(2k)^{3/4}+1$ bajo control por distancia. Se trata del antecedente más próximo que encontramos. Su página 2 deja abierta la extensión de ese orden de error al supuesto acumulado. Su [construcción complementaria](https://doi.org/10.5281/zenodo.25764624) limita las mejoras posibles en el modelo de distancias medias.
* También se consultaron los índices de DataCite, AIRR, certXiv y Palomar. La comparación se refiere a los textos localizados el 30 de diciembre de 2026. La prioridad necesita contraste externo.

La modificación clave consiste en conservar juntos los déficits a dos escalas. El núcleo combinado decrece aunque el promedio de traslaciones use pesos de ambos signos. Esto permite aplicar la hipótesis acumulada por integración por partes. Se desplaza la referencia de renovación y se escoge una autocorrelación trigonométrica. La optimización del coeficiente se demuestra para un soporte fijado y un funcional concreto. No se afirma que toda vía de prueba deba tener la misma pérdida.

## Intentos descartados

Empezamos con el perfil de las marcas extremas y un promedio de las traslaciones cortas. El límite débil recuperó $16/9$ con error $o(k)$ y una interpolación cóncava dio $O(k^{7/8})$. La búsqueda ampliada en Zenodo reveló que ambos resultados para Sidon quedaban superados. El promedio cúbico de una función afín con signo también coincidía con una idea publicada. Al variar la función en bases de polinomios se observó una aproximación a una onda trigonométrica. Esa exploración sugirió el núcleo final. La prueba lo trata de forma exacta.

## Comprobaciones reproducibles

En este directorio, con Python 3.10 o posterior y solo la biblioteca estándar,

```text
python comprobar.py
python pares.py
```

* [comprobar.py](comprobar.py) evalúa identidades racionales obtenidas por integración por partes, comprueba los factores del desarrollo de la norma y encierra $C$ entre $0.2691910867592$ y $0.2691910867593$.
* [pares.py](pares.py) contrasta por dos métodos 2376 integrales de conteos con átomos desplazados en 792 configuraciones que satisfacen la restricción acumulada. En 410 de ellas se repite alguna diferencia positiva. En 200 integrales alguna distancia repetida contribuye con peso positivo.

Son controles auxiliares. La prueba de los restos asintóticos y de la optimización está en los textos matemáticos.

## Cuestión pendiente

La construcción promediada de Garcia-Milà pierde al menos $(2k)^{3/4}/50$ frente al polinomio con coeficiente lineal $16/9$. Queda por cerrar la distancia entre los órdenes $3/4$ y $5/6$ para ese modelo. Para atacar el exponente general del problema 30 habría que explotar restricciones de cada conjunto individual que se pierden al sustituir las multiplicidades por sus medias. Una posibilidad es estudiar las restricciones conjuntas sobre tres marcas que imponen las diferencias ya ocupadas en los extremos.

Valentín Ayesa encargó y autorizó la investigación y su envío. OpenAI Codex (GPT-6) desarrolló la propuesta, la redacción y el código. Otras instancias de GPT-6 efectuaron revisiones adversariales. No se declara verificación humana ni formalización en Lean.
