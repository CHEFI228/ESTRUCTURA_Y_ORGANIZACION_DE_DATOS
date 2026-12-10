# Autor: Luis Ángel Basilio Ruiz
#EJEMPLO QUE HIZO EL PROFESOR
"""
capacidad = 3
cola =[]

numeros = input("Ingresa un valores con espacio: ")
separacion = numeros.split()
print("-----ENQUEUE-----")
for numero in separacion:
    if len(cola) == capacidad:
        print("ISFULL !ERROR!-no puedes agregar el: ", numero)
    else:
        cola.append(numero)
        print("Añadido el: ", numero)

print("------CONSULTADO REAR Y FRONT------")
if len(cola) == 0:
    print("ISEMPTY | La cola esta vacia")
else:
    print("El primer elemento es: ", cola[0])
    print("El ultimo elemento es: ", cola[-1])

print("---DEQUEUE---")
if len (cola) == 0:
    print("ISEMPTY la pila esta vacia")
else:
    eliminado = cola.pop(0)
    print("DEQUEUE eliminado: ", eliminado)
print(cola)
"""

#MENU QUE DEBO HACER IMPLEMENTANDO EL ESTATICO EN LA COLA

capacidad = 4
cola =[]

while True:
    print("---MENU PRINCIPAL---")
    print("1. Agregar caracteres(ENQUEUE)")
    print("2. Consultar el primer caracter(FRONT)")
    print("3. Consultar el ultimo caracter(REAR)")
    print("4. Eliminar caracteres(DEQUEUE)")
    print("5. Mostrar cola")
    print("6. Salir")

    opcion = input("Selecciona una opcion del menu: ")

    if opcion == "1":
     numeros = input("Ingresa valores con espacio: ")
     separacion = numeros.split()
     for numero in separacion:
      if len(cola) == capacidad:
         print("ISFULL !ERROR!-no puedes agregar el: ", numero)
      else:
         cola.append(numero)
         print("Se añadido el: ", numero)

    elif opcion == "2":
       
     if len(cola) == 0:
      print("ISEMPTY | La cola esta vacia")
     else:
      print("El primer elemento es: ", cola[0])

    elif opcion == "3":
           
     if len(cola) == 0:
      print("ISEMPTY | La cola esta vacia")
     else:
      print("El ultimo elemento es: ", cola[-1])

    elif opcion == "4":
     if len (cola) == 0:
      print("ISEMPTY la pila esta vacia")
     else:
      eliminado = cola.pop(0)
      print("DEQUEUE eliminado: ", eliminado)

    elif opcion == "5":
     print("La cola es: ",cola)

    elif opcion == "6":
     print("HASTA LUEGO, FUTURO INGENIERO")
     break

    else:
     print("---------------------------------------")
     print("!ERROR!-SELECCIONA UNA OPCION DEL MENU")
     print("---------------------------------------")