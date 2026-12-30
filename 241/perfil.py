"""Exploración de una discretización. No certifica el óptimo continuo.

Usa el gradiente de n veces la suma de cuadrados de la convolución
de p consigo misma, restringido al hiperplano de masa uno.
Se comprueba al final que el vector hallado es positivo.
"""
import numpy as np
from scipy.optimize import minimize
from scipy.signal import fftconvolve as conv


def perfil(n=2000):
    def opt(q):
        p=q-q.mean()+1/n
        c=conv(p,p); f=n*(c@c); g=4*n*conv(c,p[::-1])[n-1:2*n-1]
        return f,g-g.mean()
    q=minimize(opt,np.zeros(n),jac=True,method="L-BFGS-B",options={"ftol":1e-15,"gtol":1e-11}).x
    p=q-q.mean()+1/n
    x=(np.arange(n)+0.5)/n-0.5
    p=(p+p[::-1])/2
    assert p.min() > 0 and abs(p.sum()-1) < 1e-10
    v=p@x**2
    return p,x/np.sqrt(v)


def costes(p,x):
    n=len(p)
    g=conv(p,p)
    l=2/(n*(g@g))
    w=[conv(conv(p,p),p),conv(conv(p,p),p*x),conv(conv(p,p*x),p*x),conv(conv(p*x,p*x),p*x)]
    return l*len(p)*np.array([t@t for t in w]), p@x**4


if __name__=="__main__":
    for n in (100,500,2000,8000):
        p,x=perfil(n)
        suma=conv(p,p)
        energia=n*(suma@suma)
        triple=n*conv(suma,p)
        centro=triple[n-1:2*n-1]
        errores,m4=costes(p,x)
        print(f"n={n}  energia={energia:.10f}  constante={(2/energia)**(1/3):.10f}")
        print(f"desvio central={max(abs(centro-energia)):.3g}  ascenso exterior={max(0.,max(np.diff(triple[2*n-2:]))):.3g}")
        print("correcciones de sexto orden", errores, "momento cuarto normalizado",m4)
