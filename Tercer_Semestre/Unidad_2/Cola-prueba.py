# Autor: Luis Ángel Basilio Ruiz
cola1 = []
cola2 = []
cola3 = []

while True: 
    print("MENU PRINCIPAL DE COLA")
    print("1. AGREGAR")
    print("2. SALIR ")

    opcion = input("Selecciona una opcion: ")

    if opcion == "1":
        while True:
            print("Menu Agregar")
            print("1. cola1")
            print("2. cola2")
            print("3. cola3")

            opcion = input("Selecciona una opcion: ")

            if opcion == "1":

             capacidad = int(input("Ingresa la capacidad: "))
             for i in range(capacidad):
               nombre = input("Ingresa nombres: ")
               cola1.append(nombre)
             print("La cola es: ", cola1)
             break

            elif opcion == "2":
            
             capacidad = int(input("Ingresa la capacidad: "))
             for i in range(capacidad):
              nombre = input("Ingresa nombres: ")
              cola1.append(nombre)
             print("La cola es: ", cola1)
             break

            elif opcion == "3":
               capacidad = int(input("Ingresa la capacidad: "))
               for i in range(capacidad):
                 nombre = input("Ingresa nombres: ")
                 cola1.append(nombre)
               print("La cola es: ", cola1)
               break
             

    elif opcion == "3":
        print("Hasta luego")
        break

    else:
        print("ERROR")