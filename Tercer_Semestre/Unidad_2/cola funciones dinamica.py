# Autor: Luis Ángel Basilio Ruiz
#DEFINIR COLA
cola = []

#Agregar elemento
def enqueue(elemento):
    cola.append(elemento)
    print("Se ha agregado correctamente:", elemento)

def dequeue():
    if len(cola) == 0:
        print("No se puede eliminar, la cola esta vacia")
    else:
        xy = cola.pop(0)
        print("Se ha eliminado correctamente: ", xy)

def front():
    if len(cola) == 0:
        print("La cola esta vacia")
    else:
        print("El elemento del frente es: ", cola[0])

def rear():
    if len(cola) == 0:
        print("La cola esta vacia")
    else:
        print("El elemento final es: ", cola[-1])

def mostrar():
    print(cola)

xy = input("Ingresa los datos separados por un espacio: ")
elementos = xy.split()
for gy in elementos: 
    enqueue(gy)
mostrar()
front()
rear()
dequeue()
mostrar()