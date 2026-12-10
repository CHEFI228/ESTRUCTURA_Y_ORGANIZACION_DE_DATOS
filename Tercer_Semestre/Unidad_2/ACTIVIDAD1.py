# Autor: Luis Ángel Basilio Ruiz
capacidad_maxima = 5
pila = []
print("LA CAPACIDAD MAXIMA DE LA PILA ES DE 5")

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
    print("1. Ingresar")
    print("2. Pila vacia")
    print("3. Pila llena")
    print("4. Cima de la pila")
    print("5. Eliminar")
    print("6. Mostrar")
    print("7. Salir")

    opcion = input("Selecciona una opcion: ")

    if opcion == "1":
        elemento = int(input("Ingresa el elemento a agregar: "))
        push(elemento)

    elif opcion == "2":
        print("¿La pila esta vacia?", isEmpty())

    elif opcion == "3":
        print("¿La pila esta llena?", isFull())

    elif opcion == "4":
        print("La cima es: ", peek())

    elif opcion == "5":
        pop()
       
    elif opcion == "6":
        print("La pila es: ",pila)

    elif opcion == "7":
        print("Hasta luego futuro programador 😎")
        break

    else: 
        print("ERROR, elige una opcion del 1 al 6")
