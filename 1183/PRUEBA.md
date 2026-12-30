# Erdős–Ulam 1183(i) · Cota inferior para subretículos monocromáticos

Valentín Ayesa · 30 de diciembre de 2026 · Resultado parcial asistido por ordenador, para revisión. [Registro y antecedentes](RESEARCH.md).

Se colorean de rojo y azul todos los subconjuntos de un conjunto de $n$ puntos, incluido el vacío. Sea $f(n)$ el mayor número de miembros que se pueden garantizar en una familia monocromática cerrada por unión e intersección binarias. El [problema 1183(i)](https://erdosproblemaday.com/problem/1183) pregunta por el crecimiento de $f$.

## Teorema

Hay una constante absoluta $C$ tal que

$$f(n)\ge \frac{13}{20}n-C.$$

[Martini](https://erdosproblemaday.com/submission/vxzmxe) obtuvo $611/1000$ como coeficiente de $n$. Incluso aprovechando el redondeo de su certificado, que acredita una suma entera $k\ge 611m/500$ para prefijos con $2\le m\le63$, se deduce directamente una pendiente de $19/31$ al tomar el mínimo de $(\lceil611m/500\rceil-1)/(2m-2)$ en ese intervalo. Hasta $m=59$ basta $611m/500-1\ge38(m-1)/31$. Para $m=60,61,62,63$ las sumas mínimas por redondeo son $74,75,76,77$, con igualdad en la última razón. El cálculo de esta nota mejora ese coeficiente a $0{,}65$. La constante aditiva es tan grande que la comparación solo resulta útil asintóticamente. El orden de crecimiento permanece abierto.

El método de los prefijos, las construcciones por concatenación y duplicación y la transferencia mediante Ramsey proceden de [Uyar](https://www.aliuyar.dev/math/erdos-ulam-1183-monochromatic-sublattices/). La contribución aquí es una verificación finita para un coeficiente mayor. Aplicamos directamente al criterio de parada el descuento de un conjunto por ronda que ya figura en esos trabajos, contando solo los puntos añadidos. Se incluye una expresión para el término constante mediante un único número de Ramsey multicolor.

## 1. Construcciones para un conjunto de rangos

Un rango es el tamaño de un subconjunto. Para un conjunto finito $X$ de enteros no negativos definimos $D(X)$, una cota alcanzable del tamaño de una familia cerrada cuyos rangos pertenecen a $X$. Permitimos la familia vacía.

Ponemos $D(\varnothing)=0$ y $D(\{a\})=1$. Trasladamos los demás conjuntos restando su mínimo. Supongamos en adelante $\min X=0$ y $h=\max X>0$. Tomamos el máximo de los siguientes candidatos y lo truncamos a 1000.

1. $1+D(X\setminus\{h\})$.
2. Para cada $j\in X$ con $0<j<h$, la suma $D(X\cap[0,j])+D(X\cap[j,h])-1$.
3. Para cada uno de esos $j$ con $h-j\in X$, el doble $2D(\{i\in X:i+j\in X\})$.

En cada llamada recursiva desciende la diferencia entre el mayor y el menor rango, salvo en la normalización inicial. El truncamiento solo rebaja la garantía.

**Justificación.** Cuando $X$ no es vacío, construiremos una familia de al menos $D(X)$ miembros sobre $[\max X]$, con todos los rangos en $X$. Para deshacer una traslación de $a$, añadimos un mismo bloque inicial de $a$ puntos a cada conjunto, usando los puntos restantes para la familia de rangos trasladados. Esto respeta ambas operaciones. En el caso de un solo rango basta tomar el conjunto completo.

Para el primer candidato añadimos $[h]$ a la familia de rangos menores. Para el segundo construimos la primera familia sobre $[j]$. Construimos la segunda sobre los $h-j$ puntos siguientes con sus rangos reducidos en $j$ y adjuntamos $[j]$ a todos sus miembros. Cada miembro de la primera está contenido en cada miembro de la segunda. Así, la unión de ambas familias sigue cerrada y el único posible duplicado es $[j]$.

En el tercer caso la familia de partida se construye en $[h-j]$. Juntamos dos copias, una idéntica a la original y otra con los últimos $j$ puntos añadidos a todos los miembros. Las copias son disjuntas y los rangos permitidos incluyen los de ambas. Al tomar unión o intersección el bloque adicional aparece entero o queda fuera. La familia resultante sigue cerrada.

## 2. Lema finito de los prefijos

Para una palabra binaria de longitud $m$ numeramos sus posiciones desde $0$ hasta $m-1$. Sean $X$ e $Y$ las posiciones rojas y azules. Para cada fila de la tabla, toda palabra de longitud $L$ tiene un prefijo de longitud $2\le m\le L$ que cumple

$$q\bigl(D(X)+D(Y)-1\bigr)\ge p(m-1),$$

donde $X,Y$ se refieren solo a ese prefijo.

| $p/q$ | $L$ | Nodos visitados | Prefijos terminales |
|---|---|---|---|
| $6/5$ | 47 | 25 533 | 12 767 |
| $32/25$ | 98 | 5 391 013 | 2 695 507 |
| $13/10$ | 116 | 30 683 137 | 15 341 569 |

**Prueba computacional.** Por simetría fijamos la primera letra roja. El [verificador](verificar.cs) empieza en ella y aplica el procedimiento siguiente.

~~~text
visitar(palabra)
    si su longitud es al menos 2 y satisface la desigualdad
        registrar la longitud y devolver éxito
    si su longitud es 128
        devolver fallo
    exigir éxito para palabra seguida de rojo
    exigir éxito para palabra seguida de azul
~~~

El recorrido completo acaba con éxito en cada fila. Se conservan los [recuentos por longitud](SALIDA.txt). La longitud máxima registrada es $L$. Cada palabra de longitud $L$ empieza por un prefijo terminal, pues todo nodo no terminal presenta ambos hijos. Se comprueba también que, si $a_m$ cuenta los terminales de longitud $m$, entonces $\sum_m a_m 2^{L-m}=2^{L-1}$.

Las máscaras representan los subconjuntos de posiciones mediante el bit $i$ para el rango $i$. Tras normalizar, el corte superior en $j$ se representa desplazando la máscara $j$ posiciones a la derecha. La intersección bit a bit de esa máscara y la original da exactamente los rangos del tercer candidato. La tabla de memoria comprueba la igualdad de las claves completas. Dos máscaras que comparten posición en la tabla no se confunden. Solo el índice de memoria emplea multiplicación modular. Los tamaños calculados antes de truncar son a lo sumo 2000, y las potencias del recuento final se calculan con enteros sin límite fijo.

## 3. De los prefijos a una coloración arbitraria

Fijemos una fila de la tabla y pongamos $K=L-1$. Denotemos por $R=R^{(K-1)}_{2^{K-1}}(2K-2)$ el número de Ramsey de uniformidad $K-1$, con $2^{K-1}$ colores y objetivo $2K-2$.

Elegimos una coloración cuya mayor familia monocromática cerrada tiene tamaño $f(n)$. Tal coloración existe por finitud. Partimos de una base $B$ vacía. Mantenemos una familia cerrada por color, inicialmente formada por $\varnothing$ en su color y vacía en el otro. Todos sus miembros están contenidos en $B$.

Mientras haya al menos $R$ puntos fuera de $B$, los ordenamos y coloreamos cada subconjunto de $K-1$ de ellos mediante un vector. Su coordenada $j$ es el color original de $B$ unido a los primeros $j$ puntos de ese subconjunto, para $1\le j\le K-1$. Por Ramsey existe un conjunto de $2K-2$ puntos donde todos los vectores coinciden. Tomamos sus primeros $K$ puntos. Cualquier subconjunto de ellos con $j$ puntos, para $1\le j\le K-1$, se completa por la derecha hasta $K-1$ usando los últimos $K-2$ puntos como reserva. Por tanto el color al añadirlo a $B$ depende solo de $j$. Para $j=0,K$ hay una sola elección. Tenemos así una palabra de longitud $L$.

Elegimos un prefijo del lema y añadimos los primeros $d=m-1$ puntos a la base. Sobre estos $d$ puntos construimos las dos familias de la sección 1 y les adjuntamos la base anterior. Sus colores son los prescritos. Incorporamos cada familia a la acumulada de su mismo color. Todos los conjuntos anteriores están contenidos en todos los nuevos, lo que garantiza el cierre. El único conjunto que podría contarse dos veces es la antigua base y solo en su color. Luego la suma de tamaños crece en al menos $D(X)+D(Y)-1\ge (p/q)d$.

Quedan $r\le R-1$ puntos al terminar las rondas. Los añadimos uno a uno a la base, agregando cada base ampliada a la familia de su color. Ganamos exactamente $r$ miembros. La familia mayor garantiza

$$2 f(n)\ge 1+\frac{p}{q}(n-r)+r\ge 1+\frac{p}{q}n-\left(\frac{p}{q}-1\right)(R-1).$$

Para el teorema tomamos $p/q=13/10$ y $K=115$. En particular, sirve $C=\tfrac12(p/q-1)(R-1)$. Esta prueba usa el teorema finito de Ramsey en su forma multicolor habitual.

## 4. Cota finita cuando el color depende solo del tamaño

En el caso especial en que todos los conjuntos de igual tamaño tienen el mismo color, se garantiza para **todo** $n$ una familia de al menos

$$\left\lceil\max\left\{\frac{16n-58}{25},\ \frac{13n}{20}-\frac{173}{50}\right\}\right\rceil$$

miembros. Aquí se evita por completo el número de Ramsey.

Para verlo, el recorrido de la fila $32/25$ registra en cada nodo la diferencia

$$\delta=32(m-1)-25\bigl(D(X)+D(Y)-1\bigr).$$

Su máximo es 141. Se alcanza en una palabra de 39 letras con máscara roja hexadecimal `5316E2C765`, con $D(X)=D(Y)=22$. La igualdad se refiere a la recurrencia de la sección 1.

Dada la palabra de rangos de la coloración, se efectúan tantas rondas como sea posible con prefijos terminales, conservando la última letra como inicio del resto. Se intercambian los nombres de los colores para consultar el árbol si hace falta. Como el color solo depende del tamaño, las familias construidas en puntos nuevos tienen los colores indicados al adjuntarles la base. Cuando no queda ningún prefijo terminal, el resto es un nodo interno del árbol, incluida la posibilidad de una sola letra. Aplicamos la construcción a ese nodo completo. Al sumar las contribuciones de todas las rondas, el único déficit positivo posible es el del resto. Las dos familias suman al menos $1+(32n-141)/25$ miembros. La mitad, redondeada al entero superior, da el primer término.

Para el segundo término consumimos primero todos los prefijos terminales posibles de la fila $13/10$. El resto tiene a lo sumo 115 letras, esto es, $r\le114$ puntos por incorporar. Aplicamos al resto la estimación anterior para **la suma** de las dos familias. Descontando la posible repetición de la base, queda una suma total de al menos

$$1+\frac{13}{10}(n-r)+\frac{32r-141}{25}=\frac{13}{10}n-\frac{116}{25}-\frac{r}{50}\ge \frac{13}{10}n-\frac{173}{25}.$$

Dividir por dos y redondear vuelve a dar la garantía indicada.

## 5. Reproducción y alcance

Desde esta carpeta, con el SDK de .NET 10 y Python 3.10 o posterior, sin paquetes adicionales, se pueden ejecutar las siguientes comprobaciones.

~~~sh
dotnet run --file verificar.cs -c Release -- 6 5
dotnet run --file verificar.cs -c Release -- 32 25
dotnet run --file verificar.cs -c Release -- 13 10
python -X utf8 control.py
~~~

[El control en Python](control.py) implementa la recurrencia con tuplas de rangos y reconstruye familias concretas. Omite el truncamiento a 1000, que no afecta a los umbrales de estos controles. Comprueba el cierre tomando todas las parejas para las 1024 máscaras de diez rangos y reproduce por separado el árbol para $6/5$. Para $32/25$ examina todos los prefijos de una palabra que requiere las 98 letras con este criterio. Reconstruye y verifica dos familias de 67 y 60 miembros. Para $13/10$ repite ese control en una palabra de 116 letras y obtiene familias de 78 y 76 miembros. El recorrido exhaustivo de la fila principal corresponde al programa en C#.

La nota se limita a $f(n)$, que exige ambas operaciones. Para la función con solo uniones véase [Bhattacharjee, Mandal y Bhattacharya](https://arxiv.org/abs/2610.02833). La [base comunitaria](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml), el [registro de intentos](https://erdosproblemaday.com/problem/1183) y el [código de Martini](https://github.com/rolottr/erdos-1183-sublattice-bounds/tree/v0.2.0) se consultaron el 30 de diciembre de 2026 junto con búsquedas por título y por número de problema en la web y en DataCite. Esta revisión no establece prioridad.

OpenAI Codex (GPT-6) desarrolló el cálculo y redactó la demostración. Pendientes de revisión matemática externa y de formalización en Lean.
