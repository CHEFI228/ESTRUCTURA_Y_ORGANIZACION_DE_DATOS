# Autor: Luis Ángel Basilio Ruiz
"RECUPERACION DE DATOS, MEDIANTE UN ARREGLO PUEDO RECUPERAR ESA INFORMACION MANDANDOLO A TRAER, YA SEA POR POSICION, INPUT, ETC."
#CREAR UN ARREGLO CON TODOS LOS NOMBRES DE LOS 7 ESTUDIANTES
"""
estudiantes = [x for x in input("Ingrese los nombres de los estudiantes separados por espacios: ").split()]

print("Los estudiantes son: ")
for estudiante in estudiantes:
    print(estudiante)
"""
#RECUPERAR DATOS EN FORMA DE LISTA

#RECUPERACION DE DATOS MEDIANTE BUSQUEDA

Alumnos = [x for x in input("Ingrese los nombres de los alumnos separados por espacios: ").split()]
buscar = input("Ingrese el nombre del estudiante a buscar: ")

if buscar in Alumnos:
    print("Alumno encontrado")
else:
    print("Alumno no encontrado.")

