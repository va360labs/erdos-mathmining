"""Controles finitos independientes. Python 3.10 o posterior, sin dependencias.

No se usan estos cálculos como premisas de los teoremas.
"""
from itertools import product

def prueba_fibras(d_u,d_a):
    """Prueba exhaustiva para un factor común y uno privado cuadráticos.

    Para cada F densa se busca una pareja diagonal de fibras válida para
    CUALQUIER valor de las dos diferencias privadas, sin usar la prueba
    por promedios del manuscrito.
    """
    nu,na=2**d_u,2**d_a
    d=4*nu*na
    mascaras=[f for f in range(1<<d) if 2*f.bit_count()>d]
    def posicion(u,a,c):
        return 2*((u*na+a)*2+c)
    def vale(f,i,j):
        x=(f>>i)&3
        y=(f>>j)&3
        # Intersección no vacía para las dos traslaciones posibles del bit privado.
        return (x & y) and (x & ((y>>1)|((y&1)<<1)))
    pruebas=0
    for linea,cte,v,alfa,beta in product(range(nu*na),range(2),range(nu),range(na),range(na)):
        def g(u,a):
            return ((linea&(u*na+a)).bit_count()&1)^cte
        if g(v,alfa)!=g(v,beta):
            continue
        opciones=set()
        for u,a,b,c in product(range(nu),range(na),range(na),range(2)):
            if g(u,a)!=g(u,b):
                continue
            c2=c^g(u,a)
            opciones.add((posicion(u,a,c),posicion(u^v,a^alfa,c2),
                          posicion(u,b,c),posicion(u^v,b^beta,c2)))
        for f in mascaras:
            if not any(vale(f,i,j) and vale(f,k,l) for i,j,k,l in opciones):
                raise AssertionError((linea,cte,v,alfa,beta,f))
        pruebas+=len(mascaras)
    print("Sistemas densos comprobados con dimensiones",d_u,d_a,pruebas,flush=True)

def prueba_grados():
    """Se recorren todos los polinomios de grado a lo sumo tres en cuatro bits.

    Se agrupan las parejas de valores opuestos por la tabla de su producto.
    """
    # Tres variables libres en una cara, una cuarta para la arista opuesta.
    patrones=set()
    for f in range(1<<16):
        # En cuatro bits, la suma módulo dos de la tabla es el coeficiente del monomio total.
        if f.bit_count()%2==0:
            patrones.add((f&255)&(f>>8))
    # Para un ejemplo agudo de grado 10, los cinco primeros bits
    # fuerzan la primera pareja y los otros cinco la segunda.
    def par(x):
        a,b,c,d,e=((x>>i)&1 for i in range(5))
        def p(j):
            return (a*b*c)^(j*(1^(d*e)))
        return p(0)*p(1)
    completas=sum(par(x)*par(x>>5) for x in range(1024))
    if completas!=1:
        raise AssertionError(completas)
    print("Patrones de dos aristas opuestas en cuatro bits",len(patrones))
    print("Ejemplo de soporte mínimo",completas,"de 1024")

def ejemplo_correlacion():
    """Busca por fuerza bruta dos direcciones densas cuyos signos correlacionan positivamente."""
    densas=[f for f in range(1<<16) if f.bit_count()==10]
    for f,g in product(densas,repeat=2):
        if (f&(f>>8)&g&(g>>8))!=0:
            continue
        suma=0
        for x,i,j in product(range(8),range(2),range(2)):
            suma+=(2*((f>>(x+8*j))&1)-1)*(2*((g>>(x+8*i))&1)-1)
        if suma>0:
            print("Contraejemplo a la correlación no positiva",f,g,suma,"/ 32",flush=True)
            return
    raise AssertionError("Falta el ejemplo")

def prueba_cociente():
    """Ejemplo finito de la sección 3 del apéndice con traslaciones distintas.

    Los valores de T son triples de bits. El cociente olvida el bit inferior
    y la imagen de N comprende los dos bits inferiores.
    """
    from collections import defaultdict
    def h(u,a):
        x,y,z=a&1,(a>>1)&1,(a>>2)&1
        return (((u*x)^x)<<2) | ((y*z)<<1) | (z*u)
    def estado(u,a,c,q,t):
        x,y=a&1,(a>>1)&1
        return u,c,t,u^x^y,x,y,h(u,a)^q
    fibras=defaultdict(set)
    for u,a,c,q,t in product(range(2),range(8),range(2),range(4),range(8)):
        fibras[estado(u,a,c,q,t)].add((a,q))
    for libre in (0,1):
        imagen=set()
        for sigma,puntos in fibras.items():
            u,c,t,r,x,y,b=sigma
            lam=((u^x)<<2)|((u^y)<<1)|libre
            meta=(u^1,c^r,t^b,r,x^1,y,b^lam)
            imagen.add(meta)
            for desplazamiento in (1,5):
                trasladados=set()
                for a,q in puntos:
                    salto=lam^h(u,a)^h(u^1,a^desplazamiento)
                    if salto>=4:
                        raise AssertionError("El salto no está en la imagen de N")
                    trasladados.add((a^desplazamiento,q^salto))
                if trasladados!=fibras.get(meta):
                    raise AssertionError("La fibra no es biyectiva")
        if imagen!=set(fibras):
            raise AssertionError("Los estados no se permutan")
    print("Estados revisados para cada representante del cociente",len(fibras))

def limite_cuartico():
    """Comprueba la imagen no afín y sus fibras para cinco direcciones."""
    def productos(x):
        a,b,c=x&1,(x>>1)&1,(x>>2)&1
        return (a*b) | ((a*c)<<1) | ((b*c)<<2)
    imagen={productos(x) for x in range(8)}
    if imagen!={0,1,2,4,7}:
        raise AssertionError(imagen)
    representantes={productos(x):x for x in range(8)}
    def trozos(v):
        return [representantes[v & (1<<j)] for j in range(3)]
    def evaluar(x,datos):
        y=0
        for (i,j),a in datos.items():
            if x>>i&1 and x>>j&1:
                y^=productos(a)
        return y
    for t,b,c in product(range(8),repeat=3):
        datos=dict(zip(((2,3),(2,4),(3,4)),trozos(t)))
        for j in range(3):
            datos[0,j+2]=trozos(b)[j]
            datos[1,j+2]=trozos(c)[j]
        valores=set()
        for v in range(8):
            datos[0,1]=v
            a0,a1,a2,a3=[evaluar(28+r,datos) for r in range(4)]
            if (a0,a0^a1,a0^a2)!=(t,b,c):
                raise AssertionError((t,b,c))
            valores.add(a0^a1^a2^a3)
        if valores!=imagen:
            raise AssertionError(valores)
    print("Fibras con segunda diferencia de cinco valores",8**3)

if __name__=="__main__":
    limite_cuartico()
    prueba_cociente()
    prueba_grados()
    ejemplo_correlacion()
    prueba_fibras(0,1)
    prueba_fibras(1,1)
    prueba_fibras(0,2)
