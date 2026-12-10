# Autor: Luis Ángel Basilio Ruiz
capacidad = 4
cola =[]

def enqueue(elemento):
    global cola
    if len(cola) == capacidad:
        print("ISFULL !ERROR!-no puedes agregar el: ", elemento)
    else:
        cola.append(elemento)
        print("Se añadido el: ", elemento)

def dequeue():
    global cola
    if len(cola) == 0:
        print("ISEMPTY: Esta vacia, no puedes eliminar")
    else:
        eliminado = cola.pop(0)
        print("El eliminado es: ", eliminado)

def mostrar_elemento():
    if len(cola) == 0:
        print("ISEMPTY: La cola esta vacia")
    else:
        print("El primer elemento es: ", cola[0])
        print("El ultimo elemento es: ", cola[-1])

while True:
    print("---MENU PRINCIPAL---")
    print("1. Agregar caracteres(ENQUEUE)")
    print("2. Consultar extremos(FRONT Y REAR)")
    print("3. Eliminar caracteres(DEQUEUE)")
    print("4. Mostrar cola")
    print("5. Salir")

    opcion = input("Selecciona una opcion del menu: ")

    if opcion == "1":
     dato = input("Ingresa un dato separado por espacio: ")
     elemento_dato = dato.split()
     for elemento in elemento_dato:
      enqueue(elemento)

    elif opcion == "2":
     mostrar_elemento()
     
    elif opcion == "3":
     dequeue()

    elif opcion == "4":
     print("La cola es: ",cola)

    elif opcion == "5":
       print("HASTA LUEGO, FUTURO TONY STARK")
       break

    else:
       ("!ERROR!, VUELVE A SELECCIONAR UNA OPCION DEL 1-5")