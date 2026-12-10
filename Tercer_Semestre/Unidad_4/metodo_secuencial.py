# Autor: Luis Ángel Basilio Ruiz
#METODO - SECUENCIAL(LINEAL)
numeros = [int (x) for x in input("Ingresa valores a la lista con espacio: ").split()]

buscar = int(input("Ingresa el numero a buscar: "))
encontrado = False

for i in range(len(numeros)):
    if numeros[i] == buscar:
        print("Numero encontrado en la posicion: ", i)
        encontrado = True
        break
if encontrado == False:
   print("Numero no encontrado")