# Autor: Luis Ángel Basilio Ruiz
alumnos = {
    1:{"Nombre": "Fatima", "Edad": 20, "Carrera": "Tics"},
    2:{"Nombre": "Luis", "Edad": 22, "Carrera": "Medicina"},
    3:{"Nombre": "Angel", "Edad": 21, "Carrera": "Derecho"}
}

matricula = int(input("Ingrese el número de matrícula del estudiante a buscar: "))

if matricula in alumnos:
    print("Datos del estudiante")
    print("Nombre:", alumnos[matricula]["Nombre"])
    print("Edad:", alumnos[matricula]["Edad"])
    print("Carrera:", alumnos[matricula]["Carrera"])
else:
    print("Estudiante no existe")