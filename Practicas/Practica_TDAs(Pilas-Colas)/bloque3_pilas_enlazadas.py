from typing import Any

class _Nodo():
    def __init__(self, dato: Any = None, prox = None) -> None:
        self.dato = dato
        self.prox = prox


class PilaEnlazada():
    def __init__(self) -> None:
        self.tope = None

    def push(self, x) -> None:
        nodo = _Nodo(x)
        nodo.prox = self.tope
        self.tope = nodo

    def isEmpty(self) -> bool:
        return self.tope is None

    def pop(self) -> Any:
        if self.isEmpty():
            print("La pila esta vacia")
        else:
            assert self.tope is not None
            top = self.tope.dato
            self.tope = self.tope.prox
            return top


def vaciar_mostrando(p) -> None:
    while p.isEmpty() != True:
        elemento = p.pop()
        print(elemento)