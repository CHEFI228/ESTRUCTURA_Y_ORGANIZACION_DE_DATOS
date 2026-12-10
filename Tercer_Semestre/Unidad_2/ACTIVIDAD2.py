# Autor: Luis Ángel Basilio Ruiz
capacidad_maxima = 5
pila = []

def push_estatica(pila, elemento):
   if isFull():
        print("No se puede agregar elementos, la pila esta llena")
   else:
        pila.append(elemento)
        print("Se agrego correctamente el elemento")

def peek(pila):
   if isEmpty(pila):
      return "Esta vacia no hay datos"
   return pila[-1]

def isFull():
    return len(pila) == capacidad_maxima

def isEmpty(pila):
    return len(pila) == 0

def pop(pila):
    if isEmpty(pila):
     print("La pila esta vacia, no se puede eliminar")
     return None
    return pila.pop()

"-------------------------------------------------------"

mi_pila = []

def push_dinamica(mi_pila, elementos):
    mi_pila.append(elementos)
    print("Apilado: ", elementos)

def tamaño(mi_pila):
   return len(mi_pila)

def isEmpty(mi_pila):
    return len(mi_pila) == 0

def peek(mi_pila):
   if isEmpty(mi_pila):
      return "Esta vacia no hay datos"
   return mi_pila[-1]

def pop(mi_pila):
    if isEmpty(mi_pila):
     print("La pila esta vacia, no se puede eliminar")
     return None
    return mi_pila.pop()

while True:
    print("M E N U - P R I N C I P A L")
    print("1. Pila estatica")
    print("2. Pila dinamica")
    print("3. Salir")

    opcion = input("Ingresa una opcion del menu: ")

    if opcion  == "1":
        while True:
            print("M E N U - E S T A T I C O")
            print("1. Agregar")
            print("2. Cima")
            print("3. Lleno?")
            print("4. Vacio?")
            print("5. Eliminar")
            print("6. Mostrar")
            print("6. Salir")

            opcion1 = input("Selecciona una opcion del menu: ")

            if opcion1 =="1":
               elemento = (input("Ingresa el elemento a agregar: "))
               push_estatica(pila, elemento)
               print("La pila estatica es: ", pila)

            elif opcion1 =="2":
              print("La cima es: ", peek(pila))
              print(pila)

            elif opcion1 =="3":
               print("¿La pila esta llena?", isFull())
               print(pila)

            elif opcion1 =="4":
                print("¿La pila esta vacia?", isEmpty(pila))
                print(pila)

            elif opcion1 =="5":
               print("Despilado: ", pop(pila))
               print(pila)

            elif opcion1 =="6":
               print("La pila es: ", pila)

            elif opcion1 =="7":
               print("Saliendo del menu estatico")
               break

            else:
               print("!ERROR! - ELIGE UNA OPCION DEL 1-7")

    elif opcion == "2":
        while True:
            print("M E N U - D I N A M I C O")
            print("1. Agregar")
            print("2. Tamaño")
            print("3. Vacio?")
            print("4. Cima")
            print("5. Eliminar")
            print("6. Mostrar")
            print("7. Salir")

            opcion2 = input("Selecciona una opcion del menu: ")

            if opcion2 =="1":
               elementos = (input("Ingresa el elemento a agregar: "))
               push_dinamica(mi_pila, elementos)
               print("La pila dinamica es: ", mi_pila)

            elif opcion2 =="2":
               print("El tamaño de la pila es: ",tamaño(mi_pila))
               print(pila)

            elif opcion2 =="3":
               print("¿La pila esta vacia?", isEmpty(mi_pila))
               print(pila)

            elif opcion2 =="4":
               print("La cima es: ", peek(mi_pila))
               print(pila)

            elif opcion2 =="5":
               print("Despilado: ", pop(mi_pila))
               print(pila)

            elif opcion2 =="6":
               print("La pila es: ", mi_pila)

            elif opcion2 =="7":
               print("Saliendo del menu dinamico")
               break

            else:
               print("!ERROR! - ELIGE UNA OPCION DEL 1-7")

    elif opcion == "3":
        print("HASTA LUEGO FUTURO INGENIERO")
        break

    else:
        print("!ERROR! - ELIGE UNA OPCION DEL 1-3")