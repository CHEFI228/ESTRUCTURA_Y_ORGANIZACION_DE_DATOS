# Autor: Luis Ángel Basilio Ruiz
nombre = []
edad = []

while True:
    print("1. Insertar")
    print("2. Modificar")
    print("3. Buscar")
    print("4. Recorrido")
    print("5. Ordenar A-Z")
    print("6. Eliminar")
    print("7. Mostrar")
    print("8. SALIR")

    opcion = input("Elige una opcion del menu: ")

    if opcion == "1":
       while True:
        print("1. Nombre")
        print("2. Edad")
       
        opcion = input("Selecciona una opcion: ")
       
        if opcion == "1":
            nombres = input("Agregar una nueva persona: ")
            nombre.append(nombres)
                   
            print("La persona ah sido agregado correctamente")
            break
       
        elif opcion == "2":
            edades = input("Agregar una edad: ")
            edad.append(edades)
                                      
            print("La edad ah sido agregado correctamente")
            break
                

    elif opcion == "2":
       while True:
        print("1. Nombre")
        print("2. Edad")
                      
        opcion = input("Selecciona una opcion: ")
                      
        if opcion == "1":
            posicion = int(input("Ingresa la posicion que quieres modificar: "))
            nuevo = input("Ingresa el nuevo valor: ")
            nombre[posicion] = nuevo
            print ("Tu lista se ha modificado.")

            break           
                      
        elif opcion == "2":
            posicion1 = int(input("Ingresa la posicion que quieres modificar: "))
            nuevo2 = input("Ingresa el nuevo valor: ")
            edades[posicion1] = nuevo2
            print ("Tu lista se ha modificado.")

            break
          
    elif opcion == "3":
       while True:
        print("1. Nombre")
        print("2. Edad")
       
        opcion = input("Selecciona una opcion: ")
       
        if opcion == "1":
            posicion = int(input("Ingresa la posicion de la lista que quieras buscar: "))
            nombres = nombre[posicion]
            print("El nombre es: ", nombres)
            break
       
        elif opcion == "2":
            posicion = int(input("Ingresa la posicion de la lista que quieras buscar: "))
            edades = edad[posicion]
            print("La edad es: ", edades)
            break

    elif opcion == "4":
       while True:
        print("1. Nombre")
        print("2. Edad")
              
        opcion = input("Selecciona una opcion: ")
              
        if opcion == "1":
                   
            for i in range(len(nombre)):
             print("La posicion es:", i)
             print("El nombre es:", nombre[i])
            break
                       
        elif opcion == "2":
                   
            for i in range(len(edad)):
             print("La posicion es:", i)
             print("El nombre es:", edad[i])
            break

    elif opcion == "5":
      while True:
        print("1. Nombre")
        print("2. Edad")
           
        opcion = input("Selecciona una opcion: ")
           
        if opcion == "1":
            nombre.sort()
            print(nombre)
            break   
           
        elif opcion == "2":
            edad.sort()
            print(edad)
            break

    elif opcion == "6":
       while True:
               print("1. Nombre")
               print("2. Edad")
              
               opcion = input("Selecciona una opcion: ")
              
               if opcion == "1":
                   nombres = input("Elimina la persona por su nombre: ")
                   nombre.remove(nombres)
                   break
              
               elif opcion == "2":
                   edad4 = int(input("Elimina la persona por su edad: "))
                   edad.remove(edad4)
                   break
       
    elif opcion == "7":
        while True:
            print("1. Nombre")
            print("2. Edad")
                      
            opcion = input("Selecciona una opcion: ")
                      
            if opcion == "1":
                print("La lista de nombres son: ", nombre)
                break
                      
            elif opcion == "2":
                print("La lista de edades son: ", edad)
                break

    elif opcion =="8":
        print("Hasta luego")
        break

    else:
     print("ERROR")