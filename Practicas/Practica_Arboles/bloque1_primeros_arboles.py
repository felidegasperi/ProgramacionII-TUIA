from typing import Any

class Tree:
    def __init__(self, cargo, left = None, right = None):
        self.cargo = cargo
        self.left = left
        self.right = right

    def __str__(self) -> str:
        return str(self.cargo)

    #inicio bloque 2 recursividad
    def cantidad(self) -> int:
        cantidad = 1
        if self.left is not None:
            cantidad += self.left.cantidad()
        if self.right is not None:
            cantidad += self.right.cantidad()
        return cantidad

    def hojas(self) -> int:
        if self.left is None and self.right is None:
            return 1
        else:
            cantidad = 0
            if self.left is not None:
                cantidad += self.left.hojas()
            if self.right is not None:
                cantidad += self.right.hojas()
            return cantidad

    def altura(self) -> int:
        if self.left is None and self.right is None:
            return 0
        else:
            alt = 0
            if self.left is not None and self.right is None:
                alt = 1 + self.left.altura()
            elif self.left is None and self.right is not None:
                alt = 1 + self.right.altura()
            else:
                alt = 1 + max(self.left.altura(), self.right.altura())
            return alt

    def es_completo(self) -> bool:
        if self.left is None and self.right is None:
            return True
        else:
            boolean = False
            if self.left is not None and self.right is None:
                return boolean
            elif self.right is not None and self.left is None:
                return boolean
            else:
                return (self.left.es_completo() and self.right.es_completo())

    def contiene(self, dato) -> bool:
        if self.cargo == dato:
            return True
        else:
            if self.left is not None and self.right is None:
                return self.left.contiene(dato)
            elif self.right is not None and self.left is None:
                return self.right.contiene(dato)
            elif self.left is None and self.right is None:
                return False
            else:
                return (self.left.contiene(dato) or self.right.contiene(dato))
        
    def suma(self) -> int:
        cant = self.cargo
        if self.left is not None:
            cant += self.left.suma()
        if self.right is not None:
            cant += self.right.suma()
        return cant

    def maximo(self) -> int:
        cant = self.cargo
        if self.left is not None:
            cant = max(cant, self.left.maximo())
        if self.right is not None:
            cant = max(cant, self.right.maximo())
        return cant
# fin bloque 2

#comienzo bloque 3
def pre_orden(arbol : Tree) -> None:
    if arbol is not None:
        print(arbol.cargo)
        pre_orden(arbol.left)
        pre_orden(arbol.right)

def in_orden(arbol: Tree) -> None:
    if arbol is not None:
        in_orden(arbol.left)
        print(arbol.cargo)
        in_orden(arbol.right)

def post_orden(arbol: Tree) -> None:
    if arbol is not None:
        post_orden(arbol.left)
        post_orden(arbol.right)
        print(arbol.cargo)

def en_lista(arbol: Tree) -> Any:
    if arbol is not None:
        lista = en_lista(arbol.left) + [arbol.cargo] + en_lista(arbol.right)
        return lista
    else:
        return []

# def es_par(arbol: Tree) -> list:
#     lista = []
#     pares = []
#     if arbol is not None:
#         lista = lista + en_lista(arbol)
#     for i in range(lista):
#         if lista[i] % 2 == 0:
#             pares.append(i)
#     return pares
                
                
def esta_vacio(arbol) -> bool:
    if arbol is None:
        return True
    else:
        return False



# izq = Tree("helecho")
# der = Tree("Potus")
# t = Tree("Sombra", izq, der)

# print(t.cargo)
# print(t.left.cargo)
# print(t.right.cargo)

# t2 = Tree("Sombra", Tree("Helecho"), Tree("Potus"))
# print(t2.right.cargo)

# print(esta_vacio(Tree("Aloe").left))


# arbol_ej4 = Tree("Aloe")

# encadenado = Tree("Plantas", Tree("Interior", Tree("Potus")))    
                                                                    
# h1 = Tree("Interior")
# h2 = Tree("Exterior")
# completo = Tree("Plantas", h1, h2)
# el unico caso de arbol binario completo, es el ultimo, ya que sus nodos tienen dos o ningun hijo.

#ej5
vivero = Tree("Vivero", Tree("Interior", Tree("Sombra",Tree("Helecho"),Tree("Potus")), Tree("Cactus")), Tree("Exterior", Tree("Arbustos"), Tree("Arboles", Tree("Jacaranda"))))

#ej11
estantes = Tree(12, Tree(30, Tree(5), Tree(18)),Tree(7,None,Tree(40)))

#ej14
# print(pre_orden(vivero))
# print("--------------")
# print(in_orden(vivero))
# print("--------------")
# print(post_orden(vivero))
