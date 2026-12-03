from typing import Any

#Ejercicio 1
class _Nodo:
    def __init__(self, dato: Any = None, prox=None):
        self.dato = dato
        self.prox = prox

    def __str__(self) -> str:
        return str(self.dato)

#Ejercicio 2
def ver_lista( nodo: _Nodo | None) -> None:
    while nodo is not None:
        print(nodo)
        nodo = nodo.prox



# inicializacion de las variables ej1
n_ana = _Nodo("Ana")
n_bruno = _Nodo("Bruno")
n_carla = _Nodo("Carla")

#cadena a formar (ana --> bruno --> carla) ej1
n_ana.prox = n_bruno
n_bruno.prox = n_carla

#salida ej2
# ver_lista(n_ana)

#salida ej3
# n_ana.prox = n_carla
# ver_lista(n_ana)

# hacer este cambio alcanza para desplazar el nodo n_bruno del medio y solo tener ana y carla. Ya que al cambiar la referencia al proximo nodo de
# ana, bruno queda fuera de la lista de nodos enlazados, pero no es borrado, ya que si hacemos un print (n_bruno.prox) vamos a ver que su referencia sigue intacta.

#Ejercicio 5
lista = n_ana
lista = lista.prox
lista = n_ana.prox.prox

ver_lista(lista)


# salidas para comprobarla ej1
# print(n_ana)
# print(n_ana.prox)
# print(n_ana.prox.prox)
# print(n_bruno.prox.prox is None)

