# Autor: Luis Ángel Basilio Ruiz
def lista(l):

    print("Los valores son: ")
    for x in l:
     print(x)

def busqueda(v,buscar):

   if buscar in v:
       print("valor encontrado")
   else:
       print("Valor no encontrado.")

def diccionario(matricula):
     e = {
    1:{"Correo": "Fma@gmail.com", "Antiguedad": 4, "Area": "Tics"},
    2:{"Correo": "Lu@gmail.com", "Antiguedad": 3, "Area": "Medicina"},
    3:{"Correo": "Agl@gmail.com", "Antiguedad": 2, "Area": "Derecho"}
   }

     if matricula in e:
         print("Datos del empleado")
         print("Correo:", e[matricula]["Correo"])
         print("Antiguedad:", e[matricula]["Antiguedad"])
         print("Area:", e[matricula]["Area"])
     else:
         print("Empleado no existe")

def archivo():
    a = open("Lenguajes.txt", "r")
    datos = a.readlines()
    print("Datos recuperados:")
    for dato in datos:
        print(dato.strip())
    a.close()

while True:
    print("Seleccione una opción:")
    print("1. Recuperar datos en forma de lista")
    print("2. Recuperar datos mediante búsqueda")
    print("3. Recuperar datos mediante diccionario")
    print("4. Recuperar datos desde un archivo")
    print("5. Salir")

    opcion = input("Ingrese el número de la opción deseada: ")

    if opcion == "1":
        l = [x for x in input("Ingrese los valores a la lista con espacio: ").split()]
        lista(l)
    elif opcion == "2":
        v = [x for x in input("Ingrese los valores con espacio: ").split()]
        buscar = input("Ingrese el valor a buscar: ")
        busqueda(v, buscar)
    elif opcion == "3":
        matricula = int(input("Ingrese el número de empleado a buscar: "))
        diccionario(matricula)
    elif opcion == "4":
        archivo()
    elif opcion == "5":
        print("=============================")
        print("Hasta luego, futuro ingeniero")
        print("=============================")
        break
    else:
        print("Error, selecciona una opcion del 1 al 5")