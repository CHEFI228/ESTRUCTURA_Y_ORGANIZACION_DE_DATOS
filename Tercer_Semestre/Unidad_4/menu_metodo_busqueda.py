#METODO SECUENCIAL(LINEAL) - NUMEROS
def metodo_secuencial_n(numeros, buscar_numeros):
 encontrado = False

 for i in range(len(numeros)):
    if numeros[i] == buscar_numeros:
        print("Numero encontrado en la posicion: ", i)
        encontrado = True
        break

 if encontrado == False:
    print("Numero no encontrado")

"--------------------------------------------------------"
#METODO BINARIO - NUMEROS
def metodo_binario_n(numeros2, buscar_numeros2):
 inicio = 0
 fin = len(numeros2) - 1
 encontrado1 = False
 while inicio <= fin:
    medio = (inicio + fin) // 2

    if numeros2[medio] == buscar_numeros2:
        print("Numero encontado en la posicion: ", medio)
        encontrado1 = True 
        break
    elif buscar_numeros2 < numeros2[medio]:
        fin = medio - 1
    else:
        inicio = medio + 1
 if encontrado1 == False:
    print("Numero no encontrado")

"-----------------------------------------------------------------------------------"
#METODO POR INTERPOLACION - NUMEROS
def metodo_interpolacion_n(numeros3, buscar_numeros3):
 inicio = 0
 fin = len(numeros3) -1 
 while inicio <= fin and buscar_numeros3 >= numeros3[inicio] and buscar_numeros3 <= numeros3[fin]:
    posicion =  inicio + ((buscar_numeros3 - numeros3 [inicio]) *
    (fin - inicio) // (numeros3[fin]- numeros3[inicio]))

    if numeros3[posicion] == buscar_numeros3:
        print("Numero encontrado en la posicion: ", posicion)
        break
    elif numeros3[posicion] < buscar_numeros3:
        inicio = posicion + 1
    else:
        fin = posicion - 1
 else:
    print("Numero no encontrado")

"-------------------------------------------------------------------------------------"
#BUSQUEDA POR SALTOS - NUMEROS
def metodo_saltos_n(numeros4, buscar_numeros4):
   import math

   n = len(numeros4)
   salto = int(math.sqrt(n))

   inicio = 0
   fin = salto

   while inicio < n and numeros4[min(fin, n) - 1] < buscar_numeros4:
       inicio = fin
       fin += salto

       if inicio >= n:
          break
   for i in range(inicio, min(fin, n)):
       if numeros4[i] == buscar_numeros4:
           print("Numero encontrado en la posicion:", i)
           break
   else:
       print("Numero no econtrado")

"---------------------------------------------------------------"
#BUSQUEDA EXPONENCIAL - NUMEROS 
def metodo_exponencial_n(numeros5, buscar_numeros5):
    n = len(numeros5)
    indice = -1

    if n > 0 and numeros5[0] == buscar_numeros5:
        indice = 0
    else:
        i = 1
        while i < n and numeros5[i] <= buscar_numeros5:
            i = i * 2

        inicio = i // 2
        fin = min(i, n - 1)

        while inicio <= fin:
            medio = (inicio + fin) // 2

            if numeros5[medio] == buscar_numeros5:
                indice = medio
                break
            elif numeros5[medio] < buscar_numeros5:
                inicio = medio + 1
            else:
                fin = medio - 1

    if indice != -1:
        print("Numero encontrado en el indice: ", indice)
    else:
        print("Numero no encontrado")

"================================================================"
#METODO SECUENCIAL(LINEAL) - PALABRAS
def metodo_secuencial_p(palabras, buscar):
 encontrado = False

 for i in range(len(palabras)):
    if palabras[i] == buscar:
        print("Palabra encontrada en la posicion: ", i)
        encontrado = True
        break

 if encontrado == False:
    print("Palabra no encontrada")

"--------------------------------------------------------"
#METODO BINARIO - PALABRAS
def metodo_binario_p(palabras2, buscar2):
 inicio = 0
 fin = len(palabras2) - 1
 encontrado1 = False
 while inicio <= fin:
    medio = (inicio + fin) // 2

    if palabras2[medio] == buscar2:
        print("Palabra encontrada en la posicion: ", medio)
        encontrado1 = True
        break
    elif buscar2 < palabras2[medio]:
        fin = medio - 1
    else:
        inicio = medio + 1
 if encontrado1 == False:
    print("Palabra no encontrada")

"-----------------------------------------------------------------------------------"
#METODO POR INTERPOLACION - PALABRAS
def metodo_interpolacion_p(palabras3, buscar_palabras3):
 inicio = 0
 fin = len(palabras3) -1

 while inicio <= fin and buscar_palabras3 >= palabras3[inicio] and buscar_palabras3 <= palabras3[fin]:
    var_inicio = ord(palabras3[inicio][0])
    var_fin = ord(palabras3[fin][0])
    var_buscar = ord(buscar_palabras3[0])

    if var_fin - var_inicio == 0:
        pos = inicio
    else:
        pos = inicio + ((var_buscar - var_inicio) * (fin - inicio) // (var_fin - var_inicio))

    if palabras3[pos] == buscar_palabras3:
        print("Palabra encontada en la posicion: ", pos)
        break
    elif palabras3[pos] < buscar_palabras3:
        inicio = pos + 1
    else:
        fin = pos -1
 else:
    print("Palabra no encontrada")

"-------------------------------------------------------------------------------------"
#BUSQUEDA POR SALTOS - PALABRAS
def metodo_saltos_p(palabras4, buscar_palabras4):
   import math

   n = len(palabras4)
   salto = int(math.sqrt(n))

   inicio = 0
   fin = salto

   while inicio < n and palabras4[min(fin, n) - 1] < buscar_palabras4:
       inicio = fin
       fin += salto

       if inicio >= n:
          break
   for i in range(inicio, min(fin, n)):
       if palabras4[i] == buscar_palabras4:
           print("Palabra encontrada en la posicion:", i)
           break
   else:
       print("Palabra no encontrada")

"---------------------------------------------------------------"
#BUSQUEDA EXPONENCIAL - PALABRAS
def metodo_exponencial_p(palabras5, buscar_palabras5):
    n = len(palabras5)
    indice = -1

    if n > 0 and palabras5[0] == buscar_palabras5:
        indice = 0
    else:
        i = 1
        while i < n and palabras5[i] <= buscar_palabras5:
            i = i * 2

        inicio = i // 2
        fin = min(i, n - 1)

        while inicio <= fin:
            medio = (inicio + fin) // 2

            if palabras5[medio] == buscar_palabras5:
                indice = medio
                break
            elif palabras5[medio] < buscar_palabras5:
                inicio = medio + 1
            else:
                fin = medio - 1

    if indice != -1:
        print("Palabra encontrada en el indice: ", indice)
    else:
        print("Palabra no encontrada")

while True:
       print("M E N U - M E T O D O - B U S Q U E D A")
       print("1. Numeros")
       print("2. Palabras")
       print("3. Salir")
   
       opcion = input("Ingresa una opcion dentro del menu: ")
   
       if opcion == "1":
           while True:
            print("M E N U - M E T O D O - B U S Q U E D A - N U M E R O S")
            print("1. Metodo secuencial")
            print("2. Metodo binario")
            print("3. Metodo por interpolacion")
            print("4. Metodo salto")
            print("5. Metodo exponencial")
            print("6. Salir")

            opcion1 = input("Ingresa una opcion dentro del menu: ")

            if opcion1 == "1":
               numeros = [int (x) for x in input("Ingresa valores a la lista secuencial con espacio: ").split()]
               buscar_numeros = int(input("Ingresa el numero a buscar: "))
               metodo_secuencial_n(numeros, buscar_numeros)

            elif opcion1 == "2":
               numeros2 = [int (x) for x in input("Ingresa valores a la lista secuencial con espacio: ").split()]
               buscar_numeros2 = int(input("Ingresa el numero a buscar: "))
               metodo_binario_n(numeros2, buscar_numeros2)

            elif opcion1 == "3":
               numeros3 = [int (x) for x in input("Ingresa valores a la lista secuencial con espacio: ").split()]
               buscar_numeros3 = int(input("Ingresa el numero a buscar: "))
               metodo_interpolacion_n(numeros3, buscar_numeros3)

            elif opcion1 =="4":
               numeros4 = [int (x) for x in input("Ingresa valores a la lista secuencial con espacio: ").split()]
               buscar_numeros4 = int(input("Ingresa el numero a buscar: "))
               metodo_saltos_n(numeros4, buscar_numeros4)

            elif opcion1 == "5":
               numeros5 = [int (x) for x in input("Ingresa valores a la lista secuencial con espacio: ").split()]
               buscar_numeros5 = int(input("Ingresa el numero a buscar: "))
               metodo_exponencial_n(numeros5, buscar_numeros5)

            elif opcion1 == "6":
                print("========================================")
                print("Saliendo del menu de busqueda de numeros")
                print("========================================")
                break
            else:
               print("====================================================")
               print("ERROR, SOLO PUEDES SELECCIONAR UNA OPCION DEL 1 AL 6")
               print("====================================================")
               
       elif opcion == "2":
          while True:
           print("M E N U - M E T O D O - B U S Q U E D A - P A L A B R A S")
           print("1. Metodo secuencial")
           print("2. Metodo binario")
           print("3. Metodo por interpolacion")
           print("4. Metodo salto")
           print("5. Metodo exponencial")
           print("6. Salir")

           opcion2 = input("Ingresa una opcion dentro del menu: ")

           if opcion2 == "1":
              palabras = [x for x in input("Ingresa valores a la lista secuencial con espacio: ").split()]
              buscar_palabra = input("Ingresa la palabra a buscar: ")
              metodo_secuencial_p(palabras, buscar_palabra)

           elif opcion2 == "2":
              palabras2 = [x for x in input("Ingresa valores a la lista secuencial con espacio: ").split()]
              buscar_palabra2 = input("Ingresa la palabra a buscar: ")
              metodo_binario_p(palabras2, buscar_palabra2)

           elif opcion2 == "3":
              palabras3 = [x for x in input("Ingresa valores a la lista secuencial con espacio: ").split()]
              buscar_palabra3 = input("Ingresa la palabra a buscar: ")
              metodo_interpolacion_p(palabras3, buscar_palabra3)

           elif opcion2 == "4":
              palabras4 = [x for x in input("Ingresa valores a la lista secuencial con espacio: ").split()]
              buscar_palabra4 = input("Ingresa la palabra a buscar: ")
              metodo_saltos_p(palabras4, buscar_palabra4)

           elif opcion2 == "5":
              palabras5 = [x for x in input("Ingresa valores a la lista secuencial con espacio: ").split()]
              buscar_palabra5 = input("Ingresa la palabra a buscar: ")
              metodo_exponencial_p(palabras5, buscar_palabra5)

           elif opcion2 == "6":
                print("=========================================")
                print("Saliendo del menu de busqueda de palabras")
                print("=========================================")
                break

           else:
              print("====================================================")
              print("ERROR, SOLO PUEDES SELECCIONAR UNA OPCION DEL 1 AL 6")
              print("====================================================")

       elif opcion == "3":
           print("============================")
           print("HASTA LUEGO FUTURO INGENIERO")
           print("============================")
           break
   
       else:
           print("====================================================")
           print("ERROR, SOLO PUEDES SELECCIONAR UNA OPCION DEL 1 AL 3")
           print("====================================================")