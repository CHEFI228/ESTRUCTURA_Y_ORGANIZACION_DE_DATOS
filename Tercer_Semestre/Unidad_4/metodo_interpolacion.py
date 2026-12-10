# Autor: Luis Ángel Basilio Ruiz
#METODO POR INTERPOLACION
numeros = [int (x) for x in input("Ingresa valores a la lista con espacio: ").split()]
buscar = int(input("Ingresa el numero a buscar: "))

inicio = 0
fin = len(numeros) -1 

while inicio <= fin and buscar >= numeros[inicio] and buscar <= numeros[fin]:
    posicion =  inicio + ((buscar - numeros [inicio]) *
    (fin - inicio) // (numeros[fin]- numeros[inicio]))

    if numeros[posicion] == buscar:
        print("Numero encontrado en la posicion: ", posicion)
        break
    elif numeros[posicion] < buscar:
        inicio = posicion + 1
    else:
        fin = posicion - 1
else:
    print("Numero no encontrado")