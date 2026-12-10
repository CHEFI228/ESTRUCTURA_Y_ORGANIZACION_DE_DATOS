# Autor: Luis Ángel Basilio Ruiz
#Modificaciones
while True: 
    print("Menu principal")
    print("1. Numeros")
    print("2. Palabras")
    print("3. Juntar")
    print("4. Frutas")
    print("5. Materias")
    print("6. Lenguaje")
    print("7. Orden de numeros de MENOR A MAYOR")
    print("8. Orden de palabras de A-Z")
    print("9. Orden de numeros de MAYOR A MENOR")
    print("10. Orden de palabras de Z-A")
    print("11. Salir")

    opcion = input("Selecciona una opcion dentro del menu: ")

    if opcion == "1":
     numeros = []
     for i in range(9):
        numero = int(input("Ingresa 9 numeros: "))
        numeros.append(numero)
     print("La lista es: ",numeros)

    elif opcion == "2":
     palabras = []
     for i in range(7):
        palabra = input("Ingresa 7 palabras a la lista: ")
        palabras.append(palabra)
     print("La lista es: ", palabras)

     posicion = int(input("Ingresa la posicion que quieras modificar la lista: "))
     nuevo = input("Ingresa la nueva la palabras a agregar: ")

     palabras[posicion] = nuevo

     print("La nueva lista es: ", palabras)

    elif opcion == "3":
     juntar = []
     for i in range(6):
      pyn = input("Ingresa 3 palabras y 3 numeros: ")
      juntar.append(pyn)
     print("La lista es: ", juntar)

     posicion = int(input("Ingresa la posicion a cambiar en la lista: "))
     nuevo = input("Ingresa el nuevo valor a agregar: ")
     juntar[posicion]= nuevo
     print("La nueva lista es: ", juntar)

    elif opcion == "4":
     frutas=[]
     for i in range(5):
      fruta=input("Ingresa una fruta: ")
      frutas.append(fruta)
     print(frutas)

     posicion=int(input("Ingresa la posicion que quieras modificar: "))
     nuevo = input("Ingresa el nuevo valor: ")

     frutas[posicion]= nuevo

     print("Arreglo modificado", frutas)

    elif opcion == "5":
     #recorrer
     materias=[]
     for i in range(5):
      asignatura = input("Ingresa la materia: ")
      materias.append(asignatura)
     print(materias)
     print("Recorrido")
     for asignatura in materias:
      print(asignatura)

    elif opcion == "6":
      programacion = []
      for i in range(5):
        lenguaje = input("Ingresa un lenguaje de programacion: ")
        programacion.append(lenguaje)
      for i in range(len(programacion)):
        print("La posicion es: ", i)
        print("El lenguaje es: ", programacion[i])

    elif opcion == "7":
     #ORDENAR NUMEROS DE MENOR A MAYOR
     numeros1 = []
     for i in range(7):
       num = int(input("Ingresa 7 numeros:"))
     print(numeros1)
     numeros1.sort()
     print(numeros1)

    elif opcion == "8":
      #ORDENAR PALABRAS A-Z
      palabras1 = []
      print(palabras1)
      for i in range(7):
        pala = input("Ingresa 7 palabras: ")
      palabras1.sort()
      print(palabras1)

    elif opcion == "9":
     #ORDENAR NUMEROS MAYOR A MENOR
     numeros1 = []
     for i in range(6):
       num = int(input("Ingresa 6 numeros: "))
     print(numeros1)
     numeros1.sort(reverse=True)
     print(numeros1)

    elif opcion == "10":
     #ORDENAR PALABRAS Z-A
     palabras1 = []
     for i in range(7):
      pala = input("Ingresa 7 palabras: ")
     print(palabras1)
     palabras1.sort(reverse=True)
     print(palabras1)

    elif opcion == "11":
      print("Hasta luego futuro Iron Man 😎 ")
      break

    else:
      print("ERROR")