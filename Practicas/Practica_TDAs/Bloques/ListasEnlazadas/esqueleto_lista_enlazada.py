from typing import Any

class _Nodo:
    def __init__(self, dato: Any = None, prox=None):
        self.dato = dato
        self.prox = prox

    def __str__(self) -> str:
        return str(self.dato)

class ListaEnlazada:
    def __init__(self) -> None:
        """Crea una lista enlazada vacia"""
        self.prim = None        # referencia al primer nodo
        self.len = 0            # cant de elementos de la lista

    def __str__(self) -> str:
        elementos = []
        actual = self.prim
        while actual is not None:
            elementos.append(str(actual.dato))
            actual = actual.prox
        lista_final = " -> ".join(elementos)
        return str(lista_final)

    def __len__(self):
        return self.len

    def insert(self, i: int, x: Any) -> None:
        """Inserta el elemento x en la posición i.
        Si la posición es inválida, imprime un error y retorna inmediatamente."""

        if i < 0 or i > self.len:
            print("Posicion Invalida")
            return

        nuevo = _Nodo(x)

        if i == 0:
            #Inserta el novo al principio
            nuevo.prox = self.prim
            self.prim = nuevo
        else:
            #buscar el nodo anteriori a la posicion deseada
            n_ant = self.prim
            for _ in range(1, i):
                if n_ant is None:
                    return
                n_ant = n_ant.prox
                # intercalar el nuevo nodo
            if n_ant is not None:
                nuevo.prox = n_ant.prox
                n_ant.prox = nuevo
        self.len += 1

    def pop(self, i: int | None = None) -> Any:
        """Elimina el nodo de la posición i y devuelve el dato contenido.
        Si i está fuera de rango, muestra un mensaje de error y retorna
        inmediatamente. Si no se recibe la posición, elimina y devuelve
        el último elemento."""
        if i is None:
            i = self.len - 1

        if i < 0 or i >= self.len:
            print("posicion fuera de rango")
            return

        if i == 0:
            assert self.prim is not None
            dato = self.prim.dato
            self.prim = self.prim.prox
        else:
            n_ant = self.prim
            assert n_ant is not None
            n_act = n_ant.prox
            for _ in range(1, i):
                assert n_act is not None
                n_ant = n_act
                n_act = n_ant.prox

            assert n_act is not None
            dato = n_act.dato
            n_ant.prox = n_act.prox 

        self.len -= 1 
        return dato


    def remove(self, x: Any) -> None:
        """Borra la primera aparición del valor x en la lista.
        Si x no está en la lista, imprime un mensaje de error y retorna
        inmediatamente."""        

        if self.prim is None:
            print("La lista esta vacia")
            return
        elif self.prim.dato == x:
            self.prim = self.prim.prox
        else:
            n_ant = self.prim
            n_act = n_ant.prox
            assert n_act is not None

            while n_act.prox is not None and n_act.dato != x:
                n_ant = n_act
                n_act = n_ant.prox

            if n_act is None:
                print("El elemento no se encuentra en la lista")
                return
            
            n_ant.prox = n_act.prox
        self.len -= 1


    def append(self, x: Any) -> None:
        """Agrega un elemento al final de la lista.
        Si la lista esta vacia, lo agrega en la primera posicion."""
        nuevo = _Nodo(x)
        if self.prim is None:
            assert self.prim is not None
            self.prim.prox = nuevo
        else:
            n_ant = self.prim
            while n_ant.prox is not None:
                n_ant = n_ant.prox
            n_ant.prox = nuevo

            self.len += 1

    def index(self, x: Any) -> int | None:
        """Devuelve la poscion del elemento x en la lista. Si no se encuentra, se imprime un error."""
        n_act = self.prim
        pos = 0

        while n_act is not None:
            if n_act.dato == x:
                return pos
            n_act = n_act.prox
            pos += 1

        print("El elemento no esta en la lista")
        return None

    def marcar_todos(self, buscado: Any, nuevo: Any) -> None:
        """Reemplaza todas las apariciones de buscado por nuevo. No cambia la cantidad de nodos de la lista"""
        if self.prim is None:
            return
        else: 
            n_ant = self.prim
            while n_ant is not None:
                if n_ant.dato == buscado:
                    n_ant.dato = nuevo
                n_ant = n_ant.prox

# lista1 = ListaEnlazada()
# lista1.insert(0,"buscado")
# lista1.append("usado")
# lista1.append("buscado")
# lista1.append("usado")
# lista1.append("buscado")
# lista1.marcar_todos("buscado", "nuevo")

# print(lista1)

    def sacar_menores_que(self, limite: int) -> int:
        """Elimina de la lista a todos los numeros estrictamente menores que Limite, recorriendo una sola
        vez la lista. Devuelve cuantos elementos quito."""
        contador = 0
        if self.prim is None:
            print("la lista esta vacia")
            return 0
        else:
            while self.prim is not None and self.prim.dato < limite:
                self.prim = self.prim.prox
                contador += 1
                self.len -= 1

            if self.prim is not None:
                n_ant = self.prim
                n_act = n_ant.prox
                
                while n_act is not None:
                    if limite > n_act.dato:
                        n_ant.prox = n_act.prox
                        n_act = n_ant.prox
                        contador += 1
                        self.len -= 1
                    else:
                        n_ant = n_act
                        n_act = n_ant.prox
            return contador

    
