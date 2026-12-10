# Autor: Luis Ángel Basilio Ruiz
#PILA DINAMICA SIN DEF
"""
pila = []

pila.append(10)
pila.append(20)
pila.append(30)
print("La pila despues de apilar", pila)

if len(pila) > 0:
    elemento = pila.pop()
    print("Elemento despilado: ", elemento)
    print("La pila actual es: ", pila)

if len(pila) > 0:
    tope = pila[-1]
    print("La cima es: ", tope)

esta_vacia = len(pila) == 0
print("La pila esta vacia", esta_vacia)

tamaño = len(pila)
print("El tamaño es", tamaño)
"""
#AHORA CON DEF
pila = []

def isEmpty(pila):
    return len(pila) == 0

def push(pila, elemento):
    pila.append(elemento)
    print("Apilado: ", elemento)

def pop(pila):
    if isEmpty(pila):
     print("La pila esta vacia, no se puede eliminar")
     return None
    return pila.pop()

def peek(pila):
   if isEmpty(pila):
      return "Esta vacia no hay datos"
   return pila[-1]

def tamaño(pila):
   return len(pila)

push(pila, 8)
push(pila, 9)
push(pila, 10)
print("La pila esta vacia?", isEmpty(pila))
print("El tamaño de la pila es: ",tamaño(pila))
print("La cima es: ", peek(pila))
print("Despilado: ", pop(pila))
print("La pila es: ", pila)