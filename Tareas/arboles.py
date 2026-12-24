class Nodo:
    def __init__(self, data, izq=None, der=None):
        self.data = data
        self.izq = izq
        self.der = der

def iterador(arbol):
    if arbol is not None:
        yield from iterador(arbol.izq)
        yield arbol.data
        yield from iterador(arbol.der)