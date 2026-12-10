# Autor: Luis Ángel Basilio Ruiz
nombre = []
edad = []
carrera = []

def N():

    nombres = int(input("Ingresa cuantos nombres quieres ingresar: "))
    for i in range(nombres):
        nombre1 = input("Ingresa un nombre: ")
        nombre.append(nombre1)
N()

def E():

    edades = int(input("Ingresa cuantas edades quieres ingresar: "))
    for i in range(edades):
        edad1 = int(input("Ingresa la edad: "))
        edad.append(edad1)
E()

def C():

    carreraS = int(input("Ingresa cuantas carreras quieres ingresar: "))
    for i in range(carreraS):
        carrera1 = input("Ingresa la carrera: ")
        carrera.append(carrera1)
C()

print("Los nombres son: ",nombre)
print("Las edades son: ",edad)
print("Las carreras son: ",carrera)

while True: 
    print("Desas agregar otro nombre, edad o carrera")
    print("1. Nombre")
    print("2. Edades")
    print("3. Careras")
    print("4. Salir")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        N()
        print(nombre)
        break

    elif opcion == "2":
        E()
        print(edad)
        break

    elif opcion == "3":
        C()
        print(carrera)
        break

    elif opcion == "4":
        print("Hasta pronto")
        break

    else: 
        print("Error")