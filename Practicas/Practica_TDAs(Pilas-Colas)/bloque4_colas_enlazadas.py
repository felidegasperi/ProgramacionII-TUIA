from typing import Any
from bloque2_colas import atender_todos

class _Nodo(): 
    def __init__(self, dato: Any = None, prox = None) -> None:
        self.dato = dato
        self.prox = prox

class ColaEnlazada():
    def __init__(self):
        self.head = None
        self.last = None

    def isEmpty(self) ->bool:
        return self.head is None

    def insert(self, x) -> None:
        nodo = _Nodo(x)
        if self.isEmpty():
            self.head = nodo
            self.last = nodo
        else:
            assert self.last is not None
            self.last.prox = nodo
            self.last = nodo


    def remove(self) -> Any:
        if self.head is None:
            print("La cola esta vacia")
        else:
            dato = self.head.dato
            self.head = self.head.prox
            if self.head is None:
                self.last = None
            return dato

c = ColaEnlazada()
c.insert("Ana")
c.insert("Bruna")
c.insert("Carla")
atender_todos(c)