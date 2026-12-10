# Autor: Luis Ángel Basilio Ruiz
"""
capacidad_maxima = 5
pila = []

#elemetnos
#isempty
def isEmpty():
    return len(pila) == 0

def isFull():
    return len(pila) == capacidad_maxima

def push(elemento):
    if isFull():
        print("No se puede agregar elementos")
    else:
        pila.append(elemento)
        print("Se agrego correctamente el elemento")

def pop():
    if isEmpty():
        print("No se puede eliminar nada")
        return None
    else:
        elemento_eli = pila.pop()
        print("Se ha eliminado correctamente", elemento_eli)
        return elemento_eli

def peek():
    if isEmpty():
        print("La pila esta vacia, no hay elemento en la cima")
        return None
    else:
        return pila[-1]
    
print("La pila esta vacia", isEmpty())
push(10)
push(20)
push(30)
push(40)
push(50)
print(pila)
print("¿La pila esta llena?", isFull())
print("La cima es: ", peek())
pop()
print(pila)
"""

capacidad_maxima = int(input("Ingresa la capacidad de la pila: "))
pila = []

#elemetnos
#isempty
def isEmpty():
    return len(pila) == 0

def isFull():
    return len(pila) == capacidad_maxima

def push(elemento):
    if isFull():
        print("No se puede agregar elementos")
    else:
        pila.append(elemento)
        print("Se agrego correctamente el elemento")

def pop():
    if isEmpty():
        print("No se puede eliminar nada")
        return None
    else:
        elemento_eli = pila.pop()
        print("Se ha eliminado correctamente", elemento_eli)
        return elemento_eli

def peek():
    if isEmpty():
        print("La pila esta vacia, no hay elemento en la cima")
        return None
    else:
        return pila[-1]
    
print("La pila esta vacia", isEmpty())
for i in range(capacidad_maxima):
    agregar = int(input("Agregar un valor: "))
    push(agregar)
print(pila)

