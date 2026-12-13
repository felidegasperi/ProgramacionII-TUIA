class Pila:
    def __init__(self) -> None:
        self.items = []

    def isEmpty(self) -> bool:
        return (self.items == [])

    def push(self, item) -> None:
        self.items.append(item)

    def pop(self) -> None:
        if self.isEmpty():
            print("La pila esta vacia")
            return
        else:
            return self.items.pop()

def invertir_texto(texto: str) -> str:
    texto_invertido = ''
    p = Pila()
    if texto == "":
        return ''
    else:
        for i in texto:
            p.push(i)
        while p.isEmpty() == False:
            letra = p.pop()
            texto_invertido = texto_invertido + str(letra)

    return texto_invertido

