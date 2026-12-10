# Autor: Luis Ángel Basilio Ruiz
Nombre = []
Correo = []

while True:
    print("----MENU----PRINCIPAL----")
    print("1. Elementos")
    print("2. Estructura")
    print("3. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
       while True:
           print("1. Agregar")   
           print("2. Modificar")
           print("3. Eliminar")
           print("4.  Ordenar (A-Z)")
           print("5. Salir de este menu")

           opcion1 = input("Selecciona una opción: ")

           if opcion1 == "1":
               while True:
                   print("1. Nombre")
                   print("2. Correo")

                   opcion_agregar = input("Selecciona una opción: ")

                   if opcion_agregar == "1":
                       nombre = input("Ingresa un nombre: ")
                       Nombre.append(nombre)
                       print("Los nombres son: ", Nombre)
                       break

                   elif opcion_agregar == "2":
                       correo = input("Ingresa un correo: ")
                       Correo.append(correo)
                       print("Los correos son: ", Correo)
                       break
                   
                   else:
                       print("ERROR")
                   
           elif opcion1 == "2":
               while True:
                   print("1. Nombre")
                   print("2. Correo")

                   opcion_modificar = input("Selecciona una opción: ")

                   if opcion_modificar == "1":
                       print("Los nombres son: ", Nombre)
                       posicion = int(input("Ingresa la posición que quieras modificar: "))
                       nuevo_n = input("Ingresa el nuevo nombre: ")
                       Nombre[posicion] = nuevo_n
                       print("La nueva lista de nombres es: ", Nombre)
                       break

                   elif opcion_modificar == "2":
                       print("Los correos son: ", Correo)
                       posicion = int(input("Ingresa la posición que quieras modificar: "))
                       nuevo_c = input("Ingresa el nuevo correo: ")
                       Correo[posicion] = nuevo_c
                       print("La nueva lista de correos es: ", Correo)
                       break

                   else:
                       print("ERROR")
               
           elif opcion1 == "3":
               while True:
                   print("1. Nombre")
                   print("2. Correo")

                   opcion_eliminar = input("Selecciona una opción: ")

                   if opcion_eliminar == "1":
                       print("Los nombres son: ", Nombre)
                       posicion = int(input("Ingresa la posición que quieras eliminar: "))
                       Nombre.pop(posicion)
                       print("La nueva lista de nombres es: ", Nombre)
                       break

                   elif opcion_eliminar == "2":
                       print("Los correos son: ", Correo)
                       posicion = int(input("Ingresa la posición que quieras eliminar: "))
                       Correo.pop(posicion)
                       print("La nueva lista de correos es: ", Correo)
                       break

                   else:
                       print("ERROR")

           elif opcion1 == "4":   
               while True:
                   print("1. Nombre")
                   print("2. Correo")

                   opcion_ordenar = input("Selecciona una opción: ")

                   if opcion_ordenar == "1":
                       Nombre.sort()
                       print("Los nombres ordenados son: ", Nombre)
                       break

                   elif opcion_ordenar == "2":
                       Correo.sort()
                       print("Los correos ordenados son: ", Correo)
                       break

                   else:
                       print("ERROR")
                   
           elif opcion1 == "5":
             print("Saliendo")
             break

    elif opcion == "2":
        while True:
            print("1. Estatica")
            print("2. Dinamica")
            print("3. Salir de este menu")

            opcion2 = input("Selecciona una opción: ")

            if opcion2 == "1":
                while True:
                    print("1. Nombre")
                    print("2. Correo")

                    opcion = input("Selecciona una opción: ")

                    if opcion == "1":
                        n = []
                        print("Los nombres son: ", n)

                        capacidad = int(input("Ingresa la capacidad de la lista: "))

                        numero = int(input("Ingresa cuántos nombres deseas agregar: "))
                        for i in range(numero):

                            if len(n) < capacidad: 
                                nombre = input("Ingresa un nuevo nombre: ")
                                n.append(nombre)
                            else:
                                print("No hay lugar disponible")
  
                        print("Los nombres finales son: ", n)
                        break

                    elif opcion == "2":
                        c = []
                        print("Los correos son: ", c)

                        capacidad = int(input("Ingresa la capacidad de la lista: "))

                        numero = int(input("Ingresa cuantos correos deseas agregar: "))
                        for i in range(numero):
                    
                            if len(c) < capacidad: 
                                correo = input("Ingresa una nuevo correo: ")
                                c.append(correo)
                            else:
                                print("No hay lugar disponible")
                      
                        print("Los correos son: ", c)
                        break

                    else:
                        print("ERROR")

            elif opcion2 == "2":

                while True:
                    print("1. Nombre")
                    print("2. Correo")
                    print("3. Salir de este menu")

                    opcion = input("Selecciona una opción: ")

                    if opcion == "1":
                        nombre = []
                        
                        nombres = int(input("Ingresa cuantos nombres quieres ingresar: "))
                        for i in range(nombres):
                         nombre1 = input("Ingresa un nombre: ")
                         nombre.append(nombre1)
                        
                        print(nombre)

                        while True:
                            print("¿Deseas agregar otro nombre?")
                            print("1. Si")
                            print("2. No")

                            opcion = input("Selecciona una opción: ")

                            if opcion == "1":
                                nombres = int(input("Ingresa cuantos nombres deseas agregar: "))
                                for i in range(nombres):
                                    nombre1 = input("Ingresa el nombre: ")
                                    nombre.append(nombre1)
                                print(nombre)
                                break

                            if opcion == "2":
                                print("Tu lista de nombres es: ", nombre)
                                break


                    elif opcion == "2":
                        correo = []
                        
                        correos = int(input("Ingresa cuantos correos quieres ingresar: "))
                        for i in range(correos):
                         correo1 = input("Ingresa el correo: ")
                         correo.append(correo1)

                        print(correo)

                        while True: 
                            print("¿Deseas agregar otro correo?")
                            print("1. Si")
                            print("2. No")

                            opcion = input("Selecciona una opción: ")

                            if opcion == "1":
                                correos = int(input("Ingresa cuantos correos deseas agregar: "))
                                for i in range(correos):
                                    correo1 = input("Ingresa el correo: ")
                                    correo.append(correo1)
                                print(correo)
                                break

                            if opcion == "2":
                                print("Tu lista de correos es: ", correo)
                                break

                    elif opcion == "3":
                        print("Saliendo")
                        break

                    else:
                        print("ERROR")

            elif opcion2 == "3":
                print("Saliendo")
                break
            
    elif opcion == "3":
        print("Hasta luego futuro Iron Man 😎")
        break

    else:
        print("Opción no válida. Intenta de nuevo.")