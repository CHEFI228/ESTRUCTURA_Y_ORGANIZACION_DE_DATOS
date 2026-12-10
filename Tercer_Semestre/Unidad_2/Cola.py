# Autor: Luis Ángel Basilio Ruiz
# CREAR UNA COLA
Cola = []

capacidad = int(input("Ingresa la capacidad: "))
for i in range(capacidad):
    nombre = input("Ingresa nombres: ")
    Cola.append(nombre)
print(Cola)

print("------------------------------------------------")
#Desconlar
att = Cola.pop(0)
print("El eliminado es: ", att)
print("La cola es: ",Cola)

print("--------------------------------------------------")
#Ver quien es el siguiente en salir

if len(Cola)>0:
    siguiente = Cola[0]
    Cola.pop(0)
    print("El siguiente es: ", siguiente)
    print(Cola)

print("Personas restantes en la cola son: ", len(Cola))
print("--------------------------------------------------")

cola1 = ["Luis", "Pedro", "Miguel", "Pedrito", "Luisito"]
while cola1:
    eliminar = cola1.pop(0)
    print("El eliminado es: ", eliminar)
print("La cola esta vacia")