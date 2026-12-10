# Autor: Luis Ángel Basilio Ruiz
capacidad_maxima = int(input("Ingresa la capacidad de la pila: "))
pila = []

def isEmpty():
    return len(pila) == 0

def isFull():
    return len(pila) == capacidad_maxima

def push(elemento):
    if isFull():
        print("No se puede agregar elementos, la pila esta llena")
    else:
        pila.append(elemento)
        print("Se agrego correctamente el elemento")

def pop():
    if isEmpty():
        print("No se puede eliminar nada, la pila esta vacia")
        return None
    else:
        elemento_eli = pila.pop()
        print("Se ha eliminado los elementos dentro de la pila correctamente", elemento_eli)
        return elemento_eli

def peek():
    if isEmpty():
        print("La pila esta vacia, no hay elemento en la cima")
        return None
    else:
        return pila[-1]

while True:
    print("MENU-PRINCIPAL")
    print("1. isEmpty: Comprobar si la pila esta vacia")
    print("2. isFull: Comprobar si la pila esta llena")
    print("3. Push: Agregar un elemento")
    print("4. Pop: Eliminar un elemento")
    print("5. Peek: Ver el elemento en la cima")
    print("6. Mostrar pila")
    print("7. Salir del menu")

    opcion = input("Selecciona una opcion: ")

    if opcion == "1":
        print("¿La pila esta vacia?", isEmpty())

    elif opcion == "2":
        print("¿La pila esta llena?", isFull())

    elif opcion == "3":
        elemento = int(input("Ingresa el elemento a agregar: "))
        push(elemento)

    elif opcion == "4":
        pop()

    elif opcion == "5":
        print("La cima es: ", peek())
       
    elif opcion == "6":
        print("La pila es: ",pila)

    elif opcion == "7":
        print("Hasta luego futuro programador ")
        break

    else: 
        print("ERROR, elige una opcion del 1 al 6")
