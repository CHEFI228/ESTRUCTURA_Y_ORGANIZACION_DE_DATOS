# Autor: Luis Ángel Basilio Ruiz
def metodo_burbuja(letras):
 for i in range (len(letras)):
    for j in range(len(letras) - 1):
        if letras[j] > letras[j + 1]:
            aux = letras[j]
            letras[j] = letras[j + 1]
            letras[j + 1] = aux

"-----------------------------------------"

def metodo_inserccion(letras):
  for i in range(1, len(letras)):
    actual = letras[i]
    j = i - 1
    while j >= 0 and letras[j] > actual:
        letras[j + 1] = letras[j]
        j -= 1

    letras[j + 1] = actual

"-----------------------------------------"

def metodo_seleccion(letras):
  for i in range(len(letras)):
    menor = i
    for j in range(i + 1, len(letras)):
        if letras[j] < letras[menor]:
            menor = j

    aux = letras[i]
    letras[i] = letras[menor]
    letras[menor] = aux 

"---------------------------------------------------------"

def merge_sort(letras):
    if len(letras) > 1:
        mitad = len(letras) // 2
        izquierda = letras[:mitad]
        derecha = letras[mitad:]
        merge_sort(izquierda)
        merge_sort(derecha)

        i = j = k = 0
        while i < len(izquierda) and j < len(derecha):
            if izquierda[i] < derecha[j]:
                letras[k] = izquierda[i]
                i += 1
            else:
                letras[k] = derecha[j]
                j += 1
            k += 1

        while i < len(izquierda):
            letras[k] = izquierda[i]
            i += 1
            k += 1

        while j < len(derecha):
            letras[k] = derecha[j]
            j += 1
            k += 1

"---------------------------------------------------------"

def quicksort(letras, inicio, fin):
    if inicio < fin:
        pivote = letras[fin]
        i = inicio - 1

        for j in range(inicio, fin):
            if letras[j] <= pivote:
             i += 1
             letras[i], letras[j] = letras[j], letras[i]

        letras[i + 1], letras[fin] = letras[fin], letras[i + 1]

        p = i + 1

        quicksort(letras, inicio, p - 1)
        quicksort(letras, p + 1, fin)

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
       letras = input ("Ingresa letras separadas por espacios: ")
       palabras = letras.split()
       metodo_burbuja(palabras)
       print("Lista ordenada por el metodo burbuja es: ", palabras)

    elif opcion == "2":
       letras = input ("Ingresa letras separadas por espacios: ")
       palabras = letras.split()
       metodo_inserccion(palabras)
       print("Lista ordenada por el metodo inserccion es: ", palabras)

    elif opcion == "3":
       letras = input ("Ingresa letras separadas por espacios: ")
       palabras = letras.split()
       metodo_seleccion(palabras)
       print("Lista ordenada por el metodo seleccion es: ", palabras)

    elif opcion == "4":
       letras = input ("Ingresa letras separadas por espacios: ")
       palabras = letras.split()
       merge_sort(palabras)
       print("Lista ordenada: ", palabras)

    elif opcion == "5":
       letras = input ("Ingresa letras separadas por espacios: ")
       palabras = letras.split()
       quicksort(palabras, 0, len(palabras) -1)
       print("Lista ordenada por el metodo quicksort: ", palabras)

    elif opcion == "6":
        print("============================")
        print("HASTA LUEGO FUTURO INGENIERO")
        print("============================")
        break

    else:
        print("====================================================")
        print("ERROR, SOLO PUEDES SELECCIONAR UNA OPCION DEL 1 AL 6")
        print("====================================================")