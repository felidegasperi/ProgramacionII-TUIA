from typing import Any

class Cola:
    def __init__(self) -> None:
        self.items = []

    def isEmpty(self) -> bool:
        return self.items == []

    def insert(self, item: Any) -> None:
        self.items.append(item)

    def remove(self) -> None:
        if self.isEmpty():
            print("La cola esta vacia")
            return
        else:
            dato = self.items[0]
            self.items.pop(0)
        return dato
                    # cuando hay muchos elementos, la cola va a tardar mas en mover todos los elementos, ya que
                    # es de tiempo lineal, en cambio si utilizamos listas enlazadas, lo podemos convertir en tiempo constante
    
def atender_todos(cola : Cola) -> None:
    while cola.isEmpty() != True:
        persona = cola.remove()
        print(f"Atendido: {persona}")


c = Cola()
for i in (1,2,3,4,5):
    c.insert(i)
print(c.items)
while c.isEmpty() != True:
    print(c.remove())