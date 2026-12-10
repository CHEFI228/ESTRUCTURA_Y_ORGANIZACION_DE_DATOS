# Autor: Luis Ángel Basilio Ruiz
"""
class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.izquierda = None
        self.derecha = None 
#Crear los nodos
raiz = Nodo(10)
raiz.izquierda = Nodo(3)
raiz.derecha = Nodo(20)

print("Raiz: ", raiz.dato)
print("Izquierda: ", raiz.izquierda.dato)
print("Derecha: ", raiz.derecha.dato)
"""
"----------------------------------------"
#Recorrido de un arbol
class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.izquierda = None
        self.derecha = None

def preorden(nodo):
    if nodo:
        print(nodo.dato, end=" ")
        preorden(nodo.izquierda)
        preorden(nodo.derecha)

def inorden(nodo):
    if nodo:
        inorden(nodo.izquierda)
        print(nodo.dato, end=" ")
        inorden(nodo.derecha)

def postorden(nodo):
    if nodo:
        postorden(nodo.izquierda)
        postorden(nodo.derecha)
        print(nodo.dato, end=" ")

#Crear el arbol
raiz = Nodo(10)
raiz.izquierda = Nodo(5)
raiz.derecha = Nodo(6)
raiz.izquierda.izquierda = Nodo(8)
raiz.derecha.derecha = Nodo(9)

print("El preorden es: ", preorden(raiz))
print()
print("El inorden es: ")
inorden(raiz)
print()
print("El postorden es: ")
postorden(raiz)