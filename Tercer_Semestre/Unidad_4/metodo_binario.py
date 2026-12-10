# Autor: Luis Ángel Basilio Ruiz
#Metodo binario
numeros = [int (x) for x in input("Ingresa valores a la lista con espacio: ").split()]

buscar = int(input("Ingresa el numero que quieras buscar: "))
inicio = 0
fin = len(numeros) - 1
encontrado = False

while inicio <= fin:
    medio = (inicio + fin) // 2

    if numeros[medio] == buscar:
        print("Numero encontado en la posicion: ", medio)
        encontrado = True 
        break
    elif buscar < numeros[medio]:
        fin = medio - 1
    else:
        inicio = medio + 1
if encontrado == False:
    print("Numero no encontrado")