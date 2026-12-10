# Autor: Luis Ángel Basilio Ruiz
while True:
    print("1. Estructura estatica")
    print("2. Estructura dinamica")
    print("3. Salir")

    opcion = input("Selecciona una opcion: ")

    if opcion == "1":
        while True:
                print("1. Nombre")
                print("2. Edad")
               
                opcion = input("Selecciona una opcion: ")
               
                if opcion == "1":
                    n = []
                    print("Los nombres son: ",n)

                    capacidad = int(input("Ingresa la capacidad de la lista: "))

                    numero = int(input("Ingresa cuantos nombres deseas agregar: "))
                    for i in range(numero):

                     if len(n) < capacidad: 
                      Nombre = input("Ingresa un nuevo nombre: ")
                      n.append(Nombre)
                    else:
                     print("No hay lugar disponible")
  
                     print("los nombres finales son: ",n)

                    break
               
                elif opcion == "2":
                    e = []
                    print("Las edades son: ",e)

                    capacidad = int(input("Ingresa la capacidad de la lista: "))

                    numero = int(input("Ingresa cuantas edades deseas agregar: "))
                    for i in range(numero):
                    
                    
                     if len(e) < capacidad: 
                      edad = input("Ingresa una nueva edad: ")
                      e.append(edad)
                    else:
                     print("No hay lugar disponible")
                      
                     print("las edades finales son: ", e)
                    break
        
    elif opcion == "2":
         while True:
                 print("1. Nombre")
                 print("2. Correo")
                 print("3. Telefono")
                
                 opcion = input("Selecciona una opcion: ")
                
                 if opcion == "1":
                    nombre = []

                    nombres = int(input("Ingresa cuantos nombres quieres ingresar: "))
                    for i in range(nombres):
                      nombre1 = input("Ingresa un nombre: ")
                      nombre.append(nombre1)

                    print(nombre)
                    break
                
                 elif opcion == "2":
                    correo = []

                    correos = int(input("Ingresa cuantas carreras quieres ingresar: "))
                    for i in range(correos):
                       correo1 = input("Ingresa la carrera: ")
                       correo.append(correo1)
                    print(correo)
                    break

                 elif opcion == "3":
                    telefono = []

                    telefonos = int(input("Ingresa cuantas carreras quieres ingresar: "))
                    for i in range(telefonos):
                     telefono1 = input("Ingresa la carrera: ")
                     telefono.append(telefono1)
                    print(telefono)
                    break
        
    elif opcion == "3":
        print("Hasta pronto")
        break