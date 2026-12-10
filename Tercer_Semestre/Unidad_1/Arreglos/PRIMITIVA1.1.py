# Autor: Luis Ángel Basilio Ruiz
datos = []

datos.append(input("Ingresa tu nombre: "))
datos.append(int(input("Ingresa tu edad: ")))
datos.append(input("Ingresa tu sexo: "))
datos.append(input("Ingresa tu carrera: "))
datos.append(int(input("Ingresa tu matricula: ")))
datos.append(input("Ingresa tu hobbie: "))
datos.append(input("Ingresa tu lenguaje de programacion favorito: "))
datos.append(input("Ingresa tu clase favorita: "))
datos.append(input("Ingresa tu seleccion de futbol favorita: "))
datos.append(input("Ingresa tu taller que te insribiste: "))

print("Mis datos personales son: ")
print(datos)

datos.insert(5, float(input("Ingresa tu promedio: ")))
print(datos)