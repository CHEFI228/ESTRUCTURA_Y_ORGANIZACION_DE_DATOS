# Autor: Luis Ángel Basilio Ruiz
#EJEMPLO QUE REALICE YO MISMO
pila = ["Hola, mundo"]
print(pila)

print("---------------------------------")

nuevo = ("Python")
pila.append(nuevo)
print(pila)

print("----------------------------------")

nuevo1 = ("Pilas")
pila.append(nuevo1)
print(pila)

print("----------------------------------")

eliminar = pila.pop(0)
print("El eliminado es: ", eliminar)
print("La pila es: ", pila)

print("------------------------------------")
print("-------------------------------------")
#EJEMPLO DEL PROFESOR
Pila = []

Pila.append("Juan")
print("Se agrego correctamente")
print(Pila)

print("-------------------------")

Pila.append("Pedro")
print("Se arego correctamente")
print(Pila)

print("-------------------------")

Pila.append("Jose")
print("Se agrego correctamente")
print(Pila)

print("-------------------------")

elemento = pila.pop()
print("El elemento eliminado es: ", elemento)
print(Pila)

print("--------------------------------------")
print("--------------------------------------")
#Ejemplo del usuario ingresando valores a la pila
pila1 = []

capacidad = 5 
for i in range(capacidad):
    nombre = input("Ingresa un nombre: ")
    pila1.append(nombre)
    print(pila1)

Elemento = pila1.pop()
print("El elemento eliminado es: ", Elemento)
print(pila1)