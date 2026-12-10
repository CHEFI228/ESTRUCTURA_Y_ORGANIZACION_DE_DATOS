# Autor: Luis Ángel Basilio Ruiz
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

while True:
    print("MENU-PRINCIPAL")
    print("1. isEmpty: Comprobar si la pila esta vacia")
    print("2. Push: Agregar un elemento")
    print("3. Pop: Eliminar un elemento")
    print("4. Peek: Ver el elemento en la cima")
    print("5. Tamaño: Ver el tamaño de la pila")
    print("6. Mostrar pila")
    print("7. Salir del menu")

    opcion = input("Selecciona una opcion: ")

    if opcion == "1":
       print("¿La pila esta vacia?", isEmpty(pila))

    elif opcion == "2":
       elemento = int(input("Ingresa el elemento a agregar: "))
       push(pila, elemento)

    elif opcion == "3":
     print("Despilado: ", pop(pila))

    elif opcion == "4":
       print("La cima es: ", peek(pila))

    elif opcion == "5":
       print("El tamaño de la pila es: ",tamaño(pila))

    elif opcion == "6":
       print("La pila es: ", pila)

    elif opcion == "7":
       print("Hasta luego futuro programador ")
       break

    else:
     print("ERROR, elige una opcion del 1 al 6")