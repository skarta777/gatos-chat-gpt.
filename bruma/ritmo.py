"""Curvas temporales para tomas cortas.
Referencia conceptual: https://paullabs.github.io/historias-em-codigo/editor-de-curvas/
"""
def pulso(x, a=.695, b=.29):
    if x <= 0: return 0.
    if x >= 1: return 1.
    # Invertir la coordenada de tiempo antes de calcular el desplazamiento.
    lo, hi = 0., 1.
    for _ in range(24):
        u = (lo+hi)/2
        if u**3 + 3*u*(1-u)*((1-u)*a+u*b) < x:
            lo = u
        else:
            hi = u
    return u*u*(3-2*u)

def recorrido(x):
    # Dos impulsos solapados y deriva sostenida, en tiempo normalizado.
    x = max(0., min(1., x))
    return .24*x + .39*pulso(x/.72) + .37*pulso((x-.28)/.72)
