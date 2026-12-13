# Practica 3: TAD - Pilas y Colas

## Bloque 1 - Preparacion Pilas

### Ejercicio 1

#### Imaginá una pila de bandejas en un comedor. Solo podés apoyar una bandeja arriba ( push ) o
#### sacar la de arriba ( pop ).
#### Partís de una pila vacía y ocurren estas operaciones, en este orden:

1. push("Ana")
2. push("Bruno")
3. push("Carla")
4. pop()
5. push("Diego")
6. pop()
7. pop()
Respondé en papel (sin programar):
1. Después del paso 3, ¿quién está en el tope? Dibujá la pila.
2. ¿Qué valor devuelve cada pop (pasos 4, 6 y 7)?
3. Al terminar, ¿qué queda en la pila? ¿Quién está en el tope?

1 - "Carla"
    "Bruno"
    "Ana"

2 - 4) "Carla"
    6) "Diego"
    7) "Bruno"

3 - "Ana"


### Ejercicio 2

Suponé que ya existe una clase Pila con esta interfaz:
isEmpty() → True si no hay elementos, False si hay al menos uno
push(x) → apila x (lo deja en el tope)
pop() → saca y devuelve el tope; si la pila está vacía, imprime "La pila está vacía" y
no devuelve un elemento útil.

Sin ejecutar código, escribí qué imprime / qué valor aparece en cada línea marcada:

p = Pila()
print(p.isEmpty())      # (a)
p.push(10)
p.push(20)
p.push(30)
print(p.isEmpty())      # (b)
print(p.pop())          # (c)
print(p.pop())          # (d)
p.push(40)
print(p.pop())          # (e)
print(p.pop())          # (f)
print(p.pop())          # (g)
print(p.isEmpty())      # (h)

Para cerrar, en una o dos oraciones: ¿por qué el 30 sale antes que el 10 , si el 10 se apiló
primero?

Sale primero el 30 ya que en las Pilas, el primero que se apila es el ultimo que sale. Como el push del 30
se hizo luego, el 30 va a tener prioridad de salir antes.

a - True
b - False
c - 30
d - 20
e - 40
f - 10
g - Error
h - True

## bloque 2 - Preparacion Colas
### Ejercicio 7

En un taller de bicicletería atienden en orden de llegada. Operaciones:
insert(nombre) : la persona se pone al final
remove() : atienden a quien está al frente y esa persona sale de la cola
Partís de cola vacía y ocurre exactamente la misma secuencia de llegadas y salidas del
ejercicio 1:

1. insert("Ana")
2. insert("Bruno")
3. insert("Carla")
4. remove()
5. insert("Diego")
6. remove()
7. remove()

Respondé en papel:

1. Después del paso 3, ¿quién está al frente y quién al final?
2. ¿Qué nombre devuelve cada remove (pasos 4, 6 y 7)?
3. Al terminar, ¿quién queda en la cola?
4. Compará con el ejercicio 1: con las mismas llegadas, el paso 4 saca a personas distintas
en la pila y en la cola. Explicá por qué en una oración.

1 -  Frente ->  "ana", "bruno", "carla" <- Final
2 - 4) "Ana"
    6) "Bruno"
    7) "Carla"
3 - "Diego"
4 - Saca a personas diferentes, porque en la Pila, el ultimo que entra es el primero que sale, y 
    en la Cola, el primero que entra, es el primero que sale.

### Ejercicio 8
Suponé la interfaz:
isEmpty()
insert(x) : encola al final
remove() : saca y devuelve el frente; si está vacía, imprime "La cola está vacía"

Escribí qué sale en cada marca:

c = Cola()
print(c.isEmpty()) # (a)
c.insert(10)
c.insert(20)
c.insert(30)
print(c.isEmpty()) # (b)
print(c.remove()) # (c)
print(c.remove()) # (d)
c.insert(40)
print(c.remove()) # (e)
print(c.remove()) # (f)
print(c.remove()) # (g)
print(c.isEmpty()) # (h)

Este guión es idéntico al del ejercicio 2, cambiando push / pop por insert / remove . Compará
las dos listas de respuestas: ¿en cuáles de las ocho marcas coinciden y en cuáles no?

a - True
b - False
c - 10
d - 20 
e - 30
f - 40
g - La cola esta vacia
h - True

Coinciden unicamente en A, B, G y H.

### ejercicio 12
Cierre de los bloques preparatorios. Cargá los valores 1, 2, 3, 4, 5 en ese orden, primero
en una Pila y después en una Cola , y vaciá cada una mostrando lo que sale.
1. Escribí las dos salidas, una al lado de la otra.
2. Completá este cuadro con lo que hiciste en los ejercicios 4, 5, 9 y 10:

1 - 
p = Pila()
for i in (1,2,3,4,5):  
    p.push(i) 
print(p.items) <--- [1,2,3,4,5]
while p.isEmpty() != True:
    print(p.pop()) <--- 5, 4, 3, 2, 1

c = Cola()
for i in (1,2,3,4,5):
    c.insert(i) <--- [1,2,3,4,5]
print(c.items)
while c.isEmpty() != True:
    print(c.remove()) <--- 1, 2, 3, 4, 5

2 -                                 PILA                        COLA
metodo para agregar:                Push()                      insert()
metodo para borrar:                 pop()                       remove()
operacion de lista al agregar:      append()                    append()
    "      "   "   "  sacar:        pop()                       pop(0)
que elemento sale primero:          el ultimo que entro         el primero que entro
![alt text](image.png)


3 - En una de las cuatro operaciones de lista del cuadro, el tiempo depende de cuántos
elementos hay guardados; en las otras tres, no. Identificá cuál es y explicá por qué.
Esa operación cara es el problema que resuelven los dos bloques que siguen, cambiando la
representación interna: en lugar de una lista de Python, nodos enlazados.

el remove. ya que este metodo es tiempo lineal, y mientras mas grande sea la lista, mas va a tardar en completar la operacion. Utilizar nodos enlazados, va a ayudar a que esto se vuelva de tiempo constante.

### ejercicio 14
Este ejercicio se resuelve en papel. Partiendo de una PilaEnlazada vacía:
p = PilaEnlazada()
p.push("A")
p.push("B")
p.push("C")
p.pop()
p.push("D")

1. Dibujá la cadena de nodos y la referencia tope después de cada una de las cinco
operaciones, usando la notación de cajas y flechas de arriba.
2. En el pop , ¿cuántos nodos hubo que recorrer para llegar al que se sacó?
3. Compará con el ejercicio 12: el remove de la Cola con listas se ponía más lento a
medida que crecía la estructura. ¿Le pasa lo mismo al pop de esta pila? ¿Por qué?

[A | /] (siendo A el tope)

[B | *] ---> [A | /] (siendo B el tope)

[C | *] ---> [B | /] ---> [A | /] (siendo C el tope)

[B | *] ---> [A | /] (siendo B el tope)

[D | *] ---> [B | /] ---> [A | /] (siendo D el tope)

2 - Ninguno, ya que accede derecho al tope

3 - No, no pasa lo mismo, ya que pop es de tiempo constante, no se vuelve mas lenta si la estructura el grande