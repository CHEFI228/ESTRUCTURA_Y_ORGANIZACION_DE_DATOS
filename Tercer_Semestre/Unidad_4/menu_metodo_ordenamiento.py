# Autor: Luis Ángel Basilio Ruiz
def metodo_burbuja(numeros):
 for i in range (len(numeros)):
    for j in range(len(numeros) - 1):
        if numeros[j] > numeros[j + 1]:
            aux = numeros[j]
            numeros[j] = numeros[j + 1]
            numeros[j + 1] = aux

"-----------------------------------------"

def metodo_inserccion(numeros):
  for i in range(1, len(numeros)):
    actual = numeros[i]
    j = i - 1
    while j >= 0 and numeros[j] > actual:
        numeros[j + 1] = numeros[j]
        j -= 1

    numeros[j + 1] = actual

"-----------------------------------------"

def metodo_seleccion(numeros):
  for i in range(len(numeros)):
    menor = i
    for j in range(i + 1, len(numeros)):
        if numeros[j] < numeros[menor]:
            menor = j

    aux = numeros[i]
    numeros[i] = numeros[menor]
    numeros[menor] = aux 

"---------------------------------------------------------"

def merge_sort(lista):
    if len(lista) > 1:
        mitad = len(lista) // 2
        izquierda = lista[:mitad]
        derecha = lista[mitad:]
        merge_sort(izquierda)
        merge_sort(derecha)

        i = j = k = 0
        while i < len(izquierda) and j < len(derecha):
            if izquierda[i] < derecha[j]:
                lista[k] = izquierda[i]
                i += 1
            else:
                lista[k] = derecha[j]
                j += 1
            k += 1

        while i < len(izquierda):
            lista[k] = izquierda[i]
            i += 1
            k += 1

        while j < len(derecha):
            lista[k] = derecha[j]
            j += 1
            k += 1

"---------------------------------------------------------"

def quicksort(lista, inicio, fin):
    if inicio < fin:
        pivote = lista[fin]
        i = inicio - 1

        for j in range(inicio, fin):
            if lista[j] <= pivote:
             i += 1
             lista[i], lista[j] = lista[j], lista[i]

        lista[i + 1], lista[fin] = lista[fin], lista[i + 1]

        p = i + 1

        quicksort(lista, inicio, p - 1)
        quicksort(lista, p + 1, fin)

while True:
    print("M E N U - M E T O D O - O R D E N A M I E N T O")
    print("1. Metodo burbuja")
    print("2. Metodo inserccion")
    print("3. Metodo seleccion")
    print("4. Metodo Margesort")
    print("5. Metodo Quicksort")
    print("6. Salir")

    opcion = input("Ingresa una opcion dentro del menu: ")

    if opcion == "1":
       numeros = [int (x) for x in input("Ingresa valores a la lista con espacio: ").split()]
       metodo_burbuja(numeros)
       print("Lista ordenada por el metodo burbuja es: ", numeros)

    elif opcion == "2":
       numeros = [int (x) for x in input("Ingresa valores a la lista con espacio: ").split()]
       metodo_inserccion(numeros)
       print("Lista ordenada por el metodo inserccion es: ", numeros)

    elif opcion == "3":
       numeros = [int (x) for x in input("Ingresa valores a la lista con espacio: ").split()]
       metodo_seleccion(numeros)
       print("Lista ordenada por el metodo inserccion es: ", numeros)

    elif opcion == "4":
       numeros = [int (x) for x in input("Ingresa valores a la lista con espacio: ").split()]
       merge_sort(numeros)
       print("Lista ordenada: ", numeros)

    elif opcion == "5":
       numeros = [int (x) for x in input("Ingresa valores a la lista con espacio: ").split()]
       quicksort(numeros, 0, len(numeros) -1)
       print("Lista ordenada por el metodo quicksort: ", numeros)

    elif opcion == "6":
        print("============================")
        print("HASTA LUEGO FUTURO INGENIERO")
        print("============================")
        break

    else:
        print("====================================================")
        print("ERROR, SOLO PUEDES SELECCIONAR UNA OPCION DEL 1 AL 6")
        print("====================================================")